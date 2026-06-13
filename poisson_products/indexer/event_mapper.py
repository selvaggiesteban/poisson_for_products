"""Event mapper — maps user actions and system events to codebase components."""

from typing import Dict, List

EVENT_TEMPLATES = {
    "page_visit": {"component": "page", "impact": "view"},
    "form_submit": {"component": "form", "impact": "validation"},
    "api_call": {"component": "controller", "impact": "response"},
    "login": {"component": "auth", "impact": "session"},
    "payment": {"component": "payment", "impact": "transaction"},
    "search": {"component": "search", "impact": "query"},
    "upload": {"component": "upload", "impact": "storage"},
    "email": {"component": "mail", "impact": "delivery"},
    "cron": {"component": "job", "impact": "schedule"},
    "deploy": {"component": "deploy", "impact": "release"},
}


def map_event_to_component(event_type: str, tech_stack: Dict) -> Dict:
    template = EVENT_TEMPLATES.get(event_type, {})
    if not template:
        return {"event_type": event_type, "mapped": False}
    return {
        "event_type": event_type,
        "component_target": template["component"],
        "impact_area": template["impact"],
        "mapped": True,
    }


def get_all_event_mappings() -> Dict:
    return EVENT_TEMPLATES
