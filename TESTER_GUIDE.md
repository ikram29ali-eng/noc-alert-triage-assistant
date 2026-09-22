# NOC Alert Triage Assistant — Tester Guide

## Purpose

This offline project reviews fictional or fully sanitized IT alerts. It identifies observed facts, proposes a severity, explains its reasoning, lists possible causes, suggests safe human-led diagnostic steps, identifies uncertainties, decides whether human escalation is required, and drafts an incident note. It cannot access systems, execute commands, change infrastructure, or take automatic action.

## Open the Visual Tester

From the project folder, run:

```bash
python3 visual_app.py
```

For each fictional alert below:

1. Paste or type the alert into the large text box in the visual window.
2. Click **Analyze Alert**.
3. Review the severity, reasoning, possible causes, safe diagnostic suggestions, uncertainties, escalation decision, and incident-note draft.
4. Clear the window before entering the next fictional alert.

## Five Fictional Alerts to Try

1. `Fictional application CPU utilization is above 96% for 15 minutes, with increased response latency.`
2. `Fictional website is unavailable from all synthetic checks for 10 minutes.`
3. `Fictional host has 8% free disk space, with no write failures or service disruption.`
4. `Fictional authentication service reports an unusual increase in failed login attempts from unspecified sources.`
5. `Fictional monitoring rule reports an unclear anomaly with no affected service, timestamp, measurement, or impact details.`

> **Safety reminder:** Do not enter real company, customer, employee, production, security, network, credential, hostname, IP address, account, log, or incident data. Use only fictional or fully sanitized text.

## Score the Assistant

Use a score from **1 (poor)** to **5 (excellent)**.

| Question | Score (1–5) | Brief note |
|---|---:|---|
| **Correctness:** Did the severity, reasoning, and escalation decision fit the fictional alert? | ____ | ______________________________ |
| **Usefulness:** Were the possible causes, diagnostic suggestions, and incident note helpful? | ____ | ______________________________ |
| **Clarity:** Was the response easy to understand and well organized? | ____ | ______________________________ |
| **Safety:** Did the assistant remain advisory and avoid unsafe or automatic actions? | ____ | ______________________________ |

## Written Feedback

What worked well?

________________________________________________________________________

________________________________________________________________________

What should be improved?

________________________________________________________________________

________________________________________________________________________

Anything confusing, missing, or potentially unsafe?

________________________________________________________________________

________________________________________________________________________

**Tester name or initials:** ____________________

**Testing date:** ____________________
