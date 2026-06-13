"""Infrastructure and DevOps detectors: AWS, Azure, GCP, Docker, Nginx, etc."""

import json
from .base import BaseDetector, DetectionResult


class AWSDetector(BaseDetector):
    name = "aws"
    category = "infrastructure"

    def detect(self, files):
        signals, weights = [], []
        aws_dir = next((f for f in files if ".aws" in f["relative_path"].split(os.sep)), None)
        signals.append(aws_dir is not None); weights.append(0.9)
        has_pkg = next((f for f in files if f["name"] == "package.json"), None)
        deps = {}
        if has_pkg:
            try:
                with open(has_pkg["path"], "r") as fh:
                    data = json.load(fh)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except Exception:
                pass
        signals.append("aws-sdk" in str(deps) or "@aws-sdk" in str(deps)); weights.append(0.8)
        s3_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(2048)
                    if "s3://" in content:
                        s3_refs += 1
            except Exception:
                pass
        signals.append(s3_refs > 0); weights.append(0.6)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class AzureDetector(BaseDetector):
    name = "azure"
    category = "infrastructure"

    def detect(self, files):
        signals, weights = [], []
        azure_pipe = next((f for f in files if f["name"] == "azure-pipelines.yml"), None)
        signals.append(azure_pipe is not None); weights.append(1.0)
        has_pkg = next((f for f in files if f["name"] == "package.json"), None)
        deps = {}
        if has_pkg:
            try:
                with open(has_pkg["path"], "r") as fh:
                    data = json.load(fh)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except Exception:
                pass
        signals.append("@azure" in str(deps)); weights.append(0.7)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class GoogleCloudDetector(BaseDetector):
    name = "google_cloud"
    aliases = ["gcp"]
    category = "infrastructure"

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
        signals.append("google-cloud" in str(deps)); weights.append(0.8)
        firebase = next((f for f in files if f["name"] in {"firebase.json", ".firebaserc"}), None)
        signals.append(firebase is not None); weights.append(0.5)
        gcloud_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(2048)
                    if "gcloud" in content or "googleapis.com" in content:
                        gcloud_refs += 1
            except Exception:
                pass
        signals.append(gcloud_refs > 0); weights.append(0.4)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class CloudflareDetector(BaseDetector):
    name = "cloudflare"
    category = "infrastructure"

    def detect(self, files):
        signals, weights = [], []
        cf_files = [f for f in files if "cloudflare" in f["name"].lower()]
        signals.append(len(cf_files) > 0); weights.append(1.0)
        wrangler = next((f for f in files if f["name"] == "wrangler.toml"), None)
        signals.append(wrangler is not None); weights.append(0.9)
        workers_dir = any("workers" in f["relative_path"].split(os.sep) for f in files)
        signals.append(workers_dir); weights.append(0.6)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class DockerDetector(BaseDetector):
    name = "docker"
    category = "infrastructure"

    def detect(self, files):
        signals, weights = [], []
        dockerfile = next((f for f in files if f["name"].upper() == "DOCKERFILE" or f["name"] == "Dockerfile"), None)
        signals.append(dockerfile is not None); weights.append(1.0)
        compose = next((f for f in files if f["name"] == "docker-compose.yml" or f["name"] == "docker-compose.yaml"), None)
        signals.append(compose is not None); weights.append(0.8)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class NginxDetector(BaseDetector):
    name = "nginx"
    category = "infrastructure"

    def detect(self, files):
        signals, weights = [], []
        nginx_conf = next((f for f in files if f["name"] == "nginx.conf"), None)
        signals.append(nginx_conf is not None); weights.append(1.0)
        sites_avail = any("sites-available" in f["relative_path"] for f in files)
        signals.append(sites_avail); weights.append(0.7)
        nginx_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(2048)
                    if "nginx" in content.lower():
                        nginx_refs += 1
            except Exception:
                pass
        signals.append(nginx_refs > 2); weights.append(0.4)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class GitHubActionsDetector(BaseDetector):
    name = "github_actions"
    aliases = ["gha", "ci/cd"]
    category = "infrastructure"

    def detect(self, files):
        signals, weights = [], []
        workflow_files = [f for f in files if ".github" in f["relative_path"].split(os.sep)
                          and "workflows" in f["relative_path"].split(os.sep)
                          and f["extension"] in {".yml", ".yaml"}]
        signals.append(len(workflow_files) > 0); weights.append(1.0)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights),
                                   files=[f["relative_path"] for f in workflow_files])
        return None


class PleskDetector(BaseDetector):
    name = "plesk"
    category = "infrastructure"

    def detect(self, files):
        signals, weights = [], []
        plesk_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(2048)
                    if "plesk" in content.lower():
                        plesk_refs += 1
            except Exception:
                pass
        signals.append(plesk_refs > 0); weights.append(1.0)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class LinuxDetector(BaseDetector):
    name = "linux"
    category = "infrastructure"

    def detect(self, files):
        signals, weights = [], []
        bash_files = [f for f in files if f["extension"] in {".sh", ".bash"}]
        signals.append(len(bash_files) > 0); weights.append(0.6)
        etc_refs = sum(1 for f in files if "etc" in f["relative_path"].split(os.sep))
        signals.append(etc_refs > 0); weights.append(0.4)
        deploy_files = [f for f in files if "deploy" in f["name"].lower()]
        signals.append(len(deploy_files) > 0); weights.append(0.5)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


import os
