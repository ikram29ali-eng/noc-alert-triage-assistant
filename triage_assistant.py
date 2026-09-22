"""Safe, offline triage for fictional or fully sanitized IT alerts.

This module only transforms text into an advisory triage summary. It has no
network, command-execution, credential, ticketing, or infrastructure access.
"""

from __future__ import annotations

import json
import re
import sys
from typing import Any

SECURITY_TERMS = (
    "suspicious login", "failed login", "unauthorized", "brute force",
    "credential", "malware", "phishing", "security", "account compromise",
)
INCOMPLETE_TERMS = (
    "unspecified", "unknown", "unclear", "missing information",
    "no affected service", "no timestamp", "no impact information",
)


def _contains(text: str, terms: tuple[str, ...]) -> bool:
    return any(term in text for term in terms)


def _classify_alert(text: str) -> str:
    if _contains(text, SECURITY_TERMS):
        return "security"
    unavailable_service = re.search(
        r"\b(?:website|site|service)\s+(?:(?:is|appears|reported)\s+)?unavailable\b",
        text,
    )
    positive_outage = "outage" in text and "no confirmed outage" not in text
    if unavailable_service or positive_outage:
        return "availability"
    if _contains(text, ("high cpu", "cpu utilization", "cpu usage")):
        return "cpu"
    if _contains(text, ("low disk", "disk space", "filesystem space")):
        return "disk"
    return "general"


def _is_incomplete(text: str) -> bool:
    return len(text.split()) < 4 or _contains(text, INCOMPLETE_TERMS)


def _severity(category: str, text: str, incomplete: bool) -> tuple[str, str]:
    if category == "security":
        return (
            "SEV-2",
            "The alert describes suspicious authentication or security activity that requires prompt human investigation.",
        )
    if incomplete:
        return (
            "UNKNOWN",
            "The alert lacks enough reliable scope, timing, or impact information for a defensible severity assignment.",
        )
    if category == "availability":
        return (
            "SEV-1",
            "The alert describes a complete availability failure, which may have broad and immediate impact.",
        )
    if category == "cpu":
        return (
            "SEV-2" if _contains(text, ("95%", "latency", "degraded")) else "SEV-3",
            "Sustained CPU pressure can degrade service; the proposed level depends on whether impact is also reported.",
        )
    if category == "disk":
        write_failure_reported = bool(re.search(r"\bwrite failures?\b", text)) and not bool(
            re.search(r"\bno(?: current)? write failures?\b", text)
        )
        return (
            "SEV-2" if write_failure_reported or _contains(text, ("0% free", "1% free", "2% free")) else "SEV-3",
            "Low disk capacity can become disruptive, but the alert does not establish a critical outage unless failures are already occurring.",
        )
    return (
        "SEV-3",
        "The alert contains enough information for review but does not establish widespread or critical impact.",
    )


def _possible_causes(category: str) -> list[str]:
    causes = {
        "security": [
            "Repeated invalid authentication attempts.",
            "A misconfigured client repeatedly using outdated access details.",
            "Potential hostile login activity; this is unconfirmed.",
        ],
        "availability": [
            "An application or dependency may be unavailable.",
            "A recent configuration or deployment change may have affected service health.",
            "A monitoring-path problem may be producing a false availability signal.",
        ],
        "cpu": [
            "A temporary workload increase.",
            "An inefficient or stalled application process.",
            "Resource contention or insufficient capacity for the current workload.",
        ],
        "disk": [
            "Expected data growth or retained logs.",
            "Temporary files or failed cleanup activity.",
            "Unexpected application output growth.",
        ],
        "general": [
            "A service health issue.",
            "A monitoring or data-quality problem.",
            "A recent authorized change; this is unconfirmed.",
        ],
    }
    return causes[category]


