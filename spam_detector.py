from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

import joblib


@dataclass(frozen=True)
class PredictionResult:
    label: str
    confidence: Optional[float]


class SpamDetector:
    def __init__(self, model_path: Path):
        self.model_path = model_path
        self.pipeline = joblib.load(model_path)

    def _get_classes(self):
        classes = getattr(self.pipeline, "classes_", None)
        if classes is not None:
            return list(classes)

        named_steps = getattr(self.pipeline, "named_steps", None)
        if named_steps and "clf" in named_steps:
            classes = getattr(named_steps["clf"], "classes_", None)
            if classes is not None:
                return list(classes)

        return []

    @staticmethod
    def _normalize_label(label) -> str:
        if label in (0, "0"):
            return "ham"
        if label in (1, "1"):
            return "spam"
        return str(label).strip().lower()

    def predict(self, text: str) -> PredictionResult:
        text = (text or "").strip()
        if not text:
            return PredictionResult(label="unknown", confidence=None)

        raw_label = self.pipeline.predict([text])[0]
        label = self._normalize_label(raw_label)

        confidence = None
        if hasattr(self.pipeline, "predict_proba"):
            proba = self.pipeline.predict_proba([text])[0]
            classes = self._get_classes()
            if classes:
                normalized_classes = [self._normalize_label(c) for c in classes]
                if label in normalized_classes:
                    confidence = float(proba[normalized_classes.index(label)])

        return PredictionResult(label=str(label), confidence=confidence)


def load_default_detector(project_dir: Path) -> SpamDetector:
    model_path = project_dir / "models" / "spam_detector.joblib"
    if not model_path.exists():
        raise FileNotFoundError(
            "Model not found. Create 'models/spam_detector.joblib' first (either by exporting your already-trained notebook model, or by running: python train.py)"
        )
    return SpamDetector(model_path=model_path)
