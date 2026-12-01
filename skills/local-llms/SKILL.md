---
name: local-llms
description: "Use when running open-weight LLMs locally or self-hosted — Ollama, llama.cpp/GGUF, LM Studio, vLLM, MLX; model and quantisation choice (Q4_K_M, Q8, AWQ), VRAM sizing, context length, Modelfiles, OpenAI-compatible endpoints, embeddings, and throughput tuning."
license: MIT
---

# Local LLMs

## When to Use This Skill
- Privacy-sensitive data that can't leave the machine or VPC
- Offline development, cost control, or experimentation
- Serving an open model to an internal team

## Choosing a runtime
| Runtime | Best for |
|---------|----------|
| Ollama | Easiest local setup, model library, REST + OpenAI-compatible API |
| llama.cpp (`llama-server`) | GGUF models, CPU/GPU/Apple Silicon, fine control |
| LM Studio | GUI exploration, local server |
| MLX (`mlx-lm`) | Apple Silicon efficiency |
| vLLM / SGLang / TGI | Multi-user GPU serving, high throughput, batching |

## Sizing memory
Rough weight memory = parameters × bytes per weight:
- FP16: 2 bytes → 8B model ≈ 16 GB
- Q8: ~1 byte → ≈ 8.5 GB
- Q4_K_M: ~0.6 bytes → ≈ 5 GB
Add KV cache, which grows with context length and concurrent requests.
Q4_K_M/Q5_K_M are good quality/size defaults; go higher precision for
code and maths if memory allows.

## Ollama
```bash
ollama pull qwen3:8b
ollama run qwen3:8b "Summarise this log: ..."
ollama serve                        # http://localhost:11434
```
```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
resp = client.chat.completions.create(model="qwen3:8b",
    messages=[{"role": "user", "content": "Hello"}])
```
Customise with a `Modelfile` (system prompt, `num_ctx`, temperature). Set
`OLLAMA_KEEP_ALIVE` to keep models loaded; raise context with `num_ctx`
(the default is small).

## vLLM
```bash
vllm serve Qwen/Qwen3-8B --max-model-len 16384 --gpu-memory-utilization 0.9
```
Continuous batching serves many users per GPU; use AWQ/GPTQ/FP8 quantised weights to fit larger models.

## Picking a model
- Match task: instruct/chat models for assistants, coder models for code, embedding models for retrieval.
- Check licence terms for commercial use.
- Evaluate on your own prompts — leaderboard rank doesn't transfer reliably.

## Rules
- Bind servers to localhost or put auth in front; these APIs have no auth by default.
- Keep prompts/tool schemas portable so you can switch between local and hosted models.
- Measure tokens/sec and time-to-first-token under realistic concurrency.