def _diagnostic_suggestions(category: str, incomplete: bool) -> list[str]:
    suggestions = [
        "Have an authorized human verify the alert timestamp, affected scope, and current impact in approved monitoring tools.",
        "Have an authorized human compare the alert with approved change and maintenance records.",
        "Preserve the available evidence and record what is missing or contradictory.",
    ]
    if incomplete:
        suggestions.insert(0, "Request the missing service, timestamp, measurement, duration, and impact details before drawing conclusions.")
    if category == "security":
        suggestions.append("Escalate to the authorized security or incident-response contact for review of sanitized authentication evidence.")
    elif category == "availability":
        suggestions.append("Ask an authorized operator to confirm the symptom from an independent approved health view.")
    elif category == "cpu":
        suggestions.append("Ask an authorized operator to review approved CPU, latency, workload, and saturation dashboards for the same interval.")
    elif category == "disk":
        suggestions.append("Ask an authorized operator to review approved capacity trends and identify which data category is growing.")
    return suggestions


def triage_alert(alert_text: str) -> dict[str, Any]:
    """Return an advisory triage record without performing any action."""
    if not isinstance(alert_text, str):
        raise TypeError("alert_text must be a string")
    normalized = " ".join(alert_text.strip().split())
    if not normalized:
        normalized = "No alert details were supplied."

    lowered = normalized.lower()
    category = _classify_alert(lowered)
    incomplete = _is_incomplete(lowered) or normalized == "No alert details were supplied."
    severity, reasoning = _severity(category, lowered, incomplete)

    measurements = re.findall(r"\b\d+(?:\.\d+)?%\b", normalized)
    durations = re.findall(r"\b\d+\s+(?:seconds?|minutes?|hours?)\b", normalized, flags=re.IGNORECASE)
    observed_facts = [f"The supplied alert states: {normalized}"]
    if measurements:
        observed_facts.append("Reported percentage measurements: " + ", ".join(measurements) + ".")
    if durations:
        observed_facts.append("Reported durations: " + ", ".join(durations) + ".")

    uncertainties = [
        "The assistant cannot verify the alert against any system or external source.",
        "The listed causes are hypotheses, not confirmed diagnoses.",
    ]
    if incomplete:
        uncertainties.insert(0, "Important scope, timing, measurement, or impact information is missing.")
    if category == "security":
        uncertainties.append("No account compromise or malicious actor is confirmed by the alert text alone.")

    escalation_required = incomplete or category in {"security", "availability", "disk"} or severity in {"SEV-1", "SEV-2", "UNKNOWN"}
    if category == "cpu" and escalation_required:
        escalation_reason = "Human escalation is required because sustained resource pressure is accompanied by signs of service degradation."
    elif category == "availability":
        escalation_reason = "Human escalation is required because the alert indicates a confirmed or suspected outage."
    elif category == "disk":
        escalation_reason = "Human escalation is required because continued disk growth creates a risk of capacity exhaustion."
    elif category == "security":
        escalation_reason = "Human escalation is required because the alert may represent a possible security event."
    elif severity == "UNKNOWN":
        escalation_reason = "Human escalation is required because missing or conflicting information prevents a reliable assessment."
    else:
        escalation_reason = "Human review is recommended, but urgent escalation is not indicated by the supplied fictional facts."

    incident_note = (
        f"Provisional incident note\n"
        f"Alert summary: {normalized}\n"
        f"Proposed severity: {severity}\n"
        f"Observed impact: Based only on the supplied fictional or sanitized text; not independently verified.\n"
        f"Assessment: {reasoning}\n"
        f"Uncertainty: {' '.join(uncertainties)}\n"
        f"Escalation: {'Required' if escalation_required else 'Routine human review'} — {escalation_reason}\n"
        f"Action taken: None. This assistant cannot access systems or perform operational actions."
    )

    return {
        "observed_facts": observed_facts,
        "proposed_severity": severity,
        "severity_reasoning": reasoning,
        "possible_causes": _possible_causes(category),
        "safe_diagnostic_suggestions": _diagnostic_suggestions(category, incomplete),
        "uncertainties": uncertainties,
        "human_escalation": {
            "required": escalation_required,
            "reason": escalation_reason,
        },
        "draft_incident_note": incident_note,
    }


def main(argv: list[str] | None = None) -> int:
    """Read fictional alert text from arguments or standard input and print JSON."""
    arguments = sys.argv[1:] if argv is None else argv
    text = " ".join(arguments).strip() if arguments else sys.stdin.read().strip()
    result = triage_alert(text)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
