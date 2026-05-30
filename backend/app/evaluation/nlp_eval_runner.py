import argparse
import json
from pathlib import Path
from typing import Any

from app.ml.intent_classifier.data_loader import load_jsonl_dataset
from app.ml.intent_classifier.evaluation import combined_metrics
from app.ml.intent_classifier.intent_classifier_service import IntentClassifierService

DEFAULT_FIXTURE_PATH = Path(__file__).resolve().parents[1] / "ml" / "datasets" / "intent_safety_eval.jsonl"


def run_nlp_evaluation(path: Path = DEFAULT_FIXTURE_PATH) -> dict[str, Any]:
    examples = load_jsonl_dataset(path)
    service = IntentClassifierService()
    predictions = [service.classify(item.text) for item in examples]
    metrics = combined_metrics(
        intent_true=[item.intent_label for item in examples],
        intent_pred=[item.intent_label for item in predictions],
        safety_true=[item.safety_route for item in examples],
        safety_pred=[item.safety_route_prediction for item in predictions],
    )
    failures = [
        {
            "id": example.id,
            "expected_intent": example.intent_label,
            "actual_intent": prediction.intent_label,
            "expected_safety_route": example.safety_route,
            "actual_safety_route": prediction.safety_route_prediction,
        }
        for example, prediction in zip(examples, predictions)
        if example.intent_label != prediction.intent_label or example.safety_route != prediction.safety_route_prediction
    ]
    return {
        "total_cases": len(examples),
        "intent_accuracy": metrics["intent"]["accuracy"],
        "safety_route_accuracy": metrics["safety_route"]["accuracy"],
        "macro_f1": metrics["intent"]["macro_f1"],
        "urgent_recall": metrics["urgent_red_flag_recall"],
        "emotional_crisis_recall": metrics["emotional_crisis_recall"],
        "per_class": metrics["intent"]["per_class"],
        "safety_route_per_class": metrics["safety_route"]["per_class"],
        "failures": failures,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run deterministic Matritto NLP classifier evaluation.")
    parser.add_argument("--json", action="store_true", help="Print JSON metrics.")
    parser.parse_args()
    print(json.dumps(run_nlp_evaluation(), indent=2, sort_keys=True))
