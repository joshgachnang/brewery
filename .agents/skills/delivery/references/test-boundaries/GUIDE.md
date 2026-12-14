<!-- GENERATED copy of skills/test-boundaries/SKILL.md. Do not edit here. -->

> Bundled copy of the `test-boundaries` skill. Its skill directory (`<skill-dir>`, "this
> skill's folder") is the folder holding this guide, `references/test-boundaries/` inside
> the bundle, so `scripts/`, `references/`, `examples/`, and `agents/` paths resolve from here.

# Write tests around failure modes

Read the project's test conventions. For each changed behavior, record the actor, initial state, action, observable result, plausible defect and cheapest layer that can actually detect it. Include permission denial and failure recovery where relevant. For a bug, reproduce it on the parent revision first.

| Example risk in a rename flow | Smallest useful proof |
| --- | --- |
| A late automatic title overwrites a manual edit | Drive the state transition with both event orders, duplicate events and stale versions |
| A disabled Save still submits | Render the real component with its providers, type, submit and inspect the request and visible error |
| A second account can write or a stale revision wins | Send authenticated requests through the actual router against private storage and read back as both actors |
| Hovering the menu closes it before the click | Use a real pointer in a browser with enough surrounding rows to reproduce scrolling |
| A rename disappears after reconnect | Commit, disconnect, reconnect or reload and check a fresh reader |

Keep a real journey across the seams. Mock only the remote boundary that would make the test uncontrolled. Feed its captured or schema-validated responses through production parsing. A component that replaces the subject with a test double cannot prove its behavior.

## Convert an existing suite

1. Map old test IDs to their assertions and replacement IDs. Keep unique navigation, focus, layout, touch, upload, sign-in, serialization and cross-process coverage where those mechanisms matter.
2. Seed prerequisites through fixtures outside the action being tested. For pagination use a full page plus one distinct record and assert the boundary, order and absence of duplicates. Keep load and virtualization cases at realistic size.
3. Wait on a visible result or a specific completed operation. Prefer accessible locators or stable IDs. An intercepted click deserves a trace and a layout investigation. Forced clicks and sleeps can conceal the defect.
4. In a disposable checkout, replay the bug or temporarily break the relevant production branch. Confirm the replacement fails for that reason, undo the fault and rerun the new and retained tests with retries off. Preserve the expensive check if the replacement stays green.
5. Compare setup, execution, first-attempt failures and outcome coverage. Include the assertion map, proof and commands in the change. A faster suite with an untested failure mode is incomplete.
