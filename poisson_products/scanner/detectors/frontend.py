"""Frontend technology detectors: React, Vue, Next.js, Astro, etc."""

import re, json
from pathlib import Path
from .base import BaseDetector, DetectionResult


class ReactDetector(BaseDetector):
    name = "react"
    aliases = ["react.js", "reactjs"]
    category = "frontend"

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
        signals.append("react" in deps); weights.append(1.0)
        signals.append("react-dom" in deps); weights.append(0.8)
        jsx_files = [f for f in files if f["extension"] in {".jsx", ".tsx"}]
        signals.append(len(jsx_files) > 0); weights.append(0.7)
        if signals[0] or signals[1]:
            ver = deps.get("react", "")
            return DetectionResult(self.name, self.category, self.confidence(signals, weights),
                                   version=ver.strip("^~"),
                                   files=[f["relative_path"] for f in jsx_files[:20]])
        return None


class VueDetector(BaseDetector):
    name = "vue.js"
    aliases = ["vue", "vuejs"]
    category = "frontend"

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
        signals.append("vue" in deps); weights.append(1.0)
        vue_files = [f for f in files if f["extension"] == ".vue"]
        signals.append(len(vue_files) > 0); weights.append(0.8)
        if signals[0] or signals[1]:
            ver = deps.get("vue", "")
            return DetectionResult(self.name, self.category, self.confidence(signals, weights),
                                   version=ver.strip("^~"),
                                   files=[f["relative_path"] for f in vue_files[:20]])
        return None


class NextJSDetector(BaseDetector):
    name = "next.js"
    aliases = ["nextjs", "next"]
    category = "frontend"

    def detect(self, files):
        signals, weights = [], []
        next_config = next((f for f in files if f["name"].startswith("next.config")), None)
        signals.append(next_config is not None); weights.append(0.9)
        has_pkg = next((f for f in files if f["name"] == "package.json"), None)
        deps = {}
        if has_pkg:
            try:
                with open(has_pkg["path"], "r") as fh:
                    data = json.load(fh)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except Exception:
                pass
        signals.append("next" in deps); weights.append(1.0)
        app_dir = any("app" in f["relative_path"].split(os.sep) for f in files)
        signals.append(app_dir); weights.append(0.6)
        pages_dir = any("pages" in f["relative_path"].split(os.sep) for f in files)
        signals.append(pages_dir); weights.append(0.5)
        if signals[1] or next_config:
            ver = deps.get("next", "")
            return DetectionResult(self.name, self.category, self.confidence(signals, weights),
                                   version=ver.strip("^~"))
        return None


class AstroDetector(BaseDetector):
    name = "astro"
    category = "frontend"

    def detect(self, files):
        signals, weights = [], []
        astro_config = next((f for f in files if f["name"] == "astro.config.mjs" or f["name"] == "astro.config.ts"), None)
        signals.append(astro_config is not None); weights.append(1.0)
        astro_files = [f for f in files if f["extension"] == ".astro"]
        signals.append(len(astro_files) > 0); weights.append(0.8)
        if signals[0] or signals[1]:
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights),
                                   files=[f["relative_path"] for f in astro_files[:20]])
        return None


class TypeScriptDetector(BaseDetector):
    name = "typescript"
    aliases = ["ts"]
    category = "frontend"

    def detect(self, files):
        signals, weights = [], []
        tsconfig = next((f for f in files if f["name"] == "tsconfig.json"), None)
        signals.append(tsconfig is not None); weights.append(1.0)
        ts_files = [f for f in files if f["extension"] in {".ts", ".tsx"}]
        signals.append(len(ts_files) > 5); weights.append(0.8)
        if signals[0] or signals[1]:
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights),
                                   files=[f["relative_path"] for f in ts_files[:20]])
        return None


class ViteDetector(BaseDetector):
    name = "vite"
    category = "frontend"

    def detect(self, files):
        signals, weights = [], []
        vite_config = next((f for f in files if f["name"].startswith("vite.config")), None)
        signals.append(vite_config is not None); weights.append(1.0)
        has_pkg = next((f for f in files if f["name"] == "package.json"), None)
        deps = {}
        if has_pkg:
            try:
                with open(has_pkg["path"], "r") as fh:
                    data = json.load(fh)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except Exception:
                pass
        signals.append("vite" in deps); weights.append(0.9)
        if signals[0] or signals[1]:
            ver = deps.get("vite", "")
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights),
                                   version=ver.strip("^~"))
        return None


class TailwindDetector(BaseDetector):
    name = "tailwind_css"
    aliases = ["tailwind"]
    category = "frontend"

    def detect(self, files):
        signals, weights = [], []
        tail_config = next((f for f in files if f["name"].startswith("tailwind.config")), None)
        signals.append(tail_config is not None); weights.append(1.0)
        has_pkg = next((f for f in files if f["name"] == "package.json"), None)
        deps = {}
        if has_pkg:
            try:
                with open(has_pkg["path"], "r") as fh:
                    data = json.load(fh)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except Exception:
                pass
        signals.append("tailwindcss" in deps); weights.append(0.9)
        at_tailwind = 0
        for f in files:
            if f["extension"] in {".css", ".scss", ".js", ".ts", ".jsx", ".tsx"}:
                try:
                    with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                        content = fh.read(4096)
                        if "@tailwind" in content:
                            at_tailwind += 1
                except Exception:
                    pass
        signals.append(at_tailwind > 0); weights.append(0.7)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class BootstrapDetector(BaseDetector):
    name = "bootstrap"
    category = "frontend"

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
        signals.append("bootstrap" in deps); weights.append(1.0)
        bs_css = next((f for f in files if "bootstrap" in f["name"].lower() and f["extension"] == ".css"), None)
        signals.append(bs_css is not None); weights.append(0.7)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class SassDetector(BaseDetector):
    name = "sass"
    aliases = ["scss"]
    category = "frontend"

    def detect(self, files):
        signals, weights = [], []
        scss_files = [f for f in files if f["extension"] == ".scss"]
        signals.append(len(scss_files) > 0); weights.append(1.0)
        sass_files = [f for f in files if f["extension"] == ".sass"]
        signals.append(len(sass_files) > 0); weights.append(0.8)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights),
                                   files=[f["relative_path"] for f in (scss_files + sass_files)[:20]])
        return None


class HTML5Detector(BaseDetector):
    name = "html5"
    category = "frontend"

    def detect(self, files):
        signals, weights = [], []
        html_files = [f for f in files if f["extension"] == ".html"]
        doc_type_count = 0
        for f in html_files[:50]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(1024)
                    if "<!DOCTYPE html>" in content.upper():
                        doc_type_count += 1
            except Exception:
                pass
        signals.append(doc_type_count > 0); weights.append(1.0)
        signals.append(len(html_files) > 2); weights.append(0.6)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


import os
