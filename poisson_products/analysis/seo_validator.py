"""SEO validator — checks for structured data, meta tags, and Core Web Vitals signals."""

from typing import Dict, List


SEO_CHECKS = {
    "meta_description": {"tag": "meta name=\"description\"", "importance": 0.9},
    "viewport": {"tag": "meta name=\"viewport\"", "importance": 0.7},
    "og_tags": {"tag": "meta property=\"og:", "importance": 0.8},
    "canonical": {"tag": "rel=\"canonical\"", "importance": 0.7},
    "json_ld": {"tag": "application/ld+json", "importance": 0.9},
    "hreflang": {"tag": "rel=\"alternate\" hreflang", "importance": 0.5},
    "robots": {"tag": "meta name=\"robots\"", "importance": 0.6},
    "sitemap": {"tag": "sitemap", "importance": 0.8},
}


class SEOValidator:
    """Scans HTML files for SEO best practices."""

    def __init__(self, files: List[Dict]):
        self.files = [f for f in files if f.get("extension") == ".html"]
        self.results: Dict[str, Dict] = {}

    def run(self) -> Dict:
        self.results = {}
        if not self.files:
            return {"error": "No HTML files found"}

        for check, config in SEO_CHECKS.items():
            found_count = 0
            for f in self.files[:100]:
                try:
                    with open(f["path"], "r", encoding="utf-8", errors="ignore") as fh:
                        content = fh.read(8192)
                        if config["tag"] in content:
                            found_count += 1
                except Exception:
                    pass
            coverage = round(found_count / max(len(self.files), 1), 3)
            self.results[check] = {
                "present_in": found_count,
                "total_pages": len(self.files),
                "coverage": coverage,
                "importance": config["importance"],
            }

        return self.results

    def summary(self) -> Dict:
        avg_coverage = sum(r["coverage"] for r in self.results.values()) / max(len(self.results), 1)
        missing = [k for k, v in self.results.items() if v["coverage"] < 0.5]
        return {
            "average_coverage": round(avg_coverage, 3),
            "missing_elements": missing,
            "seo_score": round(avg_coverage * 100, 1),
        }
