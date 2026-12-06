# ITSM agent instructions

Read `GEMINI.md` and `Theory/Core/ITSM_CORE_IDENTITY_BRIEFING.md` completely
before scientific work. Follow the live owning gate and master programme.
This file supplements, and never weakens, those integrity requirements.

## Research routes and handoff

Use [RESEARCH_ROUTES.md](RESEARCH_ROUTES.md) as the standing work list for
planning and resuming ITSM research. When planning new work or reaching a
verified result, update its stable route entry and append a dated log item.
Record the owning evidence, completed scope, contribution, blockers and
next action. Keep the current handoff in sync when priorities change.
Scientific acceptance and claim status remain with the live owners.

## Deferred Rule-9 review — operator decision, 25 September 2026

Follow `Theory/Core/ITSM_RULE9_DEFERRED_REVIEW_POLICY.md`. All outstanding
Rule-9 reviews are deferred. Pending review alone does not block research or
provisional reuse of locally checked results. Record scope, substantive
blockers and inherited review dependencies in the deferred-review register.
Proceed within the approved research scope without asking again for a review
panel. Scientific failures and missing required inputs still block dependent
uses; canonical promotion and publication readiness still require review.

## Standalone context optimizer — current and future ITSM work

Use `Scripts/itsm_context.py` for substantial local reads, scientific JSON
receipt summaries, and verbose command output. It is purpose-built for ITSM
and has no Relay runtime or provider dependency. See
`docs/ITSM_CONTEXT_OPTIMIZER.md` for commands and verified boundaries.

- Start with `python -B Scripts/itsm_context.py status` (use the known working
  Python interpreter if the shell alias does not resolve).
- Use `receipt` for structured checks; inspect every failure/unknown and
  retain physics/gate holds and pending Rule-9 review status. A review-only
  hold does not block provisional research under the policy above. Never
  equate check counts with closure.
- Use `read` for contiguous numbered pages. Follow `next_line` and
  `next_column` through EOF for required instruction files. Selected excerpts
  are not evidence that the rest of a document was read.
- Use `run -- executable arguments` for potentially large output. The child
  retains its original exit code. Omitted output remains in an ignored local
  artifact. Read the exact failed assertions and surrounding evidence before
  diagnosing or claiming verification. It grants no extra command authority.
- Use `rg` first to locate relevant files/text; keep searches narrow. Tiny
  diagnostic outputs and patch operations do not need wrapping. Do not
  repeatedly reload already-read unchanged documents; verify their hashes.
- Preserve all mandatory skill/governance content, equations, signs, units,
  domain restrictions, rejection tests and parent holds. Context savings do
  not justify weaker scientific review or stopping a required full read.
- If the optimizer is unavailable, report the failure and use bounded direct
  tools with the same evidence rules. Do not claim the optimizer is active.
- The optimizer cannot reduce already-sent context, change host reasoning or
  native tool schemas, or guarantee billed-token savings. Never claim it does.

Do not commit local output logs or private research context. Commit, push,
publication, model-provider dispatch and changes outside the approved scope
still require their usual authority. No autonomous runtime reconfiguration
or new paid model session is authorized by this file.

## SHA-256 provenance for changed and new files

Record SHA-256 for every new or changed file in the scoped work, including
rolling documentation such as the README, changelog, research routes, handoff
and review register. Hash new scientific artifacts on creation and pin their
inputs before using them. Verify all digests against the final file bytes and
include the changed files in a versioned checkpoint manifest before delivery.
Refresh a live digest only for an intentionally updated mutable file. Preserve
older versions in their signed trees and manifests. For sealed evidence,
including failed attempts, verify original bytes and sidecars and append a
versioned correction if needed. A verified Git signature is a separate check
and does not replace SHA-256 coverage.

## Verified signing for future Git deliveries — 1 November 2026

Operator preference: all future delivered commits must have a verified
signature, including when the operator has repository-rule bypass access.
Bypass permission does not waive this signing requirement. Use a configured
trusted signer or GitHub's authenticated signed-commit workflow; verify
GitHub reports the delivered commit signature as verified before declaring
delivery complete. Preserve exact file bytes and compare the delivered tree
with the reviewed content. Signing records provenance; it does not establish
scientific correctness or replace source hashes and review. Do not rewrite
published history to sign an older commit without explicit approval.
