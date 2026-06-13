"""Productivity tool detectors: VS Code, Trello, Monday, ClickUp."""

from .base import BaseDetector, DetectionResult


class VSCodeDetector(BaseDetector):
    name = "vs_code"
    aliases = ["vscode"]
    category = "productivity"

    def detect(self, files):
        signals, weights = [], []
        vscode_dir = any(".vscode" in f["relative_path"].split(os.sep) for f in files)
        signals.append(vscode_dir); weights.append(1.0)
        launch_json = next((f for f in files if f["name"] == "launch.json" and ".vscode" in f["relative_path"]), None)
        signals.append(launch_json is not None); weights.append(0.7)
        settings_json = next((f for f in files if f["name"] == "settings.json" and ".vscode" in f["relative_path"]), None)
        signals.append(settings_json is not None); weights.append(0.6)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class TrelloDetector(BaseDetector):
    name = "trello"
    category = "productivity"

    def detect(self, files):
        signals, weights = [], []
        trello_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(2048)
                    if "trello" in content.lower():
                        trello_refs += 1
            except Exception:
                pass
        signals.append(trello_refs > 0); weights.append(1.0)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class MondayDetector(BaseDetector):
    name = "monday"
    aliases = ["monday.com"]
    category = "productivity"

    def detect(self, files):
        signals, weights = [], []
        monday_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(2048)
                    if "monday" in content.lower():
                        monday_refs += 1
            except Exception:
                pass
        signals.append(monday_refs > 0); weights.append(1.0)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class ClickUpDetector(BaseDetector):
    name = "clickup"
    category = "productivity"

    def detect(self, files):
        signals, weights = [], []
        clickup_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(2048)
                    if "clickup" in content.lower():
                        clickup_refs += 1
            except Exception:
                pass
        signals.append(clickup_refs > 0); weights.append(1.0)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


import os
