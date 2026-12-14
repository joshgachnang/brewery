---
name: delivery
description: "Use when improving engineering workflows across repositories. Covers test design and isolation, incremental builds, agent browser verification, affected-test selection, CI performance reviews, gated deployments, automated repair and mobile release routing."
---

<!-- GENERATED from bundles.json by .github/scripts/bundles.py. Do not edit here. -->

# Terreno delivery bundle

Choose test layers, isolate fixtures, speed up builds and browser checks, audit test selection, tune CI and verify releases.

This skill bundles 8 Terreno skills into one install. Each member is a
complete guide under `references/<skill>/GUIDE.md`, with its own references, scripts, and
agents beside it.

## How to use this bundle

1. Match the request to one row in the table below.
2. Read that guide in full before acting. Resolve the guide's relative links
   (`references/...`, `scripts/...`, `agents/...`) from the guide's own folder.
3. When a guide tells you to invoke or load another skill by name:
   - installed as its own skill: invoke it as usual;
   - listed in the table below: read its guide here and follow it instead;
   - neither: say which skill is missing and offer
     `npx skills add TerrenoLabs/terreno-skills --skill <name>`.

## Guides

| Skill | Guide | Read when |
| --- | --- | --- |
| `test-boundaries` | [references/test-boundaries/GUIDE.md](references/test-boundaries/GUIDE.md) | Choose test layers for a feature or replace expensive end-to-end permutations with component and contract checks while retaining browser and persistence guarantees. |
| `test-environments` | [references/test-environments/GUIDE.md](references/test-environments/GUIDE.md) | Isolate unit, component and database suites, reduce fixture and index startup cost, or investigate failures that depend on suite order or parallel agents. |
| `incremental-builds` | [references/incremental-builds/GUIDE.md](references/incremental-builds/GUIDE.md) | Speed up builds, type checks and bundlers by profiling invalidation, separating package boundaries and proving cache correctness across clean and incremental builds. |
| `agent-verification` | [references/agent-verification/GUIDE.md](references/agent-verification/GUIDE.md) | Design or run a fast local edit and verify loop with real browsers, warm services, diagnostics and bounded resource use across concurrent worktrees. |
| `affected-tests` | [references/affected-tests/GUIDE.md](references/affected-tests/GUIDE.md) | Build, validate or audit changed-file test selection and local evidence reuse in a monorepo. Includes a shadow-run failure audit. |
| `ci-performance` | [references/ci-performance/GUIDE.md](references/ci-performance/GUIDE.md) | Review CI and development latency, tune sharding and runner capacity, or design scheduled performance recommendations from workflow and resource history. |
| `verified-delivery` | [references/verified-delivery/GUIDE.md](references/verified-delivery/GUIDE.md) | Design a fast PR gate with full post-merge verification, artifact promotion, rollback and bounded automated repair. Use for release pipeline design or rollout audits. |
| `mobile-release-routing` | [references/mobile-release-routing/GUIDE.md](references/mobile-release-routing/GUIDE.md) | Decide whether a mobile change can ship over the air or needs a new native binary. Validate fingerprint coverage, build receipts and release job routing. |

## Installing a different slice

Every member also installs alone
(`npx skills add TerrenoLabs/terreno-skills --skill test-boundaries`), and `npx skills add TerrenoLabs/terreno-skills` opens a
picker grouped by the same bundles.
