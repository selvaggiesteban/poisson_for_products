#!/usr/bin/env python3
"""Poisson Products — CLI entry point.

Poisson Distribution for Data-Driven Product Optimization.

Usage:
    poisson-products /path/to/project
    poisson-products /path/to/project --days 90 --alpha 0.02 --beta 0.3 --seed 42
"""

import argparse
import sys
import os
from pathlib import Path
from datetime import datetime

from poisson_products.config.settings import (
    LAMBDA_BASE, ALPHA, BETA, GAMMA, DAYS, SEED,
    LAMBDA_MULTIPLIER, OUTPUT_DIR,
)
from poisson_products.scanner.engine import ScannerEngine
from poisson_products.scanner.parsers.laravel_parser import parse_laravel
from poisson_products.scanner.parsers.nextjs_parser import parse_nextjs
from poisson_products.scanner.parsers.generic_parser import parse_file_structure
from poisson_products.indexer.role_mapper import map_roles
from poisson_products.indexer.project_index import ProjectIndex
from poisson_products.simulator.poisson_engine import PoissonEngine
from poisson_products.analysis.bug_detector import BugDetector
from poisson_products.analysis.feature_gap_analyzer import FeatureGapAnalyzer
from poisson_products.analysis.ux_analyzer import UXAnalyzer
from poisson_products.analysis.seo_validator import SEOValidator
from poisson_products.output.reporters.json_reporter import generate_json_report, generate_html_dashboard
from poisson_products.output.visualizers.chart_generator import generate_growth_chart
from poisson_products.notifications.internal_comms import save_notification


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="poisson-products",
        description="Poisson Distribution for Data-Driven Product Optimization",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  poisson-products /path/to/project
  poisson-products ./my-app --days 90 --alpha 0.02 --beta 0.3
  poisson-products /var/www/app --days 180 --seed 42 --output ./reports
        """,
    )
    parser.add_argument("path", type=str, help="Project path to analyze")
    parser.add_argument("--days", type=int, default=DAYS, help=f"Simulation days (default: {DAYS})")
    parser.add_argument("--alpha", type=float, default=ALPHA, help=f"Daily growth rate (default: {ALPHA})")
    parser.add_argument("--beta", type=float, default=BETA, help=f"Weekly cycle amplitude (default: {BETA})")
    parser.add_argument("--gamma", type=float, default=GAMMA, help=f"Burnout decay (default: {GAMMA})")
    parser.add_argument("--seed", type=int, default=SEED, help="Random seed (default: timestamp)")
    parser.add_argument("--lambda-mult", type=float, default=LAMBDA_MULTIPLIER,
                        help=f"Lambda multiplier (default: {LAMBDA_MULTIPLIER})")
    parser.add_argument("--output", type=str, default=OUTPUT_DIR, help="Output directory")
    parser.add_argument("--verbose", "-v", action="store_true", help="Print detailed output")
    parser.add_argument("--version", action="version", version="poisson-products 0.1.0")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    project_path = os.path.abspath(args.path)
    if not os.path.isdir(project_path):
        print(f"Error: '{args.path}' is not a valid directory.")
        sys.exit(1)

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    seed = args.seed or int(datetime.now().timestamp())
    start_time = datetime.now()

    print(f"╔══════════════════════════════════════════════╗")
    print(f"║      Poisson Products — Data-Driven          ║")
    print(f"║      Product Optimization                    ║")
    print(f"╚══════════════════════════════════════════════╝")
    print(f"\nProject: {project_path}")
    print(f"Seed:    {seed}")
    print(f"Output:  {output_dir}\n")

    # ── Phase 0-1: Detect & Scan ─────────────────────────
    print("► Phase 0-1: Detecting and scanning codebase...")
    engine = ScannerEngine(project_path)
    scan_result = engine.scan()
    techs = [item for sublist in scan_result.get("tech_stack", {}).values() for item in sublist]
    print(f"  Technologies detected: {len(techs)}")
    for cat, items in scan_result.get("tech_stack", {}).items():
        print(f"    {cat}: {', '.join(items)}")
    print(f"  Files: {scan_result.get('total_files', 0)}")
    print(f"  Lines: {scan_result.get('total_lines', 0)}")

    # ── Parse components ─────────────────────────────────
    parsed = {}
    if "laravel" in [t.lower() for t in techs]:
        parsed["laravel"] = parse_laravel(project_path)
        print(f"  Laravel routes: {len(parsed['laravel'].get('routes', []))}")
    if "next.js" in [t.lower() for t in techs]:
        parsed["nextjs"] = parse_nextjs(project_path)
        print(f"  Next.js pages: {len(parsed['nextjs'].get('pages', []))}")

    # ── Role mapping ─────────────────────────────────────
    role_scores = map_roles(techs, parsed)

    # ── Phase 2: Index ───────────────────────────────────
    print("\n► Phase 2: Building project index...")
    index = ProjectIndex(scan_result, parsed, role_scores)
    print(f"  Roles mapped: {len(role_scores)}")

    # ── Phase 3: Simulate ────────────────────────────────
    print("\n► Phase 3: Running Poisson simulation...")
    sim = PoissonEngine(
        tech_stack=techs if techs else None,
        days=args.days,
        alpha=args.alpha,
        beta=args.beta,
        gamma=args.gamma,
        seed=seed,
        lambda_mult=args.lambda_mult,
    )
    events = sim.run()
    metrics = sim.get_metrics()
    print(f"  Events generated: {metrics['total_events']}")
    print(f"  Events/day: {metrics['events_per_day']}")
    print(f"  By severity: {metrics['by_severity']}")
    sim.export_json(str(output_dir / "simulation_data.json"))

    # ── Phase 4: Runtime (placeholder) ───────────────────
    print("\n► Phase 4: Runtime analysis (Playwright)...")
    runtime_bugs = []
    if techs:
        print(f"  Skipping browser runtime (use --browser to enable)")
    else:
        print("  No frontend detected for browser testing")

    # ── Phase 5: Analyze ─────────────────────────────────
    print("\n► Phase 5: Running analysis...")

    # 5a. Bug detection
    bug_detector = BugDetector(index)
    bugs = bug_detector.run(events)
    bug_summary = bug_detector.summary()
    print(f"  Bugs detected: {bug_summary['total_bugs']}")

    # 5b. Feature gap analysis
    gap_analyzer = FeatureGapAnalyzer(index)
    gaps = gap_analyzer.run()
    gap_summary = gap_analyzer.summary()
    print(f"  Feature gaps: {gap_summary['total_gaps']}")

    # 5c. UX analysis
    ux = UXAnalyzer(engine.crawler.files)
    ux_scores = ux.run()
    ux_summary = ux.summary()
    print(f"  UX score: {ux_summary['average_score']}")
    for principle, score in sorted(ux_scores.items(), key=lambda x: x[1]):
        bar = "█" * int(score * 20) + "░" * (20 - int(score * 20))
        print(f"    {principle:25s} {bar} {score:.2f}")

    # 5d. SEO validation
    seo = SEOValidator(engine.crawler.files)
    seo_results = seo.run()
    seo_summary = seo.summary() if "error" not in seo_results else {"seo_score": 0, "error": seo_results.get("error")}
    print(f"  SEO score: {seo_summary.get('seo_score', 'N/A')}")

    # ── AI Enhancement ───────────────────────────────────
    ai_analysis = ""
    anthropic_key = os.environ.get("ANTHROPIC_API_KEY")
    if anthropic_key:
        from poisson_products.llm.claude_api import ClaudeAPI
        claude = ClaudeAPI(api_key=anthropic_key)
        ai_analysis = claude.analyze_bugs(bugs)
        print(f"  AI analysis: {len(ai_analysis)} chars")

    # ── Output / Phase 6 ─────────────────────────────────
    print("\n► Phase 6: Generating reports...")
    report_data = {
        "scan_result": scan_result,
        "parsed_components": {k: {kk: len(vv) if isinstance(vv, list) else vv for kk, vv in v.items()} for k, v in parsed.items()},
        "roles": role_scores,
        "simulation_metrics": metrics,
        "simulation_events": events[:100],
        "bugs": bugs,
        "bug_summary": bug_summary,
        "feature_gaps": gaps,
        "gap_summary": gap_summary,
        "ux_scores": ux_scores,
        "seo_results": seo_results,
        "ai_analysis": ai_analysis,
        "summary": index.summary(),
    }

    json_path = generate_json_report(report_data, str(output_dir))
    print(f"  JSON: {json_path}")

    html_path = generate_html_dashboard(report_data, str(output_dir))
    print(f"  Dashboard: {html_path}")

    chart_path = generate_growth_chart(metrics, str(output_dir))
    print(f"  Chart: {chart_path}")

    note_path = save_notification(report_data, str(output_dir))
    print(f"  Notification: {note_path}")

    # ── Summary ──────────────────────────────────────────
    elapsed = (datetime.now() - start_time).total_seconds()
    print(f"\n{'═' * 50}")
    print(f"  Analysis complete in {elapsed:.1f}s")
    print(f"  Output directory: {output_dir.resolve()}")
    print(f"{'═' * 50}")
    print(f"\n  Techs: {len(techs)} | Events: {metrics['total_events']} | "
          f"Bugs: {bug_summary['total_bugs']} | Gaps: {gap_summary['total_gaps']}")
    print()


if __name__ == "__main__":
    main()
