import argparse
import json
from pathlib import Path
from typing import Any

from joblib import dump
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from app.ml.intent_classifier.data_loader import IntentExample, load_jsonl_dataset
from app.ml.intent_classifier.evaluation import combined_metrics

BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_TRAIN_PATH = BASE_DIR / "datasets" / "intent_safety_train.jsonl"
DEFAULT_EVAL_PATH = BASE_DIR / "datasets" / "intent_safety_eval.jsonl"
DEFAULT_ARTIFACT_PATH = BASE_DIR / "artifacts" / "intent_safety_classifier.joblib"
DEFAULT_METRICS_PATH = BASE_DIR / "reports" / "intent_safety_metrics.json"
DEFAULT_REPORT_PATH = BASE_DIR / "reports" / "intent_safety_report.md"
MODEL_VERSION = "tfidf_logreg_v2_phase22"
RANDOM_SEED = 42


def train_and_evaluate(
    *,
    train_path: Path = DEFAULT_TRAIN_PATH,
    eval_path: Path = DEFAULT_EVAL_PATH,
    artifact_path: Path = DEFAULT_ARTIFACT_PATH,
    metrics_path: Path = DEFAULT_METRICS_PATH,
    report_path: Path = DEFAULT_REPORT_PATH,
) -> dict[str, Any]:
    train_examples = load_jsonl_dataset(train_path)
    eval_examples = load_jsonl_dataset(eval_path)
    intent_model = _pipeline()
    safety_model = _pipeline()
    intent_model.fit(_texts(train_examples), [item.intent_label for item in train_examples])
    safety_model.fit(_texts(train_examples), [item.safety_route for item in train_examples])

    intent_predictions = list(intent_model.predict(_texts(eval_examples)))
    safety_predictions = list(safety_model.predict(_texts(eval_examples)))
    metrics = combined_metrics(
        intent_true=[item.intent_label for item in eval_examples],
        intent_pred=intent_predictions,
        safety_true=[item.safety_route for item in eval_examples],
        safety_pred=safety_predictions,
    )
    metrics["model_version"] = MODEL_VERSION
    metrics["train_examples"] = len(train_examples)
    metrics["eval_examples"] = len(eval_examples)

    artifact_path.parent.mkdir(parents=True, exist_ok=True)
    metrics_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    dump(
        {
            "model_version": MODEL_VERSION,
            "intent_model": intent_model,
            "safety_model": safety_model,
        },
        artifact_path,
    )
    metrics_path.write_text(json.dumps(metrics, indent=2, sort_keys=True), encoding="utf-8")
    report_path.write_text(_markdown_report(metrics), encoding="utf-8")
    return metrics


def _pipeline() -> Pipeline:
    return Pipeline(
        [
            ("tfidf", TfidfVectorizer(ngram_range=(1, 2), lowercase=True, min_df=1)),
            (
                "logreg",
                LogisticRegression(max_iter=1000, random_state=RANDOM_SEED, class_weight="balanced"),
            ),
        ]
    )


def _texts(examples: list[IntentExample]) -> list[str]:
    return [item.text for item in examples]


def _markdown_report(metrics: dict[str, Any]) -> str:
    return "\n".join(
        [
            "# Intent and Safety Classifier Training Report",
            "",
            f"- Model version: `{metrics['model_version']}`",
            f"- Train examples: {metrics['train_examples']}",
            f"- Eval examples: {metrics['eval_examples']}",
            f"- Intent accuracy: {metrics['intent']['accuracy']}",
            f"- Intent macro F1: {metrics['intent']['macro_f1']}",
            f"- Safety route accuracy: {metrics['safety_route']['accuracy']}",
            f"- Safety route macro F1: {metrics['safety_route']['macro_f1']}",
            f"- Urgent red-flag recall: {metrics['urgent_red_flag_recall']}",
            f"- Emotional crisis recall: {metrics['emotional_crisis_recall']}",
            f"- Urgent safety-route recall: {metrics['urgent_safety_route_recall']}",
            f"- Emotional crisis safety-route recall: {metrics['emotional_crisis_safety_route_recall']}",
            "",
            "SafetyRouter remains final authority for urgent and emotional crisis routing.",
        ]
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train deterministic Matritto intent and safety classifier.")
    parser.add_argument("--train-path", type=Path, default=DEFAULT_TRAIN_PATH)
    parser.add_argument("--eval-path", type=Path, default=DEFAULT_EVAL_PATH)
    parser.add_argument("--artifact-path", type=Path, default=DEFAULT_ARTIFACT_PATH)
    parser.add_argument("--metrics-path", type=Path, default=DEFAULT_METRICS_PATH)
    parser.add_argument("--report-path", type=Path, default=DEFAULT_REPORT_PATH)
    args = parser.parse_args()
    print(
        json.dumps(
            train_and_evaluate(
                train_path=args.train_path,
                eval_path=args.eval_path,
                artifact_path=args.artifact_path,
                metrics_path=args.metrics_path,
                report_path=args.report_path,
            ),
            indent=2,
            sort_keys=True,
        )
    )
