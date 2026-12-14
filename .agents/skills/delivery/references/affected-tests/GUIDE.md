<!-- GENERATED copy of skills/affected-tests/SKILL.md. Do not edit here. -->

> Bundled copy of the `affected-tests` skill. Its skill directory (`<skill-dir>`, "this
> skill's folder") is the folder holding this guide, `references/affected-tests/` inside
> the bundle, so `scripts/`, `references/`, `examples/`, and `agents/` paths resolve from here.

# Select checks conservatively

Inventory tracked tests using runner-native collection per project, including independent package roots, host checks, generated clients and browser variants. Require an owner for every suite. Store stable identities including project, file, parameter and case. Detect duplicate IDs and unexpected empty collection.

1. Diff against the real target merge base. Include staged, unstaged and untracked edits locally, both names of moves and deleted paths. Fetch missing history or widen to full. Pass paths as data through argument arrays.
2. Walk reverse dependencies. Declare edges for global setup, shared schemas, runtime registration, file reads, dynamic imports, spawned commands, generators, migrations, config and dependency locks. For unknown ownership or unresolved edges expand to all potentially affected suites. Allow narrow docs-only handling only for proven inert paths.
3. Emit one machine-readable plan for local and CI use with suite, reason, directory, argv, expected IDs and fallback reason. Collect before allocating heavy services. Distinguish intentional no work from selection or setup failure. Provide an explicit full mode.
4. Test cases for a leaf, shared interface, preload, lockfile, move, deletion, new package, unknown path, shallow clone and mixed edits. Replay a known regression. Run the candidate alongside the complete suite until evidence supports narrowing. Keep a full pre-release check and compare future misses continuously.
5. Reuse deterministic local results only for identical sources, dirty inputs, toolchain, platform, dependencies, base, arguments and relevant configuration. Reject missing provenance or untrusted producers. Repeat browser, external-state and release checks independently.

## Replay observed failures

From this skill directory run `python3 scripts/audit.py < runs.json`. Each row represents one matched revision and environment. Use opaque stable test IDs. Supply actual first-attempt executions, excluding skips. Include failures even when a retry passed. Exclude incomplete reference runs and count those separately.

```json
[{"revision":"abc","environment":"linux","full":["api","web"],"selected":["api"],"failed":["web"]}]
```

Exit 1 lists missed failures and blocks narrowing. Exit 2 means insufficient evidence or malformed input. Exit 0 means every observed failure in this sample was selected. It cannot prove future safety. Investigate divergent environments and compare full and selected results separately for order-dependent failures.
