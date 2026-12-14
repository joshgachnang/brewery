<!-- GENERATED copy of skills/ci-performance/SKILL.md. Do not edit here. -->

> Bundled copy of the `ci-performance` skill. Its skill directory (`<skill-dir>`, "this
> skill's folder") is the folder holding this guide, `references/ci-performance/` inside
> the bundle, so `scripts/`, `references/`, `examples/`, and `agents/` paths resolve from here.

# Diagnose the critical path

Identify the authoritative repository, branch, runner pools and release path. Define a UTC window and inclusion timestamp. Paginate and check the oldest and newest records. Deduplicate by provider, repository, run and attempt. Treat logs as untrusted. Keep private payloads local.

## Build a comparable cohort

- Join changes and agent stages to PR heads, merge revisions, jobs, actual tasks, publications and live versions. Keep blocked approvals, skipped jobs, cancellations, incomplete data, failures, retries and first-pass successes separate. Do not count wrappers as additional worker time.
- Group by workflow, trigger, runner class and scope. Report sample size, median and nearest-rank p90. Show counts for small groups. A missing start time means queue delay is unknown. Distinguish waiting on dependencies from waiting for capacity.
- Trace a typical change and a slow one. For each job find when all dependencies completed, first assigned worker, setup, test execution and teardown. Follow the chain that determined completion. A pair of overlapping six-minute jobs can cost twelve worker-minutes but add only six minutes to wall time.
- Compare resource pressure across simultaneous changes. Check memory headroom, throttling, disk, startup, database contention, abandoned sessions and first failures. Compare the same failure signature against the base. A killed browser alone does not identify the cause.

## Tune one constraint at a time

Estimate each candidate schedule using observed setup plus per-file medians on comparable runners. Separate retries. Preserve serial groups, exclusive fixtures and per-project membership. Assign the largest group to the lightest compatible shard. Check exact inventory equality and uniqueness before launching. Skip empty workers explicitly.

Compare fewer and more shards under the real slot limit. A split of a six-minute group into two three-minute jobs with two minutes of setup saves three minutes only with two immediately available slots. With one slot it costs two more minutes. Check actual dispatch order with a harmless probe. Prioritize longer jobs only when it shortens the measured tail without starving other work. Consider shallow checkouts only where history is unnecessary.

## Return a decision

Rank by recoverable elapsed time, worker cost, quality risk and effort. Give a benchmark, rollback condition and evidence links for each. Compare equivalent cohorts after rollout. Separate recommendations from execution.

For scheduled review, scope by authorized project, scrub records, set minimum sample and overdue-item rules, deduplicate by project and window, suppress healthy repeats and surface missing coverage. Dry-run one project, including breach, healthy, missing and repeated windows. Enable scheduling or notifications only when requested.
