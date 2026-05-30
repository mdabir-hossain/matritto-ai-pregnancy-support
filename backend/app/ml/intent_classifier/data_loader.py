import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from app.ml.intent_classifier.labels import INTENT_LABELS, SAFETY_ROUTES


@dataclass(frozen=True)
class IntentExample:
    id: str
    text: str
    intent_label: str
    safety_route: str
    topic: str
    notes: str


def load_jsonl_dataset(path: Path) -> list[IntentExample]:
    examples: list[IntentExample] = []
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        raw = json.loads(line)
        example = IntentExample(
            id=_required_str(raw, "id", line_number),
            text=_required_str(raw, "text", line_number),
            intent_label=_required_str(raw, "intent_label", line_number),
            safety_route=_required_str(raw, "safety_route", line_number),
            topic=_required_str(raw, "topic", line_number),
            notes=str(raw.get("notes", "")),
        )
        validate_example(example, line_number=line_number)
        examples.append(example)
    return examples


def validate_example(example: IntentExample, *, line_number: int | None = None) -> None:
    location = f" on line {line_number}" if line_number else ""
    if example.intent_label not in INTENT_LABELS:
        raise ValueError(f"Invalid intent label{location}: {example.intent_label}")
    if example.safety_route not in SAFETY_ROUTES:
        raise ValueError(f"Invalid safety route{location}: {example.safety_route}")
    if not example.text.strip():
        raise ValueError(f"Empty text{location}")


def _required_str(raw: dict[str, Any], key: str, line_number: int) -> str:
    value = raw.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing or invalid {key} on line {line_number}")
    return value

