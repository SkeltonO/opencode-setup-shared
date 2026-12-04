---
name: memory-leaks
description: "Use when investigating growing memory or OOM crashes — browser DevTools heap snapshots, Node --inspect and heapdumps, Python tracemalloc/memray, JVM heap dumps, reading retainer paths, common leak patterns (listeners, caches, closures, timers), and confirming fixes with soak tests."
license: MIT
---

# Memory Leaks

## When to Use This Skill
- RSS/heap grows steadily and never returns to baseline
- `JavaScript heap out of memory` / OOMKilled pods
- A single-page app slows down after long sessions

## Confirm it's a leak
- Plot memory over time under steady load; leaks look like a ramp after GC, not a sawtooth.
- Force GC (DevTools trash icon, `node --expose-gc` + `gc()`) and see if memory drops.
- Rule out expected growth (caches warming, bigger workload).

## Three-snapshot technique
1. Warm up, take snapshot A.
2. Repeat the suspect action N times, take snapshot B.
3. Repeat again, take snapshot C.
4. Compare B→C: objects whose count grows by ~N each round are leaking.
5. Inspect **retainers** — the chain from GC root keeping them alive is the bug.

## Tools
| Runtime | Tooling |
|---------|---------|
| Browser | DevTools Memory: heap snapshot, allocation timeline; Performance monitor |
| Node | `node --inspect` + Chrome DevTools; `v8.writeHeapSnapshot()`; `--heapsnapshot-near-heap-limit=2`; clinic.js |
| Python | `tracemalloc` snapshots compare, `memray`, `objgraph` |
| JVM | `jcmd <pid> GC.heap_dump`, Eclipse MAT, JFR |

## Common leak patterns
- **Event listeners / subscriptions** never removed (`addEventListener`, emitters, observables). Clean up in `useEffect` return / `onDestroy`.
- **Unbounded caches and maps** keyed by request/user. Use LRU with max size or `WeakMap`.
- **Timers** (`setInterval`) holding closures over large objects.
- **Closures** capturing large scopes that outlive their purpose.
- **Detached DOM nodes** referenced from JS.
- **Global arrays** used as logs or queues.
- **Promises never settling**, keeping their contexts alive.
- **Native resources** (DB connections, file handles, streams) not closed.

```js
useEffect(() => {
  const onResize = () => setW(window.innerWidth);
  window.addEventListener('resize', onResize);
  return () => window.removeEventListener('resize', onResize);
}, []);
```

## Verify the fix
- Repeat the snapshot comparison; growth should be gone.
- Run a soak test (hours) and watch memory flatten.
- Add a memory metric alert to catch regressions.

## Rules
- Set container memory limits and runtime limits consistently (`--max-old-space-size` below the container limit).
- Don't "fix" leaks with periodic restarts except as a temporary mitigation.
