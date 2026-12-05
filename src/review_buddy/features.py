"""Generic code measurements plus token features.

Nothing here is a hand-built detector for a dataset family. The numbers are
the kind of facts a first static pass can see: does it parse, how deep is
the nesting, how long are the names, which tokens appear.
"""

from __future__ import annotations

import ast
import keyword
import re

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import FeatureUnion, Pipeline
from sklearn.preprocessing import StandardScaler

TOKEN_RE = re.compile(
    r"[A-Za-z_][A-Za-z0-9_]*|==|!=|<=|>=|\+\+|--|&&|\|\||[=+\-*/%<>]=?|[{}\[\]():.,]"
)
IDENT_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
KEYWORDS = set(keyword.kwlist) | {"True", "False", "None"}

NUMERIC_FEATURES = [
    "parses",
    "n_lines",
    "n_chars",
    "avg_line_len",
    "max_line_len",
    "max_indent",
    "comment_ratio",
    "n_functions",
    "n_loops",
    "n_ifs",
    "max_nesting",
    "max_loop_nesting",
    "mean_ident_len",
    "short_ident_ratio",
    "camel_case_ratio",
    "n_magic_numbers",
    "has_docstring",
    "n_augassign",
    "n_calls",
    "n_is_compares",
    "n_mutable_defaults",
]


def tokenize(code: str) -> list[str]:
    return TOKEN_RE.findall(code)


def _is_camel(name: str) -> bool:
    if name.isupper() or name.startswith("_"):
        return False
    return any(char.isupper() for char in name)


