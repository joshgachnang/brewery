<!-- GENERATED copy of skills/mobile-release-routing/SKILL.md. Do not edit here. -->

> Bundled copy of the `mobile-release-routing` skill. Its skill directory (`<skill-dir>`, "this
> skill's folder") is the folder holding this guide, `references/mobile-release-routing/` inside
> the bundle, so `scripts/`, `references/`, `examples/`, and `agents/` paths resolve from here.

# Route compatible mobile releases

Find the platform, channel, runtime compatibility policy, build profile and store constraints. Confirm the update is eligible under those rules. Compare against a trusted receipt for an accepted binary available to the intended audience. A repository hash by itself cannot prove that anyone can run the update.

| Evidence | Action |
| --- | --- |
| No relevant changes since the target baseline | Skip publication and verify the planned skip |
| Eligible update, matching runtime and all native inputs | Publish the compatible update and confirm its channel and receipt |
| Known native mismatch, missing trusted baseline or explicit binary request | Route to a native build and validate acceptance |
| Fingerprint computation failed, conflicting receipts or unknown publication result | Block, reconcile and preserve the last good receipt |

Use the framework's fingerprint in the actual build context. Check what it excludes. Supplement it with a deterministic digest of relevant native files, config plugins, dependency resolutions, build profiles, native permissions and build-time switches. Include changed, added and deleted inputs. Never store secrets in receipts. Distinguish intentional absence of a baseline from an unreadable store.

Prove the decision with a JS-only edit, a native dependency, a plugin change, a build setting the primary fingerprint misses, missing receipt, tool failure and an explicit native release. Check each platform independently. Do not send incompatible updates to old binaries during rollout.

Require the actual selected publisher to complete and record its artifact identity. Update the baseline only after verified acceptance. Isolate receipt-only writes from publication triggers without suppressing mixed changes. Test a failed upload, duplicate event and stale writer. Check a real device or compatible installed build when available, and report when only routing was tested.
