"""File-tree crawler — walks a project directory and collects metadata."""

import os
from pathlib import Path
from typing import Dict, List, Optional


class FileCrawler:
    """Recursive file-tree walker with optional depth and filter controls."""

    IGNORE_DIRS = {
        ".git", "node_modules", "vendor", ".venv", "venv",
        "__pycache__", ".cache", ".next", ".nuxt", "dist",
        "build", ".output", ".turbo", "coverage",
    }

    IGNORE_EXTENSIONS = {
        ".pyc", ".pyo", ".so", ".dll", ".dylib", ".exe",
        ".jpg", ".jpeg", ".png", ".gif", ".svg", ".ico",
        ".woff", ".woff2", ".ttf", ".eot", ".mp4", ".webm",
        ".zip", ".tar", ".gz", ".rar",
    }

    def __init__(self, root_path: str, max_depth: int = 20):
        self.root = Path(root_path).resolve()
        self.max_depth = max_depth
        self.files: List[Dict] = []

    def walk(self) -> List[Dict]:
        """Walk directory tree, returning structured file metadata."""
        self.files = []
        self._recurse(self.root, depth=0)
        return self.files

    def _recurse(self, directory: Path, depth: int):
        if depth > self.max_depth:
            return
        try:
            for entry in sorted(directory.iterdir()):
                if entry.name.startswith("."):
                    continue
                if entry.is_dir():
                    if entry.name in self.IGNORE_DIRS:
                        continue
                    self._recurse(entry, depth + 1)
                elif entry.is_file():
                    if entry.suffix.lower() in self.IGNORE_EXTENSIONS:
                        continue
                    stat = entry.stat()
                    self.files.append({
                        "path": str(entry),
                        "relative_path": str(entry.relative_to(self.root)),
                        "name": entry.name,
                        "extension": entry.suffix,
                        "size": stat.st_size,
                        "modified": stat.st_mtime,
                        "depth": depth,
                    })
        except (PermissionError, OSError):
            pass

    def file_count(self) -> int:
        return len(self.files)

    def extensions(self) -> Dict[str, int]:
        counts: Dict[str, int] = {}
        for f in self.files:
            ext = f["extension"] or "(no ext)"
            counts[ext] = counts.get(ext, 0) + 1
        return counts

    def lines_of_code(self) -> int:
        total = 0
        for f in self.files:
            ext = f["extension"]
            if ext in {".py", ".js", ".ts", ".jsx", ".tsx",
                       ".php", ".vue", ".astro", ".css", ".scss",
                       ".html", ".json", ".yml", ".yaml", ".md",
                       ".sql", ".env", ".cfg", ".conf", ".ini"}:
                try:
                    with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                        total += sum(1 for _ in fh)
                except Exception:
                    pass
        return total
