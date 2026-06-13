"""Project index — unified view of the codebase with knowledge overlay."""

from typing import Dict, List, Optional


class ProjectIndex:
    """Holds the complete indexed representation of a project."""

    def __init__(self, scan_result: Dict, parsed_components: Dict,
                 role_scores: Dict, knowledge_overlay: Optional[Dict] = None):
        self.scan_result = scan_result
        self.parsed_components = parsed_components
        self.role_scores = role_scores
        self.knowledge_overlay = knowledge_overlay or {}

    def tech_list(self) -> List[str]:
        techs = set()
        for category, items in self.scan_result.get("tech_stack", {}).items():
            for item in items:
                techs.add(item)
        return sorted(techs)

    def component_count(self) -> int:
        count = 0
        for items in self.parsed_components.values():
            if isinstance(items, list):
                count += len(items)
        return count

    def summary(self) -> Dict:
        return {
            "project": self.scan_result.get("project"),
            "technologies": self.tech_list(),
            "technology_count": len(self.tech_list()),
            "total_files": self.scan_result.get("total_files", 0),
            "total_lines": self.scan_result.get("total_lines", 0),
            "component_count": self.component_count(),
            "roles": self.role_scores,
        }
