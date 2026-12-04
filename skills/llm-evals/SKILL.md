---
name: llm-evals
description: "Use when building or running evaluations for LLM applications — defining success criteria, curating eval datasets from real traffic, deterministic checks, LLM-as-judge rubrics and calibration, pairwise comparisons, RAG and agent evals, regression gates in CI, and online monitoring."
license: MIT
---

# LLM Evals

Without evals, every prompt tweak is a guess. Evals turn "it seems
better" into numbers you can compare.

## When to Use This Skill
- Changing prompts, models, retrieval, or tools
- Choosing between models on cost/quality
- Users report regressions you can't reproduce

## 1. Define success
Write criteria per feature: correctness, groundedness, format, tone,
refusal behaviour, latency, cost. Make each one checkable.

## 2. Build a dataset
- Start with 30–100 real examples (sampled and anonymised from logs) plus hand-written edge cases.
- Each case: input, context, and expected output or grading notes.
- Cover the long tail: ambiguous queries, adversarial inputs, empty retrieval, other languages.
- Keep a held-out set you don't tune against.
- Add every production bug as a new case.

## 3. Grade
| Method | Use for |
|--------|---------|
| Exact / regex / JSON schema | Classification, extraction, format |
| Code execution | Generated code, SQL (run against fixtures) |
| Similarity metrics | Rough signal only |
| LLM-as-judge with rubric | Open-ended quality, groundedness, tone |
| Human review | Calibrating judges, high-stakes outputs |

```python
JUDGE = """You are grading an answer for factual grounding.
Context: {context}
Answer: {answer}
Score 1 if every claim is supported by the context, else 0.
Respond as JSON: {{"reasoning": "...", "score": 0 or 1}}"""
```
- Binary or small-scale scores beat 1–10 scales.
- Ask for reasoning before the score.
- Calibrate: compare judge scores with human labels on ~50 cases; iterate the rubric until agreement is high.
- Use a strong model as judge; avoid judging with the same prompt being tested.
- Pairwise comparison (A vs B, randomized order) is more reliable for "which is better".

## 4. Run and compare
- Run the suite on every prompt/model change; record per-case results.
- Report pass rate per criterion and the diff of cases that changed.
- Multiple samples per case if temperature > 0.
- Gate merges on no regression beyond a threshold.

## RAG and agents
- RAG: evaluate retrieval (recall@k on labelled relevant docs) separately from generation (groundedness, answer correctness).
- Agents: check final outcome, tool-call correctness, steps taken, and cost.

## Production
- Log inputs/outputs with trace ids; sample for review.
- Collect user feedback signals; feed failures back into the dataset.

## Rules
- Look at the data — read failures, not just scores.
- Version datasets, prompts, and judge rubrics together.
