"""Laravel-specific parser: extracts routes, controllers, models, middleware, views."""

import re, os
from typing import Dict, List


def parse_laravel_routes(project_path: str) -> List[Dict]:
    routes = []
    routes_dir = os.path.join(project_path, "routes")
    if not os.path.isdir(routes_dir):
        return routes
    for root, _, files in os.walk(routes_dir):
        for f in files:
            if f.endswith(".php"):
                filepath = os.path.join(root, f)
                try:
                    with open(filepath, "r", encoding="utf-8", errors="ignore") as fh:
                        content = fh.read()
                    for match in re.finditer(
                        r"(?:Route::(get|post|put|patch|delete|any))\s*\(\s*['\"]([^'\"]+)['\"]",
                        content
                    ):
                        routes.append({
                            "method": match.group(1).upper(),
                            "uri": match.group(2),
                            "file": os.path.relpath(filepath, project_path),
                        })
                except Exception:
                    pass
    return routes


def parse_laravel_controllers(project_path: str) -> List[Dict]:
    controllers = []
    app_dir = os.path.join(project_path, "app")
    if not os.path.isdir(app_dir):
        return controllers
    for root, _, files in os.walk(os.path.join(app_dir, "Http", "Controllers")):
        for f in files:
            if f.endswith(".php"):
                controllers.append({
                    "name": f.replace(".php", ""),
                    "path": os.path.relpath(os.path.join(root, f), project_path),
                })
    return controllers


def parse_laravel_models(project_path: str) -> List[Dict]:
    models = []
    models_dir = os.path.join(project_path, "app", "Models")
    if not os.path.isdir(models_dir):
        return models
    for root, _, files in os.walk(models_dir):
        for f in files:
            if f.endswith(".php"):
                models.append({
                    "name": f.replace(".php", ""),
                    "path": os.path.relpath(os.path.join(root, f), project_path),
                })
    return models


def parse_laravel_views(project_path: str) -> List[Dict]:
    views = []
    views_dir = os.path.join(project_path, "resources", "views")
    if not os.path.isdir(views_dir):
        return views
    for root, _, files in os.walk(views_dir):
        for f in files:
            if f.endswith((".blade.php", ".php")):
                views.append({
                    "name": f,
                    "path": os.path.relpath(os.path.join(root, f), project_path),
                })
    return views


def parse_laravel(project_path: str) -> Dict:
    return {
        "routes": parse_laravel_routes(project_path),
        "controllers": parse_laravel_controllers(project_path),
        "models": parse_laravel_models(project_path),
        "views": parse_laravel_views(project_path),
    }
