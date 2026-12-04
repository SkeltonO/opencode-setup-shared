---
name: prd-writing
description: "Use when writing or reviewing a PRD / product spec / feature brief — problem and evidence, target users, goals and non-goals, user stories and jobs-to-be-done, prioritised requirements (must/should/could), acceptance criteria, success metrics and guardrails, constraints, risks, open questions, and rollout plan."
license: MIT
---

# PRD Writing

A PRD explains **what problem we're solving, for whom, and how we'll
know it worked** — leaving the "how" to design and engineering.

## When to Use This Skill
- Kicking off a feature or product initiative
- Stakeholders disagree on scope
- Engineers start building without clear acceptance criteria

## Template
```markdown
# <Feature name> — PRD
Owner · Status (draft/review/approved) · Last updated · Links (designs, RFC, tickets)

## Problem
Who has the problem, what it is, and evidence (data, research, support tickets, quotes).

## Goals
- Measurable outcomes (e.g., cut time-to-first-invoice from 3 days to 1)
## Non-goals
- What we deliberately won't do in this version

## Users and scenarios
Primary persona(s); key scenarios or jobs-to-be-done.

## Requirements
| # | Requirement | Priority | Notes |
|---|-------------|----------|-------|
| R1 | Users can import contacts from CSV | Must | up to 10k rows |
| R2 | Duplicate detection by email | Should | |

### Acceptance criteria (R1)
- Given a valid CSV ≤ 10k rows, when the user uploads it, then contacts appear within 30 s
- Given rows with errors, the import continues and a downloadable error report lists row numbers and reasons

## Success metrics
Primary metric, target, and measurement method; guardrail metrics that must not regress.

## Constraints and dependencies
Legal, platform, deadlines, other teams.

## Risks and mitigations
## Open questions
## Rollout
Beta group, feature flag, migration, docs, support training.
```

## Writing rules
- Lead with the problem; a PRD without evidence is an opinion.
- Non-goals prevent scope creep — be explicit.
- Requirements describe behaviour and outcomes, not UI implementation ("users can find X in under 3 clicks" not "add a blue button").
- Acceptance criteria are testable (Given/When/Then works well).
- Prioritise ruthlessly (MoSCoW); "must" means the release fails without it.
- Keep open questions visible with owners and due dates.
- One to four pages; link to research and designs rather than inlining them.

## Review
- Engineering: feasibility, hidden complexity, sequencing.
- Design: scenarios, edge cases.
- Data/analytics: can the metrics actually be measured?
- Support/legal/security as relevant.

Update the PRD as decisions are made; mark it approved before build starts.
