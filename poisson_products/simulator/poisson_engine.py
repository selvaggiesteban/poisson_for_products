"""Poisson simulation engine — generates events using a time-dependent λ(t).

λ(t) = λ₀ · e^(αt) · (1 + β · sin(2πt/7)) · e^(-γ·t)

Where:
  λ₀  = base rate (events/day at t=0)
  α   = daily growth factor
  β   = weekly cycle amplitude
  γ   = burnout decay factor
  t   = day number (0..DAYS-1)
"""

import math
import random
import json
from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
from pathlib import Path

from ..config.settings import (
    LAMBDA_BASE, ALPHA, BETA, GAMMA, DAYS, SEED,
    INITIAL_USERS, LAMBDA_MULTIPLIER, EVENT_CATEGORIES,
)


class PoissonEvent:
    """A single simulated event with metadata."""

    def __init__(self, day: int, timestamp: str, category: str,
                 event_type: str, user_id: int, severity: str,
                 description: str, component: str, probability: float):
        self.day = day
        self.timestamp = timestamp
        self.category = category
        self.event_type = event_type
        self.user_id = user_id
        self.severity = severity
        self.description = description
        self.component = component
        self.probability = probability

    def to_dict(self) -> Dict:
        return {
            "day": self.day,
            "timestamp": self.timestamp,
            "category": self.category,
            "event_type": self.event_type,
            "user_id": self.user_id,
            "severity": self.severity,
            "description": self.description,
            "component": self.component,
            "probability": round(self.probability, 6),
        }


class PoissonEngine:
    """Configurable Poisson simulation engine."""

    EVENT_TYPES = {
        "bug": [
            "500_error", "404_error", "validation_error", "auth_error",
            "database_error", "api_error", "payment_error", "email_failure",
        ],
        "feature_request": [
            "new_endpoint", "ui_component", "report", "integration",
        ],
        "user_action": [
            "page_visit", "form_submit", "login", "logout", "search",
            "purchase", "upload", "download", "comment", "rate",
        ],
        "deployment": [
            "frontend_deploy", "backend_deploy", "hotfix", "rollback",
        ],
        "performance_drop": [
            "lcp_degradation", "cls_increase", "api_slowdown",
            "db_query_slow", "memory_leak",
        ],
        "traffic_spike": [
            "load_surge", "ddos_attempt", "promotion_traffic",
        ],
    }

    def __init__(self, tech_stack: Optional[List[str]] = None,
                 days: int = DAYS, alpha: float = ALPHA,
                 beta: float = BETA, gamma: float = GAMMA,
                 seed: Optional[int] = SEED,
                 lambda_mult: float = LAMBDA_MULTIPLIER,
                 initial_users: int = INITIAL_USERS):
        self.tech_stack = tech_stack or []
        self.days = days
        self.alpha = alpha
        self.beta = beta
        self.gamma = gamma
        self.seed = seed or int(datetime.now().timestamp())
        self.lambda_mult = lambda_mult
        self.initial_users = initial_users or max(50, len(self.tech_stack) * 10)
        self.random = random.Random(self.seed)
        self.events: List[PoissonEvent] = []
        self.metrics: Dict[str, Any] = {}

    def lambda_t(self, t: float) -> float:
        return (LAMBDA_BASE * math.exp(self.alpha * t)
                * (1 + self.beta * math.sin(2 * math.pi * t / 7))
                * math.exp(-self.gamma * t)
                * self.lambda_mult)

    def run(self) -> List[Dict]:
        self.events = []
        base_time = datetime.now().replace(hour=8, minute=0, second=0, microsecond=0)

        for day in range(self.days):
            lam = self.lambda_t(day)
            num_events = self.random.poisson(lam)
            active_users = int(self.initial_users * (1 + self.alpha * day))

            for _ in range(num_events):
                hour = self.random.gauss(14, 4)
                hour = max(0, min(23, hour))
                minute = self.random.randint(0, 59)
                ts = (base_time + timedelta(days=day, hours=hour, minutes=minute)).isoformat()

                category = self.random.choice(EVENT_CATEGORIES)
                event_type = self.random.choice(self.EVENT_TYPES.get(category, ["generic"]))
                severity = self.random.choices(
                    ["critical", "high", "medium", "low"],
                    weights=[0.05, 0.15, 0.35, 0.45],
                )[0]
                user_id = self.random.randint(1, active_users)

                event = PoissonEvent(
                    day=day,
                    timestamp=ts,
                    category=category,
                    event_type=event_type,
                    user_id=user_id,
                    severity=severity,
                    description=f"{category}:{event_type}",
                    component=self.random.choice(self.tech_stack) if self.tech_stack else "unknown",
                    probability=lam / max(lam, 1),
                )
                self.events.append(event)

        self._compute_metrics()
        return [e.to_dict() for e in self.events]

    def _compute_metrics(self):
        total = len(self.events)
        by_category = {}
        by_severity = {}
        for e in self.events:
            by_category[e.category] = by_category.get(e.category, 0) + 1
            by_severity[e.severity] = by_severity[e.severity] + 1

        self.metrics = {
            "total_events": total,
            "days_simulated": self.days,
            "events_per_day": round(total / max(self.days, 1), 1),
            "by_category": by_category,
            "by_severity": by_severity,
            "lambda_base": LAMBDA_BASE,
            "alpha": self.alpha,
            "beta": self.beta,
            "gamma": self.gamma,
            "seed": self.seed,
        }

    def get_metrics(self) -> Dict:
        return self.metrics

    def export_json(self, filepath: str):
        data = {
            "metrics": self.metrics,
            "events": [e.to_dict() for e in self.events],
        }
        Path(filepath).write_text(json.dumps(data, indent=2), encoding="utf-8")
