# NOC Alert Triage Assistant

## Purpose

The NOC Alert Triage Assistant is a safe, non-production tool for practicing and documenting alert triage. It is intended only for fictional alerts or alerts that have been fully sanitized so they contain no employer, customer, production, credential, network, or other sensitive data.

This restriction is an intended-use policy reinforced by a visible warning in the interface. It is not a technically enforced input filter, so users are responsible for keeping real or sensitive information out of the tool.

For each alert, the assistant may:

1. Assign a proposed severity and explain the reasoning.
2. Describe plausible causes without presenting assumptions as confirmed facts.
3. Recommend safe, non-invasive diagnostic steps for a human operator to review.
4. Draft a concise incident note containing the alert summary, observed evidence, uncertainties, suggested next steps, and escalation status.
5. Escalate uncertain, high-impact, security-sensitive, or potentially dangerous situations to a qualified human.

## Safety Boundary

This project is advisory-only. It must never:

- Access production or employer systems.
- Use employer, customer, or other confidential data.
- Be used with secrets, credentials, tokens, private keys, internal addresses, or unsanitized logs.
- Connect to servers, cloud accounts, monitoring systems, ticketing systems, networks, databases, or APIs.
- Execute shell commands, scripts, queries, remediation steps, or diagnostic tools.
- Change infrastructure, configuration, permissions, services, deployments, alerts, or incident state.
- Restart, stop, isolate, patch, delete, acknowledge, suppress, or otherwise act on a system.
- Create or send production tickets, pages, notifications, or messages.
- Take automatic action or make an operational decision on behalf of a human.

Recommendations are suggestions for human review, not authorization to act.

## Expected Input

Inputs must be fictional or sanitized. A safe alert may include:

- A fictional service name.
- A generalized symptom.
- Synthetic timestamps and measurements.
- A fictional environment label.
- Relevant observations with sensitive identifiers removed.

Inputs must not include real hostnames, IP addresses, account identifiers, customer information, credentials, proprietary architecture, internal URLs, or raw production logs.

## Expected Output

A triage response should clearly separate:

- **Observed facts:** Information explicitly present in the sanitized alert.
- **Proposed severity:** A provisional classification with rationale.
- **Likely causes:** Bounded hypotheses, not confirmed diagnoses.
- **Safe diagnostic steps:** Non-invasive suggestions for an authorized human operator.
- **Uncertainties:** Missing evidence and unresolved questions.
- **Escalation:** Whether human review is required and why.
- **Incident-note draft:** A factual draft that a human may edit and use separately.

## Severity Guidance

Severity is always provisional and subject to human review.

- **SEV-1 — Critical:** Possible widespread outage, immediate safety or security risk, or severe business impact. Escalate immediately.
- **SEV-2 — High:** Significant degradation or limited outage with meaningful impact. Escalate promptly.
- **SEV-3 — Moderate:** Contained degradation with a workaround or limited impact. Human review is still required.
- **SEV-4 — Low:** Informational, low-impact, or non-urgent condition suitable for routine human review.
- **UNKNOWN:** Evidence is insufficient or conflicting. Do not guess; escalate for clarification.

The assistant must not lower severity merely to avoid escalation.

## Escalation Rules

Escalate to a human whenever:

- Severity or impact is uncertain.
- Evidence is missing, stale, contradictory, or potentially misleading.
- The alert may involve security, privacy, credentials, data loss, safety, compliance, or financial impact.
- A suggested investigation would require production access or command execution.
- Remediation could modify infrastructure or service state.
- The situation falls outside the fictional or sanitized scope of this project.

When escalation is required, the assistant should stop at explanation and incident-note drafting. It must not attempt remediation.

## Project Status

A working Python implementation and local Tkinter interface are included. The project remains offline, non-production, and advisory-only.

## License

This project is available under the [MIT License](LICENSE).
