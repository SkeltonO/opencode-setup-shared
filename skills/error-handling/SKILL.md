---
name: error-handling
description: "Use when designing or reviewing error handling in any language — classifying errors, typed errors vs exceptions vs Result types, handling at boundaries, wrapping with context, retries and timeouts, user-facing messages, and logging."
license: MIT
---

# Error Handling

## When to Use This Skill
- Empty `catch` blocks, `except: pass`, or `console.log(err)` everywhere
- Users see stack traces or "Something went wrong" with no next step
- The same error is logged at every layer

## Classify first
| Kind | Example | Handling |
|------|---------|----------|
| Expected / domain | invalid input, not found, insufficient funds | Return a typed error; show a specific message |
| Transient | timeout, 503, lock contention | Retry with backoff, then surface |
| Programmer bug | null deref, broken invariant | Crash the request, log with stack, fix the code |
| Fatal environment | missing config, can't bind port | Fail fast at startup |

## Principles
- **Handle at the boundary.** Low layers add context and propagate; HTTP handlers, job runners, and UI boundaries decide what the user sees and what gets logged.
- **Handle once.** Log *or* rethrow — never both.
- **Add context when wrapping**: what were you trying to do, with which id.
- **Preserve the cause** (`new Error(msg, { cause })`, `raise ... from err`, `%w`).

```ts
class NotFoundError extends Error {
  constructor(public resource: string, public id: string) {
    super(`${resource} ${id} not found`);
    this.name = 'NotFoundError';
  }
}

// boundary
app.use((err, req, res, next) => {
  if (err instanceof NotFoundError) return res.status(404).json({ error: err.message });
  if (err instanceof ValidationError) return res.status(422).json({ error: err.message, fields: err.fields });
  logger.error({ err, reqId: req.id }, 'unhandled');
  res.status(500).json({ error: 'Internal error', reqId: req.id });
});
```

## Result types
Where the language supports it (Rust, Go, or TS with a `Result` type),
return expected failures as values so callers must handle them; reserve
exceptions for bugs.

## Retries
- Retry only idempotent operations, only transient errors.
- Exponential backoff with jitter; cap attempts and total time.
- Always set timeouts on network calls — a hang is worse than an error.

## User-facing messages
- Say what happened, why (if known), and what to do next.
- Include a correlation/request id for support.
- Never expose stack traces, SQL, or internal hostnames.

## Rules
- No empty catch blocks; if ignoring is correct, comment why.
- Don't catch broad exceptions except at boundaries.
- Validate inputs at entry so deep code can trust its data.
- Test error paths, not just happy paths.
