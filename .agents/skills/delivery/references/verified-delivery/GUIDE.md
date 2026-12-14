<!-- GENERATED copy of skills/verified-delivery/SKILL.md. Do not edit here. -->

> Bundled copy of the `verified-delivery` skill. Its skill directory (`<skill-dir>`, "this
> skill's folder") is the folder holding this guide, `references/verified-delivery/` inside
> the bundle, so `scripts/`, `references/`, `examples/`, and `agents/` paths resolve from here.

# Promote a verified revision

Map the current authority for merge, build, publication, promotion and rollback. Check environment policy and approvals before mutations. Separate untrusted PR execution from privileged publishing. A workflow file on an untrusted branch must not grant deployment authority.

## Define the transition rules

1. Keep required PR checks and high-risk contracts. Introduce affected checks in shadow mode. Move expensive coverage after merge only when a mandatory full gate blocks deployment and the team accepts the cost of a red default branch.
2. Verify the immutable merged revision in a clean environment. Compare the candidate with the last verified release baseline for each target. Include changes from failed, skipped and superseded commits. Missing ancestry requires a broad check. Never advance a baseline after a partial failure.
3. Serialize promotion per environment. Coalesce unstarted redundant work only if the successor covers the same targets and every intervening change. Recheck revision and ordering immediately before publishing. Prevent an older completion from displacing a newer deployment.
4. Build once for compatible environments. Record source, inputs, digest, provenance and rollback artifact. Verify the digest on promotion. Inject runtime configuration separately. Bind approval to the actual candidate. If staging or the branch moved, revalidate before proceeding.
5. Compute expected publisher jobs from the trusted plan. Require each expected child to succeed, reject missing, cancelled or unexpected publication and allow skips only where explicitly planned. A successful parent can wrap a skipped publisher.
6. Confirm actual live version, instance health, external behavior, background workers and queue progress. Inspect partial switch and drain failures. Retain the old artifact and manifest. Check migration compatibility before rollback. Rehearse a bad health check, interrupted switch and rollback in staging.

## Bound automatic repair

Keep the last healthy version serving. Deduplicate failures by revision, job and signature. Check whether a newer verified candidate supersedes the failure. Preserve first-attempt evidence. Retry only classified transient, idempotent work within a configured limit. Reconcile external receipts before retrying side effects.

Route reproducible code failures to a limited repair branch with a regression test and normal review. Never let repair relax checks, change approval policy, acquire publisher credentials or mark itself verified. Stop on repeated failures, ambiguous publication, access problems or exhausted budget and report the owner, last good revision, logs and next safe action.

Test the rules with missing statuses, partial publish, two rapid merges, stale completion, duplicate webhook and a failed repair. Report gate time, publication time and time to healthy service separately.
