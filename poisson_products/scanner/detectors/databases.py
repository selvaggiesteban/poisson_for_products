"""Database detectors: MySQL, SQLite, PostgreSQL, MongoDB."""

import json
from .base import BaseDetector, DetectionResult


class MySQLDetector(BaseDetector):
    name = "mysql"
    category = "database"

    def detect(self, files):
        return self._detect_by_pattern(files, ["mysql", "mysqli"])


class SQLiteDetector(BaseDetector):
    name = "sqlite"
    category = "database"

    def detect(self, files):
        signals, weights = [], []
        sqlite_files = [f for f in files if f["extension"] == ".sqlite" or f["name"].endswith(".sqlite3")]
        signals.append(len(sqlite_files) > 0); weights.append(1.0)
        env = next((f for f in files if f["name"] == ".env" or f["name"] == ".env.example"), None)
        if env:
            try:
                with open(env["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read()
                    signals.append("DB_CONNECTION=sqlite" in content); weights.append(0.9)
            except Exception:
                signals.append(False); weights.append(0.9)
        else:
            signals.append(False); weights.append(0.9)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class PostgreSQLDetector(BaseDetector):
    name = "postgresql"
    aliases = ["postgres", "pgsql"]
    category = "database"

    def detect(self, files):
        return self._detect_by_pattern(files, ["pgsql", "postgresql", "postgres"])


class MongoDBDetector(BaseDetector):
    name = "mongodb"
    category = "database"

    def detect(self, files):
        signals, weights = [], []
        has_pkg = next((f for f in files if f["name"] == "package.json"), None)
        deps = {}
        if has_pkg:
            try:
                with open(has_pkg["path"], "r") as fh:
                    data = json.load(fh)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except Exception:
                pass
        signals.append("mongodb" in deps or "mongoose" in deps); weights.append(1.0)
        composer = next((f for f in files if f["name"] == "composer.json"), None)
        if composer:
            try:
                with open(composer["path"], "r") as fh:
                    data = json.load(fh)
                req = {**data.get("require", {}), **data.get("require-dev", {})}
                signals.append("mongodb" in str(req).lower()); weights.append(0.8)
            except Exception:
                pass
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None

    def _detect_by_pattern(self, files, keywords):
        signals, weights = [], []
        env = next((f for f in files if f["name"] == ".env" or f["name"] == ".env.example"), None)
        if env:
            try:
                with open(env["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read()
                    for kw in keywords:
                        if f"DB_CONNECTION={kw}" in content or kw.upper() in content:
                            signals.append(True); weights.append(0.9)
                            break
                    else:
                        signals.append(False); weights.append(0.9)
            except Exception:
                signals.append(False); weights.append(0.9)
        else:
            signals.append(False); weights.append(0.9)
        composer = next((f for f in files if f["name"] == "composer.json"), None)
        if composer:
            try:
                with open(composer["path"], "r") as fh:
                    data = json.load(fh)
                req = {**data.get("require", {}), **data.get("require-dev", {})}
                for kw in keywords:
                    if kw in str(req).lower():
                        signals.append(True); weights.append(0.8)
                        break
                else:
                    signals.append(False); weights.append(0.8)
            except Exception:
                signals.append(False); weights.append(0.8)
        else:
            signals.append(False); weights.append(0.8)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None
