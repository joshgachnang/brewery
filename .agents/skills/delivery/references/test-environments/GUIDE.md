<!-- GENERATED copy of skills/test-environments/SKILL.md. Do not edit here. -->

> Bundled copy of the `test-environments` skill. Its skill directory (`<skill-dir>`, "this
> skill's folder") is the folder holding this guide, `references/test-environments/` inside
> the bundle, so `scripts/`, `references/`, `examples/`, and `agents/` paths resolve from here.

# Own the environment of each test

Trace a cheap assertion through the actual runner, workspace config, global preload, fixtures and teardown. Record which imports open connections or load the app. Split setup by capability. Verify a pure suite runs without credentials, network, browser binaries or a database daemon. Enforce the boundary through transitive imports, including barrel exports and global setup.

## Diagnose state leaks

Reproduce a failing test alone, after the suspected predecessor, in reverse order and concurrently. Bisect the preceding files with the same runner and seed. Check viewport, locale, timers, module mocks, subscriptions, storage, ports and shared records. Save and restore original property descriptors in failure-safe teardown. Set a test's own width if its assertions depend on a breakpoint. Isolate process-wide mutations in a separate runner when cleanup cannot undo them. Run the original order again.

## Bound persistence cost

- Give every invocation and shard a unique temporary namespace and owned lifecycle. Prove the target is disposable before any destructive operation. Refuse application connection strings for resets. Keep transaction, constraint, change stream, competing writer and recovery cases on a compatible engine. Fail required setup visibly.
- Measure engine readiness, schema creation, fixture writes, app boot and cleanup independently. Start the engine once per owned group when isolation permits. A transaction rollback cannot isolate another connection or an asynchronous worker. Test concurrent copies and interrupted teardown.
- Compare empty boot, a supported immutable template cloned privately and grouped index creation overlapping application import. Time through first useful query, including file reopen and replication. Reject optimizations that change durability or conceal missing migrations.
- If reusing an index plan, cache only validated ordinary definitions from trusted clean startup before test writes. Preserve key order. Exclude special collections and custom options from prefetch. Keep the cache private, bounded and atomically replaced. Key by dirty schema and migration inputs, dependencies and engine version. On mismatch or corruption use normal startup.
- Keep normal migration, index creation and readiness checks. Compare the entire cold and warm catalogs including uniqueness, expiration, filtering and collation. Run a deliberate duplicate write and migration failure. Keep an explicit cold mode for bootstrap tests. Never share writable data, sessions or credentials.

Report median cold and warm time, sample sizes, peak memory, cleanup evidence and the tests that still exercise the real dependency.
