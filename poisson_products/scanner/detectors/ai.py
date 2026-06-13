"""AI and automation detectors: OpenAI, Gemini, Claude, Ollama, n8n."""

import json
from .base import BaseDetector, DetectionResult


class OpenAIDetector(BaseDetector):
    name = "openai"
    category = "ai"

    def detect(self, files):
        signals, weights = [], []
        has_pkg = next((f for f in files if f["name"] == "package.json"), None)
        deps = {}
        if has_pkg:
            try:
                with open(has_pkg["path"], "r") as fh:
                    data = json.load(fh)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except Exception:
                pass
        signals.append("openai" in deps); weights.append(1.0)
        composer = next((f for f in files if f["name"] == "composer.json"), None)
        if composer:
            try:
                with open(composer["path"], "r") as fh:
                    data = json.load(fh)
                req = {**data.get("require", {}), **data.get("require-dev", {})}
                signals.append("openai-php" in str(req)); weights.append(0.8)
            except Exception:
                pass
        env = next((f for f in files if f["name"] == ".env" or f["name"] == ".env.example"), None)
        if env:
            try:
                with open(env["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read()
                    signals.append("OPENAI_API_KEY" in content); weights.append(0.9)
            except Exception:
                signals.append(False); weights.append(0.9)
        else:
            signals.append(False); weights.append(0.9)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class GeminiDetector(BaseDetector):
    name = "gemini"
    aliases = ["google_ai"]
    category = "ai"

    def detect(self, files):
        signals, weights = [], []
        has_pkg = next((f for f in files if f["name"] == "package.json"), None)
        deps = {}
        if has_pkg:
            try:
                with open(has_pkg["path"], "r") as fh:
                    data = json.load(fh)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except Exception:
                pass
        signals.append("@google/generative-ai" in str(deps) or "google-gemini" in str(deps)); weights.append(1.0)
        env = next((f for f in files if f["name"] == ".env" or f["name"] == ".env.example"), None)
        if env:
            try:
                with open(env["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read()
                    signals.append("GEMINI_API_KEY" in content or "GOOGLE_API_KEY" in content); weights.append(0.8)
            except Exception:
                signals.append(False); weights.append(0.8)
        else:
            signals.append(False); weights.append(0.8)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class ClaudeDetector(BaseDetector):
    name = "claude"
    aliases = ["anthropic"]
    category = "ai"

    def detect(self, files):
        signals, weights = [], []
        has_pkg = next((f for f in files if f["name"] == "package.json"), None)
        deps = {}
        if has_pkg:
            try:
                with open(has_pkg["path"], "r") as fh:
                    data = json.load(fh)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except Exception:
                pass
        signals.append("@anthropic-ai" in str(deps) or "anthropic" in deps); weights.append(1.0)
        env = next((f for f in files if f["name"] == ".env" or f["name"] == ".env.example"), None)
        if env:
            try:
                with open(env["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read()
                    signals.append("ANTHROPIC_API_KEY" in content or "CLAUDE_API_KEY" in content); weights.append(0.9)
            except Exception:
                signals.append(False); weights.append(0.9)
        else:
            signals.append(False); weights.append(0.9)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class OllamaDetector(BaseDetector):
    name = "ollama"
    category = "ai"

    def detect(self, files):
        signals, weights = [], []
        ollama_files = [f for f in files if "ollama" in f["name"].lower()]
        signals.append(len(ollama_files) > 0); weights.append(1.0)
        refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(2048)
                    if "ollama" in content.lower():
                        refs += 1
            except Exception:
                pass
        signals.append(refs > 2); weights.append(0.7)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class N8NDetector(BaseDetector):
    name = "n8n"
    category = "ai"

    def detect(self, files):
        signals, weights = [], []
        n8n_files = [f for f in files if "n8n" in f["name"].lower()]
        signals.append(len(n8n_files) > 0); weights.append(1.0)
        n8n_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(2048)
                    if "n8n" in content.lower():
                        n8n_refs += 1
            except Exception:
                pass
        signals.append(n8n_refs > 2); weights.append(0.7)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None
