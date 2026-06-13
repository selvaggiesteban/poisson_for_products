"""Feature gap analyzer — compares codebase against best-practice knowledge library."""

from typing import Dict, List, Optional
from ..indexer.project_index import ProjectIndex


class FeatureGapAnalyzer:
    """Identifies missing features by comparing codebase structure against
    best-practice expectations from the knowledge library.
    """

    def __init__(self, project_index: ProjectIndex):
        self.index = project_index
        self.gaps: List[Dict] = []

    def run(self) -> List[Dict]:
        self.gaps = []
        techs = self.index.tech_list()
        components = self.index.parsed_components

        checks = {
            "api_routes": {"keywords": ["api", "endpoint", "route"], "weight": 0.8},
            "tests": {"keywords": ["test", "spec", "jest", "pest", "phpunit"], "weight": 1.0},
            "validation": {"keywords": ["valid", "rule", "request"], "weight": 0.7},
            "auth": {"keywords": ["auth", "login", "guard", "sanctum"], "weight": 0.9},
            "documentation": {"keywords": ["readme", "docs", "swagger", "openapi"], "weight": 0.5},
        }

        for tech in techs:
            for check_name, check_config in checks.items():
                found = any(
                    kw in str(components).lower()
                    for kw in check_config["keywords"]
                )
                if not found:
                    self.gaps.append({
                        "technology": tech,
                        "missing_feature": check_name,
                        "impact": check_config["weight"],
                    })

        return self.gaps

    def summary(self) -> Dict:
        return {
            "total_gaps": len(self.gaps),
            "by_technology": self._group_by_tech(),
        }

    def _group_by_tech(self) -> Dict:
        groups = {}
        for g in self.gaps:
            tech = g["technology"]
            if tech not in groups:
                groups[tech] = []
            groups[tech].append(g["missing_feature"])
        return groups
