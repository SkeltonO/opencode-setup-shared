---
name: developer-blog-posts
description: "Use when writing or editing developer-facing articles — engineering blog posts, tutorials, deep dives, postmortem-style \"how we built/fixed X\" stories, launch posts — choosing the reader and angle, outlines, hooks and titles, runnable code samples, diagrams and benchmarks, editing passes, and calls to action."
license: MIT
---

# Developer Blog Posts

## When to Use This Skill
- Engineering blog posts ("How we cut build times by 70%")
- Tutorials and how-tos
- Launch or feature posts for a developer audience

## Pick the reader and the promise
Write one sentence: "After reading this, a <backend engineer using Postgres> will be able to <find and fix slow queries with pg_stat_statements>." If you can't, the post isn't ready.

## Post types
| Type | Structure |
|------|-----------|
| Tutorial | Goal & prerequisites → steps with code → result → next steps |
| Deep dive | Question → background → investigation → findings → implications |
| War story | Situation → what broke → how we found it → fix → lessons |
| Comparison | Criteria → options → results with data → recommendation and when it differs |

## Title and intro
- Titles promise a specific outcome or insight: "Debugging a 3-second Postgres query with EXPLAIN ANALYZE" beats "Postgres Performance Tips".
- First paragraph: the problem, why it matters, and what the reader will get. No throat-clearing history.
- Show the result early (the graph, the final output) to earn attention.

## Code samples
- Every snippet runs as shown, or is clearly marked as an excerpt; link a full repo.
- State versions (language, framework).
- Keep snippets short; highlight the lines that matter; explain why, not just what.
- Show output and errors readers will see.

## Evidence
- Benchmarks: environment, method, numbers, and caveats.
- Diagrams for architecture and flows; screenshots for UI.
- Honest trade-offs build more trust than hype.

## Editing passes
1. **Structure**: does each section serve the promise? Cut tangents.
2. **Clarity**: short paragraphs, descriptive headings, define terms on first use.
3. **Line edit**: remove "simply", "just", "obviously", filler, passive voice where it hides the actor.
4. **Technical review** by someone who'll try the steps.
5. **Read aloud** the intro and conclusion.

## Ending
Summarise the takeaway in two or three sentences, then a next step: repo link, docs, related post, or a question for discussion.

## Rules
- One main idea per post.
- Scannable headings so skimmers still learn something.
- Don't publish internal details (hostnames, customer data, secrets) — review with security if unsure.
