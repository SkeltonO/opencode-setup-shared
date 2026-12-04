---
name: dependency-upgrades
description: "Use when updating project dependencies — inventory (npm outdated, pip list --outdated, cargo outdated, go list -u), risk triage, reading changelogs and migration guides, one-major-at-a-time upgrades, codemods, lockfile hygiene, Renovate/Dependabot grouping and automerge rules, peer dependency conflicts, testing, and rollback."
license: MIT
---

# Dependency Upgrades

## When to Use This Skill
- A backlog of outdated packages or security advisories
- Major upgrades (framework, runtime, ORM, build tool)
- Setting up automated update PRs

## Inventory and triage
```bash
npm outdated            # or pnpm outdated / yarn outdated
pip list --outdated     # or uv pip list --outdated
cargo outdated
go list -u -m all
npm audit / pip-audit / osv-scanner .
```
Prioritise: security fixes → runtime/framework EOL → majors blocking other upgrades → everything else.

## Strategy
- **Patch/minor**: batch, rely on tests, automerge when CI passes (for well-behaved packages).
- **Major**: one at a time, in its own branch/PR.
- Upgrade in dependency order: runtime (Node/Python) → framework → libraries that depend on it.
- For very old versions, step through majors (v3 → v4 → v5) following each migration guide.

## Major upgrade workflow
1. Read the changelog/migration guide fully; list breaking changes that affect you (search usage with grep).
2. Run official codemods (`npx @next/codemod`, `npx @tailwindcss/upgrade`, `ruff --fix`, etc.).
3. Upgrade, fix compile/type errors, then test failures.
4. Fix deprecation warnings now — they're next major's breaking changes.
5. Test beyond unit tests: build output, E2E smoke tests, performance-sensitive paths.
6. Deploy to staging, then production with monitoring; keep the rollback ready.

## Lockfiles
- Commit lockfiles; install with frozen mode in CI (`npm ci`, `pnpm install --frozen-lockfile`, `uv sync --locked`).
- Don't delete and regenerate the lockfile to "fix" things — it silently upgrades everything.
- Resolve peer conflicts properly instead of `--force`/`--legacy-peer-deps` long term; use `overrides`/`resolutions` only with a comment explaining why.

## Automation (Renovate example)
```json
{
  "extends": ["config:recommended"],
  "schedule": ["before 6am on monday"],
  "packageRules": [
    { "matchUpdateTypes": ["minor", "patch"], "matchCurrentVersion": "!/^0/", "automerge": true },
    { "matchPackageNames": ["/^@aws-sdk\//"], "groupName": "aws sdk" },
    { "matchUpdateTypes": ["major"], "dependencyDashboardApproval": true }
  ],
  "minimumReleaseAge": "3 days"
}
```
A short minimum release age avoids picking up compromised or broken releases immediately.

## Rules
- Small, frequent upgrades are cheaper than rare big-bang ones.
- One upgrade concern per PR; note breaking changes in the PR description.
- Remove unused dependencies instead of upgrading them.
