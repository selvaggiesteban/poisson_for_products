# Poisson Products

**Poisson Distribution for Data-Driven Product Optimization**

[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://python.org)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![GitHub](https://img.shields.io/badge/github-selvaggiesteban%2Fpoisson__for__products-181717?logo=github)](https://github.com/selvaggiesteban/poisson_for_products)

`poisson-products` is a CLI tool that analyzes any codebase across **45+ technologies**, runs a configurable Poisson simulation to predict bugs, user behavior, and feature gaps over 90 days, executes real browser tests via Playwright + Chrome DevTools, and generates professional bug-fix plans and product improvement reports.

---

## Quick Start

```bash
pip install poisson-products

poisson-products /path/to/your/project

# Configure simulation parameters
poisson-products /path/to/project \
  --days 90 \
  --alpha 0.02 \
  --beta 0.3 \
  --seed 42
```

---

## Supported Technologies (45+)

### Frontend
React, Vue.js, Next.js, Astro, TypeScript, JavaScript, HTML5, CSS3, Sass/SCSS, Vite, Bootstrap, Tailwind CSS

### Backend
PHP, Laravel, CodeIgniter, Composer, Python, Node.js, Firebase

### APIs & Payments
REST API, GraphQL, Stripe, Mercado Pago, WhatsApp API, Resend

### Databases
MySQL, SQLite, PostgreSQL, MongoDB

### Infrastructure
AWS, Azure, Google Cloud, Cloudflare, Docker, Nginx, GitHub Actions, Plesk, VPS, Linux

### AI & Automation
OpenAI, Gemini, Claude, Ollama, n8n

### CMS & E-Commerce
WordPress, Elementor, WooCommerce, PrestaShop, Tienda Nube, Shopify

### Analytics & SEO
Google Analytics, Search Console, Tag Manager, PageSpeed Insights, Looker Studio

### Productivity
VS Code, Trello, Monday.com, ClickUp

---

## How It Works — 6 Phase Pipeline

```
┌─────────┐   ┌─────────┐   ┌─────────┐   ┌──────────┐   ┌─────────┐   ┌──────────┐
│ DETECT  │ → │  SCAN   │ → │  INDEX  │ → │ SIMULATE │ → │ EXECUTE │ → │  REPORT  │
│ Phase 0 │   │ Phase 1 │   │ Phase 2 │   │ Phase 3  │   │ Phase 4 │   │ Phase 5  │
└─────────┘   └─────────┘   └─────────┘   └──────────┘   └─────────┘   └──────────┘
```

### Phase 0 — Detect
Scans the codebase and auto-detects every technology present using file signatures, config files, and dependency analysis.

### Phase 1 — Scan
For each detected technology, extracts routes, controllers, models, views, components, middleware, and validation.

### Phase 2 — Index
Merges codebase structure with best-practice knowledge from the `30_days_coding` library (11-section SKILL.md per technology).

### Phase 3 — Simulate
Runs a Poisson-distributed event simulation:

```
λ(t) = λ₀ · e^(αt) · (1 + β · sin(2πt/7)) · e^(-γt)
```

Each event (user action, bug, deployment) is traced against the indexed codebase.

### Phase 4 — Execute (Runtime)
Launches Playwright + Chrome DevTools, navigates critical paths from the simulation, and captures real bugs.

### Phase 5 — Analyze & Report
Generates deliverables:
- **Bug Fix Plan** — prioritized by severity and Poisson probability
- **Feature Gap Report** — what the codebase is missing vs. best practices
- **UX Analysis** — from frontend design and usability rules
- **SEO Validation** — structured data, meta tags, Core Web Vitals
- **AI-Enhanced Reports** — when `ANTHROPIC_API_KEY` is configured

---

## Parameters

| Param | Default | Description |
|---|---|---|
| `path` | (required) | Project path to analyze |
| `--days` | `90` | Simulation duration (30–365) |
| `--alpha` | `0.02` | Daily growth rate |
| `--beta` | `0.3` | Weekly cycle amplitude |
| `--gamma` | `0.001` | Burnout decay factor |
| `--seed` | (timestamp) | RNG seed for reproducibility |
| `--lambda-mult` | `1.0` | Global λ multiplier |
| `--output` | `./poisson-output` | Output directory |
| `--verbose` | `false` | Show detailed scan output |

---

## Output

| Format | Description |
|---|---|
| `report.json` | Complete structured data |
| `dashboard.html` | Interactive web artifact |
| `growth_chart.png` | λ(t) Poisson curve |
| `simulation_data.json` | All simulated events |
| `team_notification.md` | Slack/email-ready summary |

---

## Architecture

```
poisson-products/
├── main.py                        CLI entry point
├── poisson_products/
│   ├── config/settings.py         Poisson parameters
│   ├── scanner/
│   │   ├── engine.py              Orchestrator
│   │   ├── crawler.py             File tree walker
│   │   ├── detectors/             45+ tech detectors
│   │   └── parsers/               Route/controller/model parsers
│   ├── indexer/
│   │   ├── role_mapper.py
│   │   ├── event_mapper.py
│   │   └── project_index.py
│   ├── simulator/
│   │   └── poisson_engine.py      λ(t) simulation engine
│   ├── runtime/
│   │   ├── playwright_controller.py
│   │   └── browser_agent.py
│   ├── analysis/
│   │   ├── bug_detector.py
│   │   ├── feature_gap_analyzer.py
│   │   ├── ux_analyzer.py
│   │   └── seo_validator.py
│   ├── output/
│   │   ├── reporters/             JSON, PDF, HTML dashboard
│   │   └── visualizers/           Charts and artifacts
│   ├── llm/
│   │   └── claude_api.py          AI enhancement
│   └── notifications/
│       └── internal_comms.py      Slack / email
```

---

## Configuration

Set environment variables for AI enhancement:

```bash
export ANTHROPIC_API_KEY=sk-ant-...
```

---

## License

MIT © Esteban Selvaggi
