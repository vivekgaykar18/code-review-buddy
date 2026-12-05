"""Explain one beginner Python file in plain language."""

from __future__ import annotations

import argparse
import ast
from pathlib import Path

import joblib
import numpy as np

from review_buddy.explain import explanation_for
from review_buddy.paths import artifact_path


def load_model():
    path = artifact_path()
    if not path.exists():
        raise SystemExit(
            "No trained model found. From the project folder run: python -m review_buddy.train"
        )
    return joblib.load(path)


def review_code(code: str, model=None) -> dict:
    model = load_model() if model is None else model
    probabilities = model.predict_proba([code])[0]
    classes = [str(label) for label in model.named_steps["clf"].classes_]
    order = np.argsort(probabilities)[::-1]
    best = int(order[0])
    label = classes[best]
    info = explanation_for(label)
    syntax_hint = None
    try:
        ast.parse(code)
    except SyntaxError as exc:
        syntax_hint = f"Python says: {exc.msg} (line {exc.lineno})."
    alternatives = [
        (classes[int(index)], float(probabilities[int(index)]))
        for index in order[1:4]
    ]
    return {
        "label": label,
        "heading": info["heading"],
        "meaning": info["meaning"],
        "next": list(info["next"]),
        "score": float(probabilities[best]),
        "alternatives": alternatives,
        "syntax_hint": syntax_hint,
    }


def format_review(result: dict) -> str:
    lines = [
        result["heading"],
        f"Category: {result['label']} ({result['score']:.0%} of the model score)",
        "",
        result["meaning"],
    ]
    if result["syntax_hint"]:
        lines.extend(["", result["syntax_hint"]])
    lines.extend(["", "What to try next"])
    for index, step in enumerate(result["next"], start=1):
        lines.append(f"{index}. {step}")
    lines.extend(["", "Other categories the model considered"])
    for label, score in result["alternatives"]:
        lines.append(f"- {label}: {score:.0%}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Review a beginner Python snippet and name the likely issue."
    )
    parser.add_argument("path", nargs="?", help="Path to a .py file")
    parser.add_argument("--code", help="Python source to review instead of a file")
    args = parser.parse_args(argv)
    if args.code:
        source = args.code
    elif args.path:
        source = Path(args.path).read_text(encoding="utf-8")
    else:
        parser.error("Pass a .py file or --code.")
    print(format_review(review_code(source)))
    return 0
