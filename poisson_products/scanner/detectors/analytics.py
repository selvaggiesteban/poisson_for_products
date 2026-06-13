"""SEO and analytics detectors: Google Analytics, Search Console, Tag Manager, PageSpeed, Looker Studio."""

from .base import BaseDetector, DetectionResult


class GoogleAnalyticsDetector(BaseDetector):
    name = "google_analytics"
    aliases = ["ga", "analytics"]
    category = "analytics"

    def detect(self, files):
        signals, weights = [], []
        gtag_refs = 0
        ga_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(4096)
                    if "gtag" in content:
                        gtag_refs += 1
                    if "GA_MEASUREMENT_ID" in content or "G-" in content:
                        ga_refs += 1
                    if "analytics.js" in content or "ga(" in content:
                        ga_refs += 1
            except Exception:
                pass
        signals.append(gtag_refs > 0); weights.append(1.0)
        signals.append(ga_refs > 0); weights.append(0.8)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class SearchConsoleDetector(BaseDetector):
    name = "search_console"
    aliases = ["google_search_console"]
    category = "analytics"

    def detect(self, files):
        signals, weights = [], []
        sv_refs = 0
        sc_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(4096)
                    if "google-site-verification" in content:
                        sv_refs += 1
                    if "search-console" in content.lower() or "search_console" in content.lower():
                        sc_refs += 1
            except Exception:
                pass
        signals.append(sv_refs > 0 or sc_refs > 0); weights.append(1.0)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class TagManagerDetector(BaseDetector):
    name = "tag_manager"
    aliases = ["gtm"]
    category = "analytics"

    def detect(self, files):
        signals, weights = [], []
        gtm_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(4096)
                    if "GTM-" in content or "googletagmanager" in content:
                        gtm_refs += 1
            except Exception:
                pass
        signals.append(gtm_refs > 0); weights.append(1.0)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class PageSpeedDetector(BaseDetector):
    name = "pagespeed"
    aliases = ["lighthouse"]
    category = "analytics"

    def detect(self, files):
        signals, weights = [], []
        ps_refs = 0
        lh_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(4096)
                    if "pagespeed" in content.lower():
                        ps_refs += 1
                    if "lighthouse" in content.lower():
                        lh_refs += 1
            except Exception:
                pass
        signals.append(ps_refs > 0 or lh_refs > 0); weights.append(1.0)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class LookerStudioDetector(BaseDetector):
    name = "looker_studio"
    aliases = ["datastudio", "looker"]
    category = "analytics"

    def detect(self, files):
        signals, weights = [], []
        ls_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(4096)
                    if "looker" in content.lower() or "datastudio" in content.lower():
                        ls_refs += 1
            except Exception:
                pass
        signals.append(ls_refs > 0); weights.append(1.0)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None
