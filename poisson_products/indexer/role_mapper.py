"""Role mapper — assigns software engineering roles to codebase components."""

from typing import Dict, List


ROLE_PATTERNS = {
    "backend_developer": ["controller", "model", "service", "repository", "middleware"],
    "frontend_developer": ["component", "page", "layout", "view", "hook", "store"],
    "devops_engineer": ["dockerfile", "workflow", "deploy", "terraform", "kubernetes"],
    "full_stack": ["page", "controller", "model", "component", "api"],
    "data_engineer": ["migration", "seeder", "factory", "query", "pipeline"],
    "qa_engineer": ["test", "spec", "cypress", "playwright", "jest", "pest", "phpunit"],
    "security_engineer": ["policy", "guard", "auth", "permission", "middleware"],
    "ai_engineer": ["llm", "prompt", "embedding", "vector", "agent"],
}


def map_roles(detected_techs: List[str], parsed_components: Dict) -> Dict[str, float]:
    scores = {}
    for role, patterns in ROLE_PATTERNS.items():
        score = 0.0
        total = 0
        for comp_name, comp_list in parsed_components.items():
            if isinstance(comp_list, list):
                for item in comp_list:
                    name = item.get("name", "") if isinstance(item, dict) else str(item)
                    name_lower = name.lower()
                    for p in patterns:
                        if p in name_lower:
                            score += 1.0
                            break
                    total += 1
        scores[role] = round(score / max(total, 1) * 100, 1)
    return scores
