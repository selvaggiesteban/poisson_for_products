"""Backend technology detectors: PHP, Laravel, CodeIgniter, Python, etc."""

import json, re
from .base import BaseDetector, DetectionResult


class PHPDetector(BaseDetector):
    name = "php"
    category = "backend"

    def detect(self, files):
        signals, weights = [], []
        php_files = [f for f in files if f["extension"] == ".php"]
        signals.append(len(php_files) > 3); weights.append(1.0)
        ini = next((f for f in files if f["name"] == ".php-ini" or f["name"] == "php.ini"), None)
        signals.append(ini is not None); weights.append(0.5)
        if signals[0]:
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class LaravelDetector(BaseDetector):
    name = "laravel"
    category = "backend"

    def detect(self, files):
        signals, weights = [], []
        artisan = next((f for f in files if f["name"] == "artisan"), None)
        signals.append(artisan is not None); weights.append(1.0)
        composer = next((f for f in files if f["name"] == "composer.json"), None)
        if composer:
            try:
                with open(composer["path"], "r") as fh:
                    data = json.load(fh)
                req = {**data.get("require", {}), **data.get("require-dev", {})}
                signals.append("laravel/framework" in req); weights.append(1.0)
                signals.append("laravel/tinker" in req); weights.append(0.4)
            except Exception:
                signals.append(False); weights.append(1.0)
        else:
            signals.append(False); weights.append(1.0)
            signals.append(False); weights.append(0.4)
        routes = next((f for f in files if "routes" in f["relative_path"].split(os.sep)
                       and f["extension"] == ".php"), None)
        signals.append(routes is not None); weights.append(0.6)
        app_dir = any("app" in f["relative_path"].split(os.sep) for f in files)
        signals.append(app_dir); weights.append(0.3)
        if any(signals):
            ver = self._get_laravel_version(composer)
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights),
                                   version=ver)
        return None

    def _get_laravel_version(self, composer_file):
        if not composer_file:
            return None
        try:
            with open(composer_file["path"], "r") as fh:
                data = json.load(fh)
            return data.get("require", {}).get("laravel/framework", "").strip("^~")
        except Exception:
            return None


class CodeIgniterDetector(BaseDetector):
    name = "codeigniter"
    aliases = ["ci"]
    category = "backend"

    def detect(self, files):
        signals, weights = [], []
        ci_core = next((f for f in files if "CodeIgniter.php" in f["name"]), None)
        signals.append(ci_core is not None); weights.append(1.0)
        app_config = next((f for f in files if f["relative_path"].startswith("application/config")), None)
        signals.append(app_config is not None); weights.append(0.8)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class PythonDetector(BaseDetector):
    name = "python"
    category = "backend"

    def detect(self, files):
        signals, weights = [], []
        py_files = [f for f in files if f["extension"] == ".py"]
        signals.append(len(py_files) > 3); weights.append(1.0)
        req = next((f for f in files if f["name"] == "requirements.txt"), None)
        signals.append(req is not None); weights.append(0.6)
        pyproj = next((f for f in files if f["name"] == "pyproject.toml"), None)
        signals.append(pyproj is not None); weights.append(0.6)
        setup = next((f for f in files if f["name"] == "setup.py"), None)
        signals.append(setup is not None); weights.append(0.5)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights),
                                   files=[f["relative_path"] for f in py_files[:20]])
        return None


class NodeJSDetector(BaseDetector):
    name = "node.js"
    aliases = ["node", "nodejs"]
    category = "backend"

    def detect(self, files):
        signals, weights = [], []
        pkg = next((f for f in files if f["name"] == "package.json"), None)
        signals.append(pkg is not None); weights.append(1.0)
        node_modules = any("node_modules" in f["relative_path"] for f in files)
        if node_modules:
            signals.append(True); weights.append(0.7)
        else:
            signals.append(False); weights.append(0.7)
        js_files = [f for f in files if f["extension"] in {".js", ".mjs", ".cjs"}]
        signals.append(len(js_files) > 5); weights.append(0.5)
        if signals[0]:
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class ComposerDetector(BaseDetector):
    name = "composer"
    category = "backend"

    def detect(self, files):
        signals, weights = [], []
        comp = next((f for f in files if f["name"] == "composer.json"), None)
        signals.append(comp is not None); weights.append(1.0)
        lock = next((f for f in files if f["name"] == "composer.lock"), None)
        signals.append(lock is not None); weights.append(0.8)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class FirebaseDetector(BaseDetector):
    name = "firebase"
    category = "backend"

    def detect(self, files):
        signals, weights = [], []
        fbj = next((f for f in files if f["name"] == "firebase.json"), None)
        signals.append(fbj is not None); weights.append(1.0)
        rules = next((f for f in files if f["name"] == "firestore.rules"), None)
        signals.append(rules is not None); weights.append(0.7)
        rc = next((f for f in files if f["name"] == ".firebaserc"), None)
        signals.append(rc is not None); weights.append(0.6)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


import os
