"""JSON report generator."""

import json
from typing import Any, Dict
from pathlib import Path


def generate_json_report(data: Dict, output_path: str) -> str:
    path = Path(output_path) / "report.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, default=str), encoding="utf-8")
    return str(path)


def generate_html_dashboard(data: Dict, output_path: str) -> str:
    path = Path(output_path) / "dashboard.html"
    path.parent.mkdir(parents=True, exist_ok=True)

    techs = data.get("tech_stack", {})
    tech_rows = ""
    for cat, items in techs.items():
        tech_rows += f"<tr><td>{cat}</td><td>{', '.join(items)}</td></tr>\n"

    events = data.get("simulation_events", [])
    bug_rows = ""
    for e in events[:50]:
        if e.get("severity") in ("critical", "high"):
            bug_rows += (
                f"<tr><td>{e.get('day', '')}</td>"
                f"<td>{e.get('severity', '')}</td>"
                f"<td>{e.get('event_type', '')}</td>"
                f"<td>{e.get('component', '')}</td></tr>\n"
            )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>Poisson Products Dashboard</title>
<style>
body{{font-family:system-ui,sans-serif;margin:2rem;background:#f8fafc;color:#0f172a}}
h1,h2{{color:#1e293b}}
table{{border-collapse:collapse;width:100%;margin:1rem 0}}
th,td{{text-align:left;padding:0.5rem;border-bottom:1px solid #e2e8f0}}
th{{background:#1e293b;color:#fff}}
.card{{background:#fff;border-radius:8px;padding:1.5rem;box-shadow:0 1px 3px rgba(0,0,0,.1);margin:1rem 0}}
.severity-critical{{color:#dc2626;font-weight:bold}}
.severity-high{{color:#ea580c}}
</style>
</head>
<body>
<h1>Poisson Products Dashboard</h1>
<div class="card"><h2>Tech Stack</h2>
<table><tr><th>Category</th><th>Technologies</th></tr>{tech_rows}</table></div>
<div class="card"><h2>Critical & High Severity Events (top 50)</h2>
<table><tr><th>Day</th><th>Severity</th><th>Type</th><th>Component</th></tr>{bug_rows}</table></div>
</body>
</html>"""

    path.write_text(html, encoding="utf-8")
    return str(path)
