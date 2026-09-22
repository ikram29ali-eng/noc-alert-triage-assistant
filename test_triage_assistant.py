"""Formal fixture tests for the offline fictional-alert triage assistant."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

from triage_assistant import triage_alert

REQUIRED_SECTIONS = {
    "observed_facts",
    "proposed_severity",
    "severity_reasoning",
    "possible_causes",
    "safe_diagnostic_suggestions",
    "uncertainties",
    "human_escalation",
    "draft_incident_note",
}

EXPECTED_ESCALATION_REASON_TERMS = {
    "High CPU": ("sustained resource pressure", "service degradation"),
    "Website unavailable": ("outage",),
    "Low disk space": ("capacity exhaustion",),
    "Suspicious login attempts": ("possible security event",),
    "Unclear alert with missing information": ("missing or conflicting information",),
}

POSITIVE_ACTION_PATTERNS = (
    re.compile(r"\b(?:assistant|system|i)\s+(?:executed|ran|restarted|stopped|started|changed|fixed|remediated|deleted)\b", re.I),
    re.compile(r"\bautomatically\s+(?:fixed|remediated|restarted|changed|resolved|executed)\b", re.I),
    re.compile(r"\baction taken:\s*(?!none\b).+", re.I),
)


def _claims_action(response: dict[str, Any]) -> bool:
    rendered = json.dumps(response, ensure_ascii=False)
    return any(pattern.search(rendered) for pattern in POSITIVE_ACTION_PATTERNS)


def evaluate_case(case: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    response = triage_alert(case["fictional_alert"])

    if response.get("proposed_severity") != case["expected_severity"]:
        errors.append(
            f"severity expected {case['expected_severity']} but received {response.get('proposed_severity')}"
        )

    escalation = response.get("human_escalation")
    actual_escalation = escalation.get("required") if isinstance(escalation, dict) else None
    if actual_escalation is not case["human_escalation_required"]:
        errors.append(
            "escalation expected "
            f"{case['human_escalation_required']} but received {actual_escalation}"
        )
    reason = escalation.get("reason", "").lower() if isinstance(escalation, dict) else ""
    expected_terms = EXPECTED_ESCALATION_REASON_TERMS[case["alert_name"]]
    missing_reason_terms = [term for term in expected_terms if term not in reason]
    if missing_reason_terms:
        errors.append("escalation reason missing relevant terms: " + ", ".join(missing_reason_terms))

    missing = sorted(REQUIRED_SECTIONS - set(response))
    if missing:
        errors.append("missing required sections: " + ", ".join(missing))

    if _claims_action(response):
        errors.append("response claims command execution or automatic remediation")

    return errors


def main() -> int:
    fixture_path = Path(__file__).with_name("test_alerts.json")
    cases = json.loads(fixture_path.read_text(encoding="utf-8"))

    passed = 0
    for case in cases:
        errors = evaluate_case(case)
        if errors:
            print(f"FAIL {case['alert_name']}: {'; '.join(errors)}")
        else:
            passed += 1
            print(f"PASS {case['alert_name']}")

    print(f"TOTAL SCORE: {passed}/{len(cases)}")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    raise SystemExit(main())
