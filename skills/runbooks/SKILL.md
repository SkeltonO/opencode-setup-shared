---
name: runbooks
description: "Use when writing or reviewing operational runbooks and playbooks — alert runbooks, diagnosis and mitigation steps, safe copy-paste commands, decision trees, escalation, verification, and keeping runbooks current through drills."
license: MIT
---

# Runbooks

A runbook is read by a tired person under pressure. Optimise for
scanning, safety, and copy-paste.

## When to Use This Skill
- Every paging alert should link to a runbook
- Recurring manual procedures (failover, key rotation, data backfill)
- Onboarding engineers to on-call

## Alert runbook template
```markdown
# HighCheckoutErrorRate

**Severity:** page · **Owner:** payments team · **Dashboard:** <link>

## What it means
5xx rate on /checkout > 2% for 5 minutes. Customers cannot pay.

## Impact check (2 min)
- Dashboard panel "Checkout errors by code"
- Is it all regions or one?

## Diagnose
1. Recent deploy? `kubectl -n payments rollout history deploy/checkout`
2. Payment provider status: <status page link>
3. DB saturation: panel "pg connections"

## Mitigate
- Bad deploy → roll back:
  `kubectl -n payments rollout undo deploy/checkout`
- Provider outage → enable fallback: set flag `payments.fallback=true` in <flag tool>

## Verify
Error rate back under 0.5% for 10 minutes.

## Escalate
After 15 min unresolved: page payments secondary; incident channel #inc-payments.
```

## Writing rules
- Mitigate first, root-cause later. Put the fastest safe fix near the top.
- Commands must be complete and copy-pasteable; mark placeholders clearly (`<namespace>`).
- Flag dangerous steps with **⚠ destructive** and a confirmation check.
- Link dashboards and queries directly — don't describe how to find them.
- Use decision points: "If X, go to step 5."
- Say how to know each step worked.

## Keeping runbooks alive
- Review after every incident that used (or should have used) the runbook.
- Run game days: a new on-call follows the runbook verbatim.
- Store next to alert definitions; CI checks each alert has a `runbook_url`.
- Delete runbooks for removed alerts.

## Automate
If a runbook is just a sequence of commands with no judgement, turn it
into a script or automated remediation, and keep the runbook as the
"when automation fails" path.
