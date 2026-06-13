"""UX analyzer — evaluates UI/UX quality based on frontend design principles."""

from typing import Dict, List


UX_PRINCIPLES = {
    "responsive_design": {"files": [".css", ".scss"], "patterns": ["@media", "flex", "grid"]},
    "accessibility": {"files": [".html", ".jsx", ".tsx", ".vue", ".astro"], "patterns": ["aria-", "role=", "alt="]},
    "loading_states": {"files": [".jsx", ".tsx", ".vue", ".js"], "patterns": ["loading", "skeleton", "spinner"]},
    "error_handling": {"files": [".jsx", ".tsx", ".vue", ".js", ".php"], "patterns": ["try", "catch", "error"]},
    "form_validation": {"files": [".jsx", ".tsx", ".vue", ".js"], "patterns": ["valid", "required", "pattern"]},
    "dark_mode": {"files": [".css", ".scss"], "patterns": ["dark", "prefers-color-scheme"]},
    "animations": {"files": [".css", ".scss", ".js"], "patterns": ["transition", "animation", "keyframes"]},
}


class UXAnalyzer:
    """Analyzes codebase for UX quality signals."""

    def __init__(self, files: List[Dict]):
        self.files = files
        self.scores: Dict[str, float] = {}

    def run(self) -> Dict:
        self.scores = {}
        for principle, config in UX_PRINCIPLES.items():
            matched_files = [f for f in self.files if f.get("extension", "") in config["files"]]
            pattern_count = 0
            for f in matched_files[:100]:
                try:
                    with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                        content = fh.read(4096)
                        for pat in config["patterns"]:
                            if pat in content:
                                pattern_count += 1
                                break
                except Exception:
                    pass
            score = min(1.0, pattern_count / max(len(matched_files) * 0.3, 1))
            self.scores[principle] = round(score, 3)

        return self.scores

    def summary(self) -> Dict:
        avg = sum(self.scores.values()) / max(len(self.scores), 1)
        return {
            "principles": self.scores,
            "average_score": round(avg, 3),
            "critical_issues": [k for k, v in self.scores.items() if v < 0.3],
        }
