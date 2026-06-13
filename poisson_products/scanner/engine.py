"""Scanner engine — orchestrates file crawling and technology detection."""

from typing import Dict, List, Optional
from .crawler import FileCrawler
from .detectors.base import BaseDetector, DetectionResult
from .detectors.frontend import (
    ReactDetector, VueDetector, NextJSDetector, AstroDetector,
    TypeScriptDetector, ViteDetector, TailwindDetector,
    BootstrapDetector, SassDetector, HTML5Detector,
)
from .detectors.backend import (
    PHPDetector, LaravelDetector, CodeIgniterDetector,
    PythonDetector, NodeJSDetector, ComposerDetector, FirebaseDetector,
)
from .detectors.apis import (
    RESTAPIDetector, GraphQLDetector, StripeDetector,
    MercadoPagoDetector, WhatsAppDetector, ResendDetector,
)
from .detectors.databases import MySQLDetector, SQLiteDetector, PostgreSQLDetector, MongoDBDetector
from .detectors.infrastructure import (
    AWSDetector, AzureDetector, GoogleCloudDetector, CloudflareDetector,
    DockerDetector, NginxDetector, GitHubActionsDetector,
    PleskDetector, LinuxDetector,
)
from .detectors.ai import (
    OpenAIDetector, GeminiDetector, ClaudeDetector, OllamaDetector, N8NDetector,
)
from .detectors.cms import (
    WordPressDetector, ElementorDetector, WooCommerceDetector,
    PrestaShopDetector, TiendaNubeDetector, ShopifyDetector,
)
from .detectors.analytics import (
    GoogleAnalyticsDetector, SearchConsoleDetector, TagManagerDetector,
    PageSpeedDetector, LookerStudioDetector,
)
from .detectors.productivity import (
    VSCodeDetector, TrelloDetector, MondayDetector, ClickUpDetector,
)


class ScannerEngine:
    """Runs all detectors against a codebase and returns a unified tech stack."""

    def __init__(self, root_path: str, max_depth: int = 20):
        self.root_path = root_path
        self.crawler = FileCrawler(root_path, max_depth)
        self.detectors: List[BaseDetector] = self._register_detectors()

    def _register_detectors(self) -> List[BaseDetector]:
        return [
            # Frontend
            ReactDetector(), VueDetector(), NextJSDetector(),
            AstroDetector(), TypeScriptDetector(), ViteDetector(),
            TailwindDetector(), BootstrapDetector(), SassDetector(),
            HTML5Detector(),
            # Backend
            PHPDetector(), LaravelDetector(), CodeIgniterDetector(),
            PythonDetector(), NodeJSDetector(), ComposerDetector(),
            FirebaseDetector(),
            # APIs
            RESTAPIDetector(), GraphQLDetector(), StripeDetector(),
            MercadoPagoDetector(), WhatsAppDetector(), ResendDetector(),
            # Databases
            MySQLDetector(), SQLiteDetector(), PostgreSQLDetector(),
            MongoDBDetector(),
            # Infrastructure
            AWSDetector(), AzureDetector(), GoogleCloudDetector(),
            CloudflareDetector(), DockerDetector(), NginxDetector(),
            GitHubActionsDetector(), PleskDetector(), LinuxDetector(),
            # AI
            OpenAIDetector(), GeminiDetector(), ClaudeDetector(),
            OllamaDetector(), N8NDetector(),
            # CMS
            WordPressDetector(), ElementorDetector(), WooCommerceDetector(),
            PrestaShopDetector(), TiendaNubeDetector(), ShopifyDetector(),
            # Analytics
            GoogleAnalyticsDetector(), SearchConsoleDetector(),
            TagManagerDetector(), PageSpeedDetector(), LookerStudioDetector(),
            # Productivity
            VSCodeDetector(), TrelloDetector(), MondayDetector(),
            ClickUpDetector(),
        ]

    def scan(self) -> Dict:
        files = self.crawler.walk()
        results: List[Dict] = []
        for detector in self.detectors:
            try:
                result = detector.detect(files)
                if result is not None and result.confidence >= 0.3:
                    results.append(result.to_dict())
            except Exception:
                pass

        tech_stack = self._organize_by_category(results)
        return {
            "project": self.root_path,
            "total_files": self.crawler.file_count(),
            "total_lines": self.crawler.lines_of_code(),
            "tech_stack": tech_stack,
            "detections": results,
        }

    def _organize_by_category(self, results: List[Dict]) -> Dict:
        categories = {}
        for r in results:
            cat = r["category"]
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(r["name"])
        return categories
