"""API and integration detectors: REST, GraphQL, Stripe, Mercado Pago, WhatsApp, Resend."""

import json
from .base import BaseDetector, DetectionResult


class RESTAPIDetector(BaseDetector):
    name = "rest_api"
    aliases = ["rest"]
    category = "api"

    def detect(self, files):
        signals, weights = [], []
        api_routes = [f for f in files if "api" in f["relative_path"].lower()
                      and f["extension"] == ".php"]
        signals.append(len(api_routes) > 0); weights.append(0.8)
        has_pkg = next((f for f in files if f["name"] == "package.json"), None)
        deps = {}
        if has_pkg:
            try:
                with open(has_pkg["path"], "r") as fh:
                    data = json.load(fh)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except Exception:
                pass
        signals.append("axios" in deps or "node-fetch" in deps); weights.append(0.5)
        controller_files = [f for f in files if "controller" in f["name"].lower() and f["extension"] == ".php"]
        signals.append(len(controller_files) > 0); weights.append(0.6)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class GraphQLDetector(BaseDetector):
    name = "graphql"
    category = "api"

    def detect(self, files):
        signals, weights = [], []
        gql_files = [f for f in files if f["extension"] in {".graphql", ".gql"}]
        signals.append(len(gql_files) > 0); weights.append(1.0)
        has_pkg = next((f for f in files if f["name"] == "package.json"), None)
        deps = {}
        if has_pkg:
            try:
                with open(has_pkg["path"], "r") as fh:
                    data = json.load(fh)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except Exception:
                pass
        signals.append("@graphql-tools" in str(deps) or "graphql" in deps); weights.append(0.8)
        gql_dir = any("graphql" in f["relative_path"].lower().split(os.sep) for f in files)
        signals.append(gql_dir); weights.append(0.6)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights),
                                   files=[f["relative_path"] for f in gql_files[:10]])
        return None


class StripeDetector(BaseDetector):
    name = "stripe"
    category = "api"

    def detect(self, files):
        return self._detect_by_package(files, "stripe")


class MercadoPagoDetector(BaseDetector):
    name = "mercado_pago"
    aliases = ["mercadopago"]
    category = "api"

    def detect(self, files):
        return self._detect_by_package(files, "mercadopago")


class WhatsAppDetector(BaseDetector):
    name = "whatsapp_api"
    aliases = ["whatsapp"]
    category = "api"

    def detect(self, files):
        signals, weights = [], []
        wa_files = [f for f in files if "whatsapp" in f["name"].lower()]
        signals.append(len(wa_files) > 0); weights.append(1.0)
        has_pkg = next((f for f in files if f["name"] == "package.json"), None)
        deps = {}
        if has_pkg:
            try:
                with open(has_pkg["path"], "r") as fh:
                    data = json.load(fh)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except Exception:
                pass
        signals.append("whatsapp-web.js" in deps); weights.append(0.9)
        composer = next((f for f in files if f["name"] == "composer.json"), None)
        if composer:
            try:
                with open(composer["path"], "r") as fh:
                    data = json.load(fh)
                req = {**data.get("require", {}), **data.get("require-dev", {})}
                signals.append("whatsapp" in str(req).lower()); weights.append(0.7)
            except Exception:
                pass
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class ResendDetector(BaseDetector):
    name = "resend"
    category = "api"

    def detect(self, files):
        return self._detect_by_package(files, "resend")

    def _detect_by_package(self, files, pkg_name):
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
        signals.append(pkg_name in deps); weights.append(1.0)
        composer = next((f for f in files if f["name"] == "composer.json"), None)
        if composer:
            try:
                with open(composer["path"], "r") as fh:
                    data = json.load(fh)
                req = {**data.get("require", {}), **data.get("require-dev", {})}
                signals.append(pkg_name in str(req).lower()); weights.append(0.8)
            except Exception:
                pass
        ref_files = [f for f in files if pkg_name in f["relative_path"].lower()]
        signals.append(len(ref_files) > 0); weights.append(0.6)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights),
                                   files=[f["relative_path"] for f in ref_files[:10]])
        return None


import os
