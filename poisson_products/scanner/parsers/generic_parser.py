"""Generic parser — fallback for technologies without a dedicated parser."""

import os
from typing import Dict, List


def parse_file_structure(project_path: str, extensions: List[str]) -> Dict:
    source_files = []
    for root, dirs, files in os.walk(project_path):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in {
            "node_modules", "vendor", ".venv", "venv", "__pycache__", "dist", "build", "coverage",
        }]
        for f in files:
            if f.endswith(tuple(extensions)):
                source_files.append({
                    "name": f,
                    "path": os.path.relpath(os.path.join(root, f), project_path),
                })
    return {"files": source_files, "count": len(source_files)}
