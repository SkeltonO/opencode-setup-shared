---
name: load-testing
description: "Use when planning or writing load, stress, soak, or spike tests (k6 primarily; also Locust/Artillery) — scenarios, executors, thresholds, test data, environments, and interpreting latency percentiles."
license: MIT
---

# Load Testing

## When to Use This Skill
- Before a launch, migration, or traffic event
- Capacity planning or validating autoscaling
- Reproducing latency that only appears under concurrency
- Guarding SLOs with automated performance checks

## Test types
| Type | Shape | Question answered |
|------|-------|-------------------|
| Smoke | 1–5 VUs, 1 min | Does the script work? |
| Load | expected peak, 15–30 min | Do we meet SLOs at normal peak? |
| Stress | ramp past peak | Where and how does it break? |
| Spike | sudden jump | Do we recover? |
| Soak | moderate, hours | Leaks, connection exhaustion, disk growth? |

## k6 script
```js
import http from 'k6/http';
import { check, sleep } from 'k6';

export const options = {
  scenarios: {
    checkout: {
      executor: 'ramping-arrival-rate',   // open model: requests/sec, not VUs
      startRate: 10, timeUnit: '1s',
      preAllocatedVUs: 50, maxVUs: 500,
      stages: [{ target: 200, duration: '5m' }, { target: 200, duration: '15m' }],
    },
  },
  thresholds: {
    http_req_failed: ['rate<0.01'],
    'http_req_duration{name:checkout}': ['p(95)<400', 'p(99)<1000'],
  },
};

export default function () {
  const res = http.post(`${__ENV.BASE_URL}/api/checkout`, JSON.stringify({ sku: 'A1' }),
    { headers: { 'Content-Type': 'application/json' }, tags: { name: 'checkout' } });
  check(res, { 'status 200': (r) => r.status === 200 });
  sleep(1);
}
```

## Workflow
1. Define the goal: target RPS, p95/p99 latency, error budget.
2. Model real traffic: endpoint mix, think time, payload sizes, cache hit ratios.
3. Use an environment sized like production; never load-test shared prod without approval.
4. Smoke → load → stress; change one variable at a time.
5. Watch server metrics (CPU, DB connections, queue depth) alongside client metrics.
6. Record results with the commit SHA and config for comparison.

## Reading results
- Report percentiles, never averages alone.
- Prefer arrival-rate executors; closed VU loops hide latency (coordinated omission).
- Make sure the load generator isn't the bottleneck (CPU < 80%).
- Errors at high load are data — find the first resource to saturate.

## Rules
- Use unique test data so caches don't make results look better than reality.
- Tag requests so thresholds apply per endpoint.
- Never put production credentials in scripts; pass via `__ENV`.
