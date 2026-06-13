"""Base detector class — all technology detectors inherit from this."""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Set


class BaseDetector(ABC):
    """Abstract base for a technology detector.

    Each subclass implements `detect(scan)` which returns a
    `DetectionResult` if the technology is found, else None.
    """

    name: str = "base"
    aliases: List[str] = []
    category: str = "general"

    @abstractmethod
    def detect(self, files: List[Dict]) -> Optional[Dict]:
        ...

    def confidence(self, signals: List[bool], weights: List[float]) -> float:
        total = sum(w for s, w in zip(signals, weights) if s)
        max_total = sum(weights)
        return round(total / max_total, 3) if max_total > 0 else 0.0


class DetectionResult:
    """Canonical detection output."""

    def __init__(self, name: str, category: str, confidence: float,
                 version: Optional[str] = None,
                 files: Optional[List[str]] = None,
                 metadata: Optional[Dict] = None):
        self.name = name
        self.category = category
        self.confidence = confidence
        self.version = version
        self.files = files or []
        self.metadata = metadata or {}

    def to_dict(self) -> Dict:
        return {
            "name": self.name,
            "category": self.category,
            "confidence": self.confidence,
            "version": self.version,
            "files": self.files,
        }
