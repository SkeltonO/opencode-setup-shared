---
name: bundle-optimization
description: "Use when reducing frontend bundle size or JS load cost — bundle analysis (rollup-plugin-visualizer, webpack-bundle-analyzer, source-map-explorer), code splitting, dynamic import, tree-shaking failures, heavy dependency replacement, modern build targets, and size budgets in CI."
license: MIT
---

# Bundle Optimization

## When to Use This Skill
- Lighthouse flags "Reduce unused JavaScript" or high TBT/INP
- Initial bundle over ~200 KB compressed for a content page
- A dependency upgrade bloated the build

## Measure first
```bash
# Vite
npx vite-bundle-visualizer
# webpack
npx webpack --profile --json > stats.json && npx webpack-bundle-analyzer stats.json
# any build with source maps
npx source-map-explorer 'dist/assets/*.js'
```
Look at: largest modules, duplicated packages, code in the entry chunk that's only used on one route.

## Split
```tsx
const Editor = lazy(() => import('./Editor'));      // component-level
const routes = [{ path: '/admin', lazy: () => import('./routes/admin') }];  // route-level

button.addEventListener('click', async () => {
  const { exportPdf } = await import('./export-pdf');   // on interaction
  exportPdf(doc);
});
```
- Split by route first, then heavy widgets (editors, charts, maps).
- Prefetch likely next chunks on hover/idle.

## Tree shaking
- Use ESM packages; CommonJS often isn't shaken.
- Import specific entry points: `import debounce from 'lodash-es/debounce'`.
- Mark packages `"sideEffects": false` (or list files with side effects).
- Barrel files (`index.ts` re-exporting everything) can defeat shaking in dev tools and some bundlers — import directly in hot paths.

## Dependency diet
| Heavy | Lighter option |
|-------|----------------|
| moment | date-fns, dayjs, `Intl` |
| lodash (full) | lodash-es per-function, native methods |
| axios (for simple GETs) | `fetch` |
| big icon packs | per-icon imports or SVG sprites |
| full chart libs on every page | lazy load on the chart route |

Check cost before adding: bundlephobia / pkg-size.

## Build settings
- Target modern browsers (`build.target: 'es2022'`) to drop polyfills; serve legacy bundles only if analytics justify it.
- Minify, enable Brotli at the CDN.
- Ensure production mode (`NODE_ENV=production`) so dev-only code is dropped.

## Budgets
- `size-limit` or bundler `performance.maxEntrypointSize` in CI.
- Fail PRs that grow the entry chunk beyond the budget.

## Rules
- Measure compressed size, and measure on a mid-range phone.
- Server-render or ship HTML for content; hydrate only interactive islands.
- Don't lazy load what's needed for the first paint — that adds a waterfall.
