"""Internal communications — Slack and email notifications."""

from typing import Dict, Optional
from pathlib import Path


def generate_slack_message(data: Dict) -> str:
    """Generate a Slack-formatted summary message."""

    metrics = data.get("scan_result", data)
    tech_count = sum(len(v) for v in metrics.get("tech_stack", {}).values())

    lines = [
        "🚀 *Poisson Products Analysis Complete*",
        "",
        f"*Project:* `{metrics.get('project', 'unknown')}`",
        f"*Technologies detected:* {tech_count}",
        f"*Total files:* {metrics.get('total_files', 0)}",
        f"*Total lines:* {metrics.get('total_lines', 0)}",
    ]

    if "bugs" in data:
        bugs = data["bugs"]
        lines.append(f"*Bugs detected:* {len(bugs)}")
        critical = [b for b in bugs if b.get("fix_priority") == "immediate"]
        if critical:
            lines.append(f"  ⚠️ {len(critical)} critical — immediate action required")

    if "feature_gaps" in data:
        lines.append(f"*Feature gaps:* {len(data['feature_gaps'])}")

    return "\n".join(lines)


def save_notification(data: Dict, output_path: str) -> str:
    """Save notification to a markdown file ready for Slack/email."""
    path = Path(output_path) / "team_notification.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    content = generate_slack_message(data)
    path.write_text(content, encoding="utf-8")
    return str(path)
