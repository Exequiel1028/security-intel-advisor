"""Evidence scoring and defensive control selection."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


ALLOWED_CATEGORIES = {"digital", "physical", "legal", "reputational", "operational"}

CONTROLS = {
    "digital": [
        "Review authentication logs using an authorized administrator account.",
        "Reset affected credentials and require phishing-resistant MFA.",
        "Preserve alert timestamps and session details in an incident record.",
    ],
    "physical": [
        "Review authorized access procedures and confirm doors and visitor logs are working.",
        "Ask staff to document observations without confrontation or independent pursuit.",
        "Escalate immediate safety concerns to site security or local emergency services.",
    ],
    "legal": [
        "Preserve original records and obtain qualified legal advice before consequential action.",
    ],
    "reputational": [
        "Maintain a factual communications log and designate one authorized spokesperson.",
    ],
    "operational": [
        "Identify critical dependencies and document a continuity fallback.",
    ],
}


@dataclass(frozen=True)
class ObservationScore:
    category: str
    statement: str
    evidence_score: int
    impact: int
    weighted_score: int


def _bounded_int(value: Any, name: str, maximum: int) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or not 0 <= value <= maximum:
        raise ValueError(f"{name} must be an integer from 0 to {maximum}")
    return value


def validate(payload: dict[str, Any]) -> None:
    if not isinstance(payload, dict):
        raise ValueError("assessment must be a JSON object")
    if not isinstance(payload.get("subject"), str) or not payload["subject"].strip():
        raise ValueError("subject is required")
    observations = payload.get("observations")
    if not isinstance(observations, list) or not observations:
        raise ValueError("at least one observation is required")
    for index, item in enumerate(observations):
        if not isinstance(item, dict):
            raise ValueError(f"observation {index} must be an object")
        if item.get("category") not in ALLOWED_CATEGORIES:
            raise ValueError(f"observation {index} has an unsupported category")
        if not isinstance(item.get("statement"), str) or not item["statement"].strip():
            raise ValueError(f"observation {index} requires a statement")
        _bounded_int(item.get("directness"), "directness", 3)
        _bounded_int(item.get("corroboration"), "corroboration", 3)
        _bounded_int(item.get("recency"), "recency", 2)
        _bounded_int(item.get("impact"), "impact", 3)


def assess(payload: dict[str, Any]) -> dict[str, Any]:
    validate(payload)
    scored: list[ObservationScore] = []
    for item in payload["observations"]:
        evidence = item["directness"] + item["corroboration"] + item["recency"]
        weighted = evidence * item["impact"]
        scored.append(
            ObservationScore(
                category=item["category"],
                statement=item["statement"],
                evidence_score=evidence,
                impact=item["impact"],
                weighted_score=weighted,
            )
        )

    total = sum(item.weighted_score for item in scored)
    ceiling = max(1, len(scored) * 24)
    normalized = round(total / ceiling * 100)
    level = "low" if normalized < 25 else "guarded" if normalized < 50 else "elevated" if normalized < 75 else "high"
    categories = sorted({item.category for item in scored})
    controls = [control for category in categories for control in CONTROLS[category]]
    return {
        "subject": payload["subject"],
        "context": payload.get("context", ""),
        "risk": {"score": normalized, "level": level},
        "observations": [item.__dict__ for item in scored],
        "assets": payload.get("assets", []),
        "constraints": payload.get("constraints", []),
        "defensive_controls": controls,
        "assessment_limits": [
            "Observations are user-supplied and remain unverified.",
            "This assessment does not identify an actor or establish intent.",
            "Consequential decisions require qualified human review.",
        ],
    }


def render_markdown(result: dict[str, Any]) -> str:
    lines = [
        f"# Security Brief: {result['subject']}",
        "",
        f"**Risk level:** {result['risk']['level'].upper()} ({result['risk']['score']}/100)",
        "",
        "## Context",
        "",
        result.get("context") or "No context supplied.",
        "",
        "## Evidence register",
        "",
    ]
    for item in result["observations"]:
        lines.append(
            f"- **{item['category']}** — {item['statement']} "
            f"(evidence {item['evidence_score']}/8; impact {item['impact']}/3)"
        )
    lines.extend(["", "## Defensive controls", ""])
    lines.extend(f"- {control}" for control in result["defensive_controls"])
    lines.extend(["", "## Assessment limits", ""])
    lines.extend(f"- {limit}" for limit in result["assessment_limits"])
    lines.append("")
    return "\n".join(lines)
