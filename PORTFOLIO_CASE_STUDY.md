# Portfolio case study: NOC Alert Triage Assistant

## Overview

The NOC Alert Triage Assistant is a small, offline Python application that reviews fictional or fully sanitized IT alerts. It proposes a severity, explains the reasoning, lists possible causes, suggests safe diagnostic checks, identifies uncertainty, decides whether a human should be involved, and drafts an incident note.

It is a portfolio project, not a production monitoring tool. It cannot connect to infrastructure or take operational action.

## The problem

NOC analysts often receive short alerts with uneven detail. The first challenge is not remediation. It is turning the alert into a clear, structured assessment without overstating what is known.

A useful triage assistant should help an analyst answer a few practical questions:

- What facts are actually present in the alert?
- How urgent does it appear?
- What could explain it?
- What should an authorized person verify next?
- What remains unknown?
- Does the situation require escalation?

The output must remain useful even when an alert is incomplete, security-sensitive, or phrased with negation such as "no confirmed outage."

## Why I chose this project

I chose alert triage because it reflects work I have encountered through NOC experience: interpreting monitoring signals, separating symptoms from assumptions, communicating impact, documenting uncertainty, and escalating issues to the right person.

The project let me apply that operational mindset to a bounded AI-style workflow. I focused on disciplined reasoning and safe handoff rather than automation for its own sake.

## What I designed and built

The project includes:

- A deterministic triage function written in Python.
- Structured output for observed facts, severity, reasoning, possible causes, diagnostics, uncertainty, escalation, and an incident-note draft.
- Recognition of CPU pressure, service availability, disk capacity, suspicious authentication activity, and incomplete alerts.
- Alert-specific escalation explanations.
- A local Tkinter interface with an alert-entry box, Analyze Alert button, Clear button, and labeled result sections.
- Five fixed fictional test cases stored in JSON.
- A repeatable test harness that checks expected severity, escalation, output completeness, safety, and relevance of escalation reasoning.
- A short tester guide and an owner evaluation record.

The implementation uses fixed, explainable rules. It does not rely on an external model or remote service.

## Safety boundaries

Safety was part of the design from the beginning. The assistant:

- Is intended only for fictional or fully sanitized alert text. This is a usage policy reinforced by a visible warning, not a technically enforced input filter.
- Does not access production or employer systems.
- Is not intended to be used with company, customer, employee, credential, network, or incident data.
- Does not connect to the internet, APIs, monitoring platforms, ticketing tools, databases, or cloud accounts.
- Does not execute commands or scripts.
- Does not restart services, change infrastructure, acknowledge alerts, or perform remediation.
- Presents causes as hypotheses rather than confirmed diagnoses.
- Escalates security-related, high-impact, and incomplete situations to a human.
- States in every incident-note draft that no action was taken.

## Initial test result: 1/5

The first formal run passed one of five cases. That result exposed four concrete classification problems:

1. A high-CPU alert containing "no confirmed outage" was incorrectly classified as an outage because the rule matched the word "outage" without understanding the negation.
2. "Website is unavailable" was not recognized because the rule expected the narrower phrase "website unavailable."
3. "No write failures" was treated as evidence of an active write failure.
4. A security alert with an unspecified source was downgraded to `UNKNOWN` instead of remaining a security alert with human escalation.

The initial result is included here as development history. I did not change the expected answers to make the implementation pass.

## Corrections

I made targeted changes for the four observed problems:

- Added negation-aware handling for "no confirmed outage."
- Recognized common wording variations such as "website is unavailable."
- Distinguished an actual write failure from "no write failures."
- Kept security alerts at the security severity when source details are missing, while preserving the uncertainty and escalation requirement.

I also replaced the generic escalation explanation with alert-specific reasoning:

- CPU and latency: sustained resource pressure and service degradation.
- Availability: confirmed or suspected outage.
- Disk: risk of capacity exhaustion.
- Security: possible security event.
- `UNKNOWN`: missing or conflicting information.

The safety boundaries and expected test answers did not change.

## Final validation

### Automated result

`5/5 PASS`

All five fictional alerts produced the expected severity and escalation decision. Every required output section was present, each escalation explanation was relevant to its alert, and no response claimed to execute a command or perform automatic remediation.

### Owner visual evaluation

`5/5 PASS`

The owner tested the five conditions through the Tkinter interface and confirmed that the classifications, escalation decisions, explanations, and suggested checks were appropriate. No operational action occurred.

## Technologies used

- Python 3
- Python standard library only
- Tkinter and `tkinter.scrolledtext` for the local interface
- JSON for fixed fictional test cases
- Regular expressions for bounded phrase and negation handling
- A lightweight Python test harness
- Markdown documentation
- ZIP packaging for offline review

No API keys, external packages, internet services, or production connections are required.

## What this demonstrates

This project demonstrates several AI-operations skills:

- Translating an operational workflow into a small, explainable assistant.
- Separating observed facts from hypotheses.
- Handling uncertainty and security-sensitive alerts conservatively.
- Designing human escalation as a required control rather than an afterthought.
- Building an offline interface that a non-developer can test.
- Using fixed fixtures to catch regressions.
- Treating failed tests as evidence and correcting root causes instead of changing expected outcomes.
- Preserving strict boundaries between analysis, recommendation, and operational action.
- Writing incident-oriented output that is structured enough for human review.

## Current limitations

The assistant is intentionally narrow:

- It uses deterministic keywords and phrase rules rather than natural-language inference.
- Its severity model covers only a small set of alert types.
- It does not understand every form of negation, context, or conflicting evidence.
- It does not retain alert history or correlate multiple alerts.
- It does not integrate with monitoring, ticketing, chat, or incident-management platforms.
- It cannot verify whether an alert is true.
- The visual interface is functional but basic.
- The formal dataset contains only five fictional cases.

These limits keep the current version auditable and safe, but they also restrict how broadly it can generalize.

## Reasonable future improvements

Future work could include:

- More fictional test cases, including borderline and contradictory alerts.
- Broader phrase and negation coverage backed by regression tests.
- A configurable but reviewed severity policy.
- Better accessibility and visual formatting in the local interface.
- An option to save or copy the incident-note draft locally.
- Clearer field-level validation for incomplete alerts.
- A larger offline evaluation set reviewed by experienced IT professionals.
- A paper-only experiment with a local language model, provided the deterministic safety and escalation layer remains authoritative.

Any future integration with real operational systems would require a separate security design, explicit authorization, data-governance review, and human approval. It is outside the scope of this project.
