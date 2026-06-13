"""Poisson simulation default parameters and configuration.

All values are overridable via CLI flags at runtime.
"""

# ─── Poisson Engine ───────────────────────────────────────────────
LAMBDA_BASE = 5.0
ALPHA = 0.02
BETA = 0.3
GAMMA = 0.001
DAYS = 90
SEED = None  # None → Unix timestamp at runtime

# ─── User simulation ──────────────────────────────────────────────
INITIAL_USERS = None  # None → auto-detect from codebase
LAMBDA_MULTIPLIER = 1.0

# ─── Event taxonomy ───────────────────────────────────────────────
EVENT_CATEGORIES = [
    "bug", "feature_request", "deployment", "user_action",
    "api_call", "auth_event", "database_query", "cache_miss",
    "error", "warning", "performance_drop", "traffic_spike",
    "form_submit", "payment_intent", "email_send", "cron_job",
    "test_failure", "build_failure", "rollback", "scale_event",
]

# ─── Reporting ────────────────────────────────────────────────────
OUTPUT_DIR = "./poisson-output"
REPORT_FORMATS = ["json", "pdf", "docx", "xlsx", "pptx", "html", "png", "gif"]
DASHBOARD_TITLE = "Poisson Products — Simulation Dashboard"

# ─── Runtime (Phase 4) ────────────────────────────────────────────
PLAYWRIGHT_TIMEOUT = 30_000
CHROME_DEVTOOLS_PORT = 9222
LIGHTHOUSE_THROTTLING = False

# ─── AI Enhancement (Phase 5) ─────────────────────────────────────
AI_PROVIDER = "claude"  # claude | openai | gemini | ollama
AI_MODEL = "claude-sonnet-4-20250514"
AI_TEMPERATURE = 0.3
AI_MAX_TOKENS = 4096

# ─── Feature levels per technology ────────────────────────────────
QA_THRESHOLD = 0.7
UX_THRESHOLD = 0.65
SEO_THRESHOLD = 0.8
SECURITY_THRESHOLD = 0.85
PERFORMANCE_THRESHOLD = 0.75
