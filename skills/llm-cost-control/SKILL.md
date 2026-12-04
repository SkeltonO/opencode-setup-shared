---
name: llm-cost-control
description: "Use when reducing cost or latency of LLM-powered features — per-request token accounting, model tiering and routing, prompt caching, context/RAG trimming, conversation summarisation, batch APIs, max output limits, response caching, and spend monitoring and budgets."
license: MIT
---

# LLM Cost Control

## When to Use This Skill
- Spend is growing faster than usage
- Latency is high because prompts are huge
- Deciding which model to use for which step

## Measure first
Log per request: feature, model, input tokens, cached tokens, output
tokens, latency, and cost. Group by feature — usually one or two flows
dominate spend.

## Levers (biggest first)
1. **Right-size the model.** Use smaller/faster models for classification, extraction, routing, and summarisation; reserve frontier models for hard reasoning. Validate with evals before switching.
2. **Prompt caching.** Put stable content (system prompt, tool definitions, reference docs) first and mark it cacheable per your provider's API; cached input tokens are billed at a steep discount and process faster.
3. **Trim context.**
   - Retrieve fewer, better chunks (rerank, then top 3–5).
   - Summarise or window long conversations.
   - Remove verbose tool outputs from history once used.
4. **Cap output.** Set `max_tokens`; ask for concise formats; structured outputs instead of prose.
5. **Batch.** Use batch APIs for offline work (evals, backfills, nightly jobs) at reduced prices.
6. **Cache responses.** Exact-match cache for repeated queries; semantic cache only where staleness and false hits are acceptable.
7. **Avoid wasted calls.** Short-circuit with rules or regex when the answer is deterministic; debounce user-triggered generation.

## Routing pattern
```python
def answer(q):
    route = small_model.classify(q, labels=["faq", "simple", "complex"])
    if route == "faq":
        return faq_lookup(q)
    model = SMALL if route == "simple" else LARGE
    return model.generate(q)
```
Measure misroutes; escalate to the larger model when the small one signals low confidence or validation fails.

## Agents
- Limit max steps and total tokens per task.
- Give tools concise outputs and pagination.
- Use cheaper models for sub-agents doing search/summarise.

## Budgets
- Per-user and per-tenant quotas; alerts on daily spend anomalies.
- Show cost in dashboards next to usage and quality metrics.

## Rules
- Never cut cost without re-running evals — quality regressions cost more.
- Check current provider pricing and cache rules; they change.
