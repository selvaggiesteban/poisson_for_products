"""CMS and e-commerce detectors: WordPress, Elementor, WooCommerce, PrestaShop, Tienda Nube, Shopify."""

from .base import BaseDetector, DetectionResult


class WordPressDetector(BaseDetector):
    name = "wordpress"
    aliases = ["wp"]
    category = "cms"

    def detect(self, files):
        signals, weights = [], []
        wp_config = next((f for f in files if f["name"] == "wp-config.php"), None)
        signals.append(wp_config is not None); weights.append(1.0)
        wp_content = any("wp-content" in f["relative_path"].split(os.sep) for f in files)
        signals.append(wp_content); weights.append(0.9)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class ElementorDetector(BaseDetector):
    name = "elementor"
    category = "cms"

    def detect(self, files):
        signals, weights = [], []
        el_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(2048)
                    if "elementor" in content.lower():
                        el_refs += 1
            except Exception:
                pass
        signals.append(el_refs > 2); weights.append(1.0)
        el_dir = any("elementor" in f["relative_path"].lower().split(os.sep) for f in files)
        signals.append(el_dir); weights.append(0.8)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class WooCommerceDetector(BaseDetector):
    name = "woocommerce"
    aliases = ["woo"]
    category = "cms"

    def detect(self, files):
        signals, weights = [], []
        woo_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(2048)
                    if "woocommerce" in content.lower():
                        woo_refs += 1
            except Exception:
                pass
        signals.append(woo_refs > 2); weights.append(1.0)
        woo_dir = any("woocommerce" in f["relative_path"].lower().split(os.sep) for f in files)
        signals.append(woo_dir); weights.append(0.8)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class PrestaShopDetector(BaseDetector):
    name = "prestashop"
    category = "cms"

    def detect(self, files):
        signals, weights = [], []
        ps_config = next((f for f in files if "settings.inc.php" in f["name"]), None)
        signals.append(ps_config is not None); weights.append(1.0)
        ps_dir = any("prestashop" in f["relative_path"].lower().split(os.sep) for f in files)
        signals.append(ps_dir); weights.append(0.8)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class TiendaNubeDetector(BaseDetector):
    name = "tienda_nube"
    aliases = ["nube"]
    category = "cms"

    def detect(self, files):
        signals, weights = [], []
        tn_refs = 0
        for f in files[:200]:
            try:
                with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                    content = fh.read(2048)
                    if "tiendanube" in content.lower() or "tienda_nube" in content.lower():
                        tn_refs += 1
            except Exception:
                pass
        signals.append(tn_refs > 0); weights.append(1.0)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


class ShopifyDetector(BaseDetector):
    name = "shopify"
    category = "cms"

    def detect(self, files):
        signals, weights = [], []
        shopify_files = [f for f in files if "shopify" in f["name"].lower()]
        signals.append(len(shopify_files) > 0); weights.append(1.0)
        has_pkg = next((f for f in files if f["name"] == "package.json"), None)
        deps = {}
        if has_pkg:
            try:
                with open(has_pkg["path"], "r") as fh:
                    data = json.load(fh)
                deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
            except Exception:
                pass
        signals.append("shopify" in str(deps).lower() or "@shopify" in str(deps)); weights.append(0.8)
        if any(signals):
            return DetectionResult(self.name, self.category,
                                   self.confidence(signals, weights))
        return None


import os, json
