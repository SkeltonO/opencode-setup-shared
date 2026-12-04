---
name: content-security-policy
description: "Use when designing, deploying, or debugging a Content-Security-Policy — strict CSP with nonces/hashes and strict-dynamic, allowlist pitfalls, report-only rollout, reporting endpoints, framework nonce support (Next.js, Express, Django), third-party scripts, and related headers."
license: MIT
---

# Content Security Policy

CSP tells the browser which scripts, styles, and connections a page may
use. A strict policy turns most XSS bugs into blocked requests.

## When to Use This Skill
- Adding security headers to a web app
- Pen test or scanner flagged missing/weak CSP
- CSP violations breaking features

## Strict policy (recommended)
```
Content-Security-Policy:
  script-src 'nonce-{RANDOM}' 'strict-dynamic' https: 'unsafe-inline';
  object-src 'none';
  base-uri 'none';
  frame-ancestors 'self';
  report-to csp;
```
- A fresh random nonce per response, added to every `<script nonce="…">`.
- `'strict-dynamic'` lets nonce'd scripts load their dependencies.
- `https:` and `'unsafe-inline'` are fallbacks ignored by modern browsers when a nonce is present.
- For static sites, use hashes (`'sha256-…'`) of inline scripts instead of nonces.

Host allowlists (`script-src https://cdn.example.com`) are weak — any
JSONP or script gadget on that host bypasses them.

## Rollout
1. Ship `Content-Security-Policy-Report-Only` with your target policy.
2. Collect reports (`Reporting-Endpoints: csp="https://example.com/csp-reports"`, plus `report-uri` for older browsers).
3. Fix violations: move inline handlers (`onclick=`) to JS, add nonces, remove `javascript:` URLs.
4. Enforce once reports are clean; keep reporting on.

## Nonce example (Express)
```js
app.use((req, res, next) => {
  res.locals.nonce = crypto.randomBytes(16).toString('base64');
  res.setHeader('Content-Security-Policy',
    `script-src 'nonce-${res.locals.nonce}' 'strict-dynamic'; object-src 'none'; base-uri 'none'`);
  next();
});
// template: <script nonce="<%= nonce %>" src="/app.js"></script>
```
Nonces require dynamic rendering; cached HTML must not reuse a nonce across users.

## Other directives
- `default-src 'self'` as a baseline, then `img-src`, `connect-src`, `font-src`, `style-src` as needed.
- `frame-ancestors` replaces `X-Frame-Options` for clickjacking.
- `upgrade-insecure-requests` for mixed content.
- Trusted Types (`require-trusted-types-for 'script'`) to lock down DOM XSS sinks.

## Rules
- Never add `'unsafe-eval'` without a documented reason; find a CSP-compatible library instead.
- Test with the browser console and a CSP evaluator.
- CSP is defence in depth — still escape output and sanitise HTML.
