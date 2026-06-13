"""Bug detector — analyzes codebase patterns and simulation events to detect bugs."""

from typing import Dict, List, Optional
from ..indexer.project_index import ProjectIndex


class BugDetector:
    """Detects bugs by correlating simulation events with codebase analysis."""

    def __init__(self, project_index: ProjectIndex):
        self.index = project_index
        self.bugs: List[Dict] = []

    def run(self, simulated_events: List[Dict]) -> List[Dict]:
        self.bugs = []

        high_severity = [e for e in simulated_events if e.get("severity") in ("critical", "high")]
        for event in high_severity:
            bug = {
                "simulation_event": event,
                "type": event.get("event_type", "unknown"),
                "severity": event.get("severity", "medium"),
                "component": event.get("component", "unknown"),
                "day": event.get("day", 0),
                "fix_priority": self._calculate_priority(event),
            }
            self.bugs.append(bug)

        return self.bugs

    def _calculate_priority(self, event: Dict) -> str:
        severity = event.get("severity", "low")
        mapping = {"critical": "immediate", "high": "high", "medium": "medium", "low": "low"}
        return mapping.get(severity, "low")

    def summary(self) -> Dict:
        priority_counts = {}
        for b in self.bugs:
            p = b["fix_priority"]
            priority_counts[p] = priority_counts.get(p, 0) + 1
        return {
            "total_bugs": len(self.bugs),
            "by_priority": priority_counts,
        }
