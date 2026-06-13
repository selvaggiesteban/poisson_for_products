"""Playwright controller — runs browser tests against critical paths."""

import subprocess
import json
import os
from typing import Dict, List, Optional
from pathlib import Path


class PlaywrightController:
    """Controls Playwright to execute runtime tests on the target project."""

    def __init__(self, project_url: str = "http://localhost:3000",
                 timeout: int = 30_000, headless: bool = True):
        self.project_url = project_url.rstrip("/")
        self.timeout = timeout
        self.headless = headless
        self.results: List[Dict] = []

    def run_test_script(self, script_path: str) -> Dict:
        """Execute a Playwright test script and capture results."""
        if not os.path.isfile(script_path):
            return {"error": f"Script not found: {script_path}"}
        try:
            result = subprocess.run(
                ["npx", "playwright", "test", script_path, "--reporter=json"],
                capture_output=True, text=True, timeout=self.timeout
            )
            output = json.loads(result.stdout) if result.stdout else {}
            self.results.append({
                "script": script_path,
                "exit_code": result.returncode,
                "output": output,
                "stderr": result.stderr[:500] if result.stderr else "",
            })
            return self.results[-1]
        except subprocess.TimeoutExpired:
            return {"error": "Playwright test timed out"}
        except json.JSONDecodeError:
            return {"error": "Could not parse Playwright output"}
        except FileNotFoundError:
            return {"error": "Playwright not found. Install with: npx playwright install"}

    def check_url(self, path: str = "/") -> Dict:
        """Check if a URL is reachable by running a quick Playwright script."""
        test_code = f"""
const {{ chromium }} = require('playwright');
(async () => {{
    const browser = await chromium.launch({{ headless: {"true" if self.headless else "false"} }});
    const page = await browser.newPage();
    const start = Date.now();
    try {{
        await page.goto('{self.project_url}{path}', {{ timeout: {self.timeout} }});
        const consoleLogs = [];
        page.on('console', msg => consoleLogs.push(msg.text()));
        const metrics = await page.evaluate(() => ({{
            title: document.title,
            jsErrors: window.performance.getEntriesByType('resource').filter(e => e.name.includes('.js')).length,
        }}));
        console.log(JSON.stringify({{ success: true, time: Date.now() - start, consoleLogs, metrics }}));
    }} catch (e) {{
        console.log(JSON.stringify({{ success: false, error: e.message }}));
    }}
    await browser.close();
}})();
"""
        script_path = Path("_playwright_check.js").resolve()
        script_path.write_text(test_code)
        result = subprocess.run(
            ["node", str(script_path)],
            capture_output=True, text=True, timeout=30
        )
        script_path.unlink(missing_ok=True)
        try:
            return json.loads(result.stdout.strip().split("\n")[-1])
        except (json.JSONDecodeError, IndexError):
            return {"success": False, "error": result.stderr[:500]}
