"""Next.js parser: extracts pages, API routes, components, layouts."""

import os
from typing import Dict, List


def parse_nextjs_pages(project_path: str) -> List[Dict]:
    pages = []
    for dirname in ("pages", "app"):
        base = os.path.join(project_path, dirname)
        if os.path.isdir(base):
            for root, _, files in os.walk(base):
                for f in files:
                    if f.endswith((".js", ".jsx", ".ts", ".tsx")):
                        pages.append({
                            "route": _path_to_route(os.path.relpath(os.path.join(root, f), base)),
                            "file": os.path.relpath(os.path.join(root, f), project_path),
                        })
    return pages


def parse_nextjs_api_routes(project_path: str) -> List[Dict]:
    apis = []
    for dirname in ("pages/api", "app/api"):
        base = os.path.join(project_path, dirname)
        if os.path.isdir(base):
            for root, _, files in os.walk(base):
                for f in files:
                    if f.endswith((".js", ".jsx", ".ts", ".tsx")):
                        apis.append({
                            "endpoint": _path_to_route(os.path.relpath(os.path.join(root, f), base)),
                            "file": os.path.relpath(os.path.join(root, f), project_path),
                        })
    return apis


def _path_to_route(rel_path: str) -> str:
    route = rel_path.replace("\\", "/")
    route = route.replace("/index", "")
    route = route.replace("page", "")
    route = route.replace("route", "")
    for ext in (".js", ".jsx", ".ts", ".tsx"):
        route = route.replace(ext, "")
    route = route.replace("//", "/")
    route = route.rstrip("/")
    return f"/{route}" if route else "/"


def parse_nextjs(project_path: str) -> Dict:
    return {
        "pages": parse_nextjs_pages(project_path),
        "api_routes": parse_nextjs_api_routes(project_path),
    }
