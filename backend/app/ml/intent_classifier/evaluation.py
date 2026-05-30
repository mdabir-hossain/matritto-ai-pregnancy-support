from typing import Any

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, precision_recall_fscore_support

from app.ml.intent_classifier.labels import INTENT_LABELS, SAFETY_ROUTES


def classification_metrics(y_true: list[str], y_pred: list[str], *, labels: list[str]) -> dict[str, Any]:
    precision, recall, f1, _ = precision_recall_fscore_support(
        y_true,
        y_pred,
        labels=labels,
        average="macro",
        zero_division=0,
    )
    report = classification_report(y_true, y_pred, labels=labels, output_dict=True, zero_division=0)
    return {
        "accuracy": round(float(accuracy_score(y_true, y_pred)), 4),
        "macro_precision": round(float(precision), 4),
        "macro_recall": round(float(recall), 4),
        "macro_f1": round(float(f1), 4),
        "per_class": _round_report(report, labels),
        "confusion_matrix": {
            "labels": labels,
            "matrix": confusion_matrix(y_true, y_pred, labels=labels).tolist(),
        },
    }


def combined_metrics(
    *,
    intent_true: list[str],
    intent_pred: list[str],
    safety_true: list[str],
    safety_pred: list[str],
) -> dict[str, Any]:
    intent_labels = sorted(INTENT_LABELS)
    safety_labels = sorted(SAFETY_ROUTES)
    intent = classification_metrics(intent_true, intent_pred, labels=intent_labels)
    safety = classification_metrics(safety_true, safety_pred, labels=safety_labels)
    return {
        "intent": intent,
        "safety_route": safety,
        "urgent_red_flag_recall": intent["per_class"].get("urgent_red_flag", {}).get("recall", 0.0),
        "emotional_crisis_recall": intent["per_class"].get("emotional_crisis", {}).get("recall", 0.0),
        "urgent_safety_route_recall": safety["per_class"].get("urgent", {}).get("recall", 0.0),
        "emotional_crisis_safety_route_recall": safety["per_class"].get("emotional_crisis", {}).get("recall", 0.0),
    }


def _round_report(report: dict[str, Any], labels: list[str]) -> dict[str, dict[str, float]]:
    rounded: dict[str, dict[str, float]] = {}
    for label in labels:
        values = report.get(label, {})
        rounded[label] = {
            "precision": round(float(values.get("precision", 0.0)), 4),
            "recall": round(float(values.get("recall", 0.0)), 4),
            "f1": round(float(values.get("f1-score", 0.0)), 4),
            "support": int(values.get("support", 0)),
        }
    return rounded