class _Stats(ast.NodeVisitor):
    def __init__(self) -> None:
        self.n_functions = 0
        self.n_loops = 0
        self.n_ifs = 0
        self.n_calls = 0
        self.n_augassign = 0
        self.n_magic = 0
        self.n_is_compares = 0
        self.n_mutable_defaults = 0
        self.has_docstring = 0
        self.max_nesting = 0
        self.max_loop_nesting = 0
        self._depth = 0
        self._loop_depth = 0

    def _enter(self) -> None:
        self._depth += 1
        self.max_nesting = max(self.max_nesting, self._depth)

    def _leave(self) -> None:
        self._depth -= 1

    def _docstring(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> None:
        if not node.body:
            return
        first = node.body[0]
        if (
            isinstance(first, ast.Expr)
            and isinstance(first.value, ast.Constant)
            and isinstance(first.value.value, str)
        ):
            self.has_docstring = 1

    def _defaults(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> None:
        for default in node.args.defaults:
            if isinstance(default, (ast.List, ast.Dict, ast.Set)):
                self.n_mutable_defaults += 1

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self.n_functions += 1
        self._docstring(node)
        self._defaults(node)
        self._enter()
        self.generic_visit(node)
        self._leave()

    def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
        self.visit_FunctionDef(node)  # type: ignore[arg-type]

    def visit_For(self, node: ast.For) -> None:
        self.n_loops += 1
        self._loop_depth += 1
        self.max_loop_nesting = max(self.max_loop_nesting, self._loop_depth)
        self._enter()
        self.generic_visit(node)
        self._leave()
        self._loop_depth -= 1

    def visit_While(self, node: ast.While) -> None:
        self.visit_For(node)  # type: ignore[arg-type]

    def visit_If(self, node: ast.If) -> None:
        self.n_ifs += 1
        self._enter()
        self.generic_visit(node)
        self._leave()

    def visit_Call(self, node: ast.Call) -> None:
        self.n_calls += 1
        self.generic_visit(node)

    def visit_AugAssign(self, node: ast.AugAssign) -> None:
        self.n_augassign += 1
        self.generic_visit(node)

    def visit_Compare(self, node: ast.Compare) -> None:
        for op in node.ops:
            if isinstance(op, (ast.Is, ast.IsNot)):
                self.n_is_compares += 1
        self.generic_visit(node)

    def visit_Constant(self, node: ast.Constant) -> None:
        value = node.value
        if isinstance(value, bool):
            return
        if isinstance(value, (int, float)) and abs(value) not in (0, 1):
            self.n_magic += 1


def structural_features(code: str) -> dict[str, float]:
    lines = code.splitlines() or [""]
    nonempty = [line for line in lines if line.strip()]
    lengths = [len(line) for line in nonempty] or [0]
    indents = [
        len(line) - len(line.lstrip(" "))
        for line in lines
        if line.strip()
    ]
    comment_lines = sum(1 for line in lines if line.strip().startswith("#"))
    idents = [name for name in IDENT_RE.findall(code) if name not in KEYWORDS]
    short = [name for name in idents if len(name) <= 2]
    camel = [name for name in idents if _is_camel(name)]

    row = {
        "parses": 0.0,
        "n_lines": float(len(lines)),
        "n_chars": float(len(code)),
        "avg_line_len": float(np.mean(lengths)),
        "max_line_len": float(max(lengths)),
        "max_indent": float(max(indents) if indents else 0),
        "comment_ratio": float(comment_lines / len(lines)),
        "n_functions": 0.0,
        "n_loops": 0.0,
        "n_ifs": 0.0,
        "max_nesting": 0.0,
        "max_loop_nesting": 0.0,
        "mean_ident_len": float(np.mean([len(name) for name in idents]) if idents else 0.0),
        "short_ident_ratio": float(len(short) / len(idents) if idents else 0.0),
        "camel_case_ratio": float(len(camel) / len(idents) if idents else 0.0),
        "n_magic_numbers": 0.0,
        "has_docstring": 0.0,
        "n_augassign": 0.0,
        "n_calls": 0.0,
        "n_is_compares": 0.0,
        "n_mutable_defaults": 0.0,
    }
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return row

    stats = _Stats()
    stats.visit(tree)
    row.update(
        {
            "parses": 1.0,
            "n_functions": float(stats.n_functions),
            "n_loops": float(stats.n_loops),
            "n_ifs": float(stats.n_ifs),
            "max_nesting": float(stats.max_nesting),
            "max_loop_nesting": float(stats.max_loop_nesting),
            "n_magic_numbers": float(stats.n_magic),
            "has_docstring": float(stats.has_docstring),
            "n_augassign": float(stats.n_augassign),
            "n_calls": float(stats.n_calls),
            "n_is_compares": float(stats.n_is_compares),
            "n_mutable_defaults": float(stats.n_mutable_defaults),
        }
    )
    return row


def _as_codes(values) -> list[str]:
    if isinstance(values, pd.DataFrame):
        return values.iloc[:, 0].astype(str).tolist()
    if isinstance(values, pd.Series):
        return values.astype(str).tolist()
    return ["" if value is None else str(value) for value in values]


class StructuralFeatures(BaseEstimator, TransformerMixin):
    """Turn each snippet into the fixed list of numeric features."""

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        rows = [structural_features(code) for code in _as_codes(X)]
        frame = pd.DataFrame(rows)
        return frame.loc[:, NUMERIC_FEATURES].to_numpy(dtype=float)


def _classifier() -> LogisticRegression:
    return LogisticRegression(
        C=1.0,
        max_iter=2000,
        class_weight="balanced",
        solver="lbfgs",
    )


def text_vectorizer() -> TfidfVectorizer:
    return TfidfVectorizer(
        tokenizer=tokenize,
        token_pattern=None,
        ngram_range=(1, 2),
        min_df=2,
        max_features=2500,
        sublinear_tf=True,
    )


def text_pipeline() -> Pipeline:
    return Pipeline([("text", text_vectorizer()), ("clf", _classifier())])


def structure_pipeline() -> Pipeline:
    return Pipeline(
        [
            ("stats", StructuralFeatures()),
            ("scale", StandardScaler()),
            ("clf", _classifier()),
        ]
    )


def combined_pipeline() -> Pipeline:
    union = FeatureUnion(
        [
            ("text", text_vectorizer()),
            (
                "stats",
                Pipeline(
                    [
                        ("extract", StructuralFeatures()),
                        ("scale", StandardScaler()),
                    ]
                ),
            ),
        ]
    )
    return Pipeline([("features", union), ("clf", _classifier())])
