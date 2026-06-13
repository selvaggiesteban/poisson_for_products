"""Chart generator — produces PNG visualizations of simulation data."""

from typing import Dict, List, Optional
from pathlib import Path


def generate_growth_chart(metrics: Dict, output_path: str) -> str:
    """Generate a PNG chart of the Poisson λ(t) curve.

    Requires matplotlib. Falls back to a text-based description.
    """
    path = Path(output_path) / "growth_chart.png"
    path.parent.mkdir(parents=True, exist_ok=True)

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import math

        days = metrics.get("days_simulated", 90)
        alpha = metrics.get("alpha", 0.02)
        beta = metrics.get("beta", 0.3)
        gamma = metrics.get("gamma", 0.001)

        x = list(range(days))
        y = [math.exp(alpha * t) * (1 + beta * math.sin(2 * math.pi * t / 7)) * math.exp(-gamma * t) for t in x]

        plt.figure(figsize=(12, 6))
        plt.plot(x, y, linewidth=2, color="#2563eb")
        plt.title("Poisson λ(t) — Event Rate Over Time")
        plt.xlabel("Day")
        plt.ylabel("λ(t)")
        plt.grid(True, alpha=0.3)
        plt.savefig(str(path), dpi=150, bbox_inches="tight")
        plt.close()
        return str(path)
    except ImportError:
        text_path = Path(output_path) / "growth_chart.txt"
        text_path.write_text(
            "Chart requires matplotlib. Install with: pip install matplotlib\n"
            f"Simulation ran {metrics.get('total_events', 0)} events over {days} days.\n"
        )
        return str(text_path)
