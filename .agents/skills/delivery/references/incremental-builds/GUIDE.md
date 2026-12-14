<!-- GENERATED copy of skills/incremental-builds/SKILL.md. Do not edit here. -->

> Bundled copy of the `incremental-builds` skill. Its skill directory (`<skill-dir>`, "this
> skill's folder") is the folder holding this guide, `references/incremental-builds/` inside
> the bundle, so `scripts/`, `references/`, `examples/`, and `agents/` paths resolve from here.

# Reduce rebuild work

Choose a representative leaf edit, shared interface change, deletion, generated input change and clean checkout. Capture tool versions, invocation, dependency graph, elapsed time, peak memory and outputs on the same machine. Distinguish dependency installation, graph discovery, code generation, type checking, transformation and packaging.

## Choose a boundary

Trace the runtime imports from a cheap test and the build dependencies from a leaf package. Look for a barrel that imports the server, a shared configuration that starts services, or a generator that rewrites unchanged files. Remove import-time effects first. Extract a package when it has a stable contract, independent consumers and measurably different rebuild frequency. Prefer a module or separate test config if packaging only adds work.

Keep domain transitions independent of persistence and UI. Inject clocks, IDs and effect adapters. Separate type-only edges from runtime imports. Test exported entrypoints from a consumer, including a clean install and generated contracts. Check cycles, duplicate singleton dependencies and watch behavior before splitting again.

## Prove incremental correctness

1. Use the repository's pinned compiler. For TypeScript compare clean diagnostics with a second full semantic check using incremental state. Give each worktree and configuration its own build info path. Use project references only with explicit dependencies and a verified clean build order. Transpilation alone cannot prove type safety.
2. For a bundler such as Metro, time cold graph creation, first usable screen and one hot edit separately. Check the correct root, workspace resolution, file watchers, package exports and transform configuration. Verify an edit in a linked dependency reaches the running screen. Restart for changes outside the watch graph.
3. Key reusable outputs by the complete declared inputs, including lockfiles, compiler, target platform, configuration, generator inputs and relevant nonsecret flags. Isolate cache writers by trust level. Keep credential-bearing artifacts out. Fall back to a clean build after interrupted writes or inconsistencies.
4. Inject a temporary type error in a dependency used by a consumer. Confirm the warm check detects it and clears after restoration. Repeat after a rename and a config change. Compare emitted manifests and behavior to clean outputs, accounting for nondeterministic metadata.

Keep an independent clean release build. Report cold cost, warm savings, memory and the event that would trigger a clean fallback.
