"""Train the review classifier and write the figures used in the README."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score
from sklearn.model_selection import StratifiedGroupKFold, cross_val_score

from review_buddy.baseline import majority_labels, rule_labels
from review_buddy.dataset import LABELS, build_dataframe
from review_buddy.features import (
    NUMERIC_FEATURES,
    combined_pipeline,
    structure_pipeline,
    text_pipeline,
)
from review_buddy.paths import artifact_path, data_path, reports_dir
from review_buddy.split import grouped_holdout

SEMANTIC = [label for label in LABELS if label != "syntax"]
PALETTE = sns.color_palette("colorblind")


def metric_block(y_true, y_pred) -> dict:
    per_class = f1_score(
        y_true,
        y_pred,
        average=None,
        labels=LABELS,
        zero_division=0,
    )
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "macro_f1": float(
            f1_score(y_true, y_pred, average="macro", labels=LABELS, zero_division=0)
        ),
        "semantic_macro_f1": float(
            f1_score(
                y_true,
                y_pred,
                average="macro",
                labels=SEMANTIC,
                zero_division=0,
            )
        ),
        "per_class_f1": {label: float(score) for label, score in zip(LABELS, per_class)},
    }


def _top_coefficients(pipeline, feature_names: np.ndarray, k: int = 8) -> dict:
    classifier = pipeline.named_steps["clf"]
    report = {}
    for index, label in enumerate(classifier.classes_):
        coef = classifier.coef_[index]
        order = np.argsort(coef)[-k:][::-1]
        report[str(label)] = [
            {"feature": str(feature_names[position]), "coefficient": float(coef[position])}
            for position in order
        ]
    return report


def _confusion_pairs(y_true, y_pred, limit: int = 6) -> list[dict]:
    matrix = confusion_matrix(y_true, y_pred, labels=LABELS)
    pairs = []
    for row, true_label in enumerate(LABELS):
        for col, predicted in enumerate(LABELS):
            if row != col and matrix[row, col] > 0:
                pairs.append(
                    {
                        "true": true_label,
                        "predicted": predicted,
                        "count": int(matrix[row, col]),
                    }
                )
    pairs.sort(key=lambda item: item["count"], reverse=True)
    return pairs[:limit]


def _style() -> None:
    sns.set_theme(style="whitegrid", context="notebook")


def _save_balance(frame: pd.DataFrame, folder: Path) -> None:
    _style()
    order = frame["label"].value_counts().reindex(LABELS)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    sns.barplot(x=list(order.index), y=order.values, hue=list(order.index), palette=PALETTE, legend=False, ax=ax)
    ax.set_xlabel("Issue category")
    ax.set_ylabel("Snippets")
    ax.set_title("How many beginner snippets are in each category")
    fig.tight_layout()
    fig.savefig(folder / "class_balance.png", dpi=140)
    plt.close(fig)


def _save_comparison(scores: dict, folder: Path) -> None:
    _style()
    rows = []
    for name, block in scores.items():
        rows.append({"model": name, "score": block["macro_f1"], "kind": "All 6 categories"})
        rows.append(
            {
                "model": name,
                "score": block["semantic_macro_f1"],
                "kind": "Without syntax",
            }
        )
    plot_df = pd.DataFrame(rows)
    fig, ax = plt.subplots(figsize=(9, 4.8))
    sns.barplot(data=plot_df, x="model", y="score", hue="kind", palette="colorblind", ax=ax)
    ax.set_ylim(0, 1)
    ax.set_xlabel("")
    ax.set_ylabel("Macro F1")
    ax.set_title("Test score: baselines and models")
    ax.legend(title="")
    fig.tight_layout()
    fig.savefig(folder / "model_comparison.png", dpi=140)
    plt.close(fig)


def _save_confusion(y_true, y_pred, folder: Path) -> None:
    _style()
    matrix = confusion_matrix(y_true, y_pred, labels=LABELS)
    fig, ax = plt.subplots(figsize=(7.2, 6))
    sns.heatmap(
        matrix,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=LABELS,
        yticklabels=LABELS,
        ax=ax,
        cbar=False,
    )
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")
    ax.set_title("Held-out families: combined model")
    fig.tight_layout()
    fig.savefig(folder / "confusion_matrix.png", dpi=140)
    plt.close(fig)


def _save_per_class(scores: dict, folder: Path) -> None:
    _style()
    rows = []
    for name, block in scores.items():
        if name not in {"Rules", "Text", "Structure", "Combined"}:
            continue
        for label, score in block["per_class_f1"].items():
            rows.append({"model": name, "label": label, "f1": score})
    plot_df = pd.DataFrame(rows)
    fig, ax = plt.subplots(figsize=(10, 4.8))
    sns.barplot(data=plot_df, x="label", y="f1", hue="model", palette="colorblind", ax=ax)
    ax.set_ylim(0, 1)
    ax.set_xlabel("Issue category")
    ax.set_ylabel("F1")
    ax.set_title("Per-category F1 on held-out families")
    fig.tight_layout()
    fig.savefig(folder / "per_class_f1.png", dpi=140)
    plt.close(fig)


def run_experiment(save: bool = True) -> dict:
    frame = build_dataframe()
    train, test = grouped_holdout(frame)
    y_train = train["label"]
    y_test = test["label"]

    models = {
        "Text": text_pipeline(),
        "Structure": structure_pipeline(),
        "Combined": combined_pipeline(),
    }
    fitted = {}
    predictions = {
        "Majority": majority_labels(y_train, len(test)),
        "Rules": rule_labels(test["code"]),
    }
    for name, pipeline in models.items():
        pipeline.fit(train["code"], y_train)
        predictions[name] = pipeline.predict(test["code"])
        fitted[name] = pipeline

    scores = {name: metric_block(y_test, pred) for name, pred in predictions.items()}
    cv = StratifiedGroupKFold(n_splits=3, shuffle=True, random_state=42)
    cv_scores = cross_val_score(
        combined_pipeline(),
        train["code"],
        y_train,
        groups=train["family"],
        cv=cv,
        scoring="f1_macro",
    )

    text_model = fitted["Text"]
    token_names = text_model.named_steps["text"].get_feature_names_out()
    structure_model = fitted["Structure"]

    report = {
        "n_snippets": int(len(frame)),
        "n_families": int(frame["family"].nunique()),
        "n_train": int(len(train)),
        "n_test": int(len(test)),
        "n_train_families": int(train["family"].nunique()),
        "n_test_families": int(test["family"].nunique()),
        "test_families": sorted(test["family"].unique().tolist()),
        "cv_macro_f1_mean": float(cv_scores.mean()),
        "cv_macro_f1_std": float(cv_scores.std()),
        "scores": scores,
        "top_confusions": _confusion_pairs(y_test, predictions["Combined"]),
        "top_tokens": _top_coefficients(text_model, np.asarray(token_names)),
        "structure_coefficients": _top_coefficients(
            structure_model,
            np.asarray(NUMERIC_FEATURES),
            k=6,
        ),
        "split": "25% of families held out inside each label, seed 42",
        "model": "TF-IDF token unigrams and bigrams, scaled structural counts, logistic regression",
    }

    if save:
        csv_path = data_path()
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        frame.to_csv(csv_path, index=False)

        folder = reports_dir()
        folder.mkdir(parents=True, exist_ok=True)
        _save_balance(frame, folder)
        _save_comparison(scores, folder)
        _save_confusion(y_test, predictions["Combined"], folder)
        _save_per_class(scores, folder)

        preview = test[["snippet_id", "label", "family", "why", "code"]].copy()
        preview["predicted"] = predictions["Combined"]
        preview["correct"] = preview["label"] == preview["predicted"]
        preview.to_csv(folder / "test_predictions.csv", index=False)
        (folder / "metrics.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

        destination = artifact_path()
        destination.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(fitted["Combined"], destination)

    return report


def main() -> None:
    report = run_experiment(save=True)
    combined = report["scores"]["Combined"]
    print(f"Snippets: {report['n_snippets']}  Families: {report['n_families']}")
    print(f"Train: {report['n_train']}  Test: {report['n_test']}")
    print(
        "Combined macro F1: "
        f"{combined['macro_f1']:.3f}  "
        f"without syntax: {combined['semantic_macro_f1']:.3f}  "
        f"accuracy: {combined['accuracy']:.3f}"
    )
    print(
        "Train-only CV macro F1: "
        f"{report['cv_macro_f1_mean']:.3f} ± {report['cv_macro_f1_std']:.3f}"
    )
    for name, block in report["scores"].items():
        print(f"{name:12} macro F1 {block['macro_f1']:.3f}  semantic {block['semantic_macro_f1']:.3f}")
    print(f"Wrote {data_path()}")
    print(f"Wrote {reports_dir()}")
    print(f"Wrote {artifact_path()}")


if __name__ == "__main__":
    main()
