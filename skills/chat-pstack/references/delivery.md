# Delivery

Keep preparing, publishing and merging distinct. Use the repository's own policies. Confirm target owner, repository, branch and scope before external actions. If remote access is unavailable, provide a local readiness assessment or draft and identify unknown remote status.

## Opening a PR

Where project conventions permit, use a type(scope) prefix and a short action. Keep the briefing under 40 lines. Cover why, changes, scope, tradeoffs, affected callers and verification in that order. Skip empty sections. Opening a PR alone does not start monitoring.

Inspect the complete base-to-head diff and commit order. Check for unrelated changes, private data and generated noise. Use a concise title consistent with project conventions. Draft a body covering user impact, approach, verification, residual risk and rollback. For stacked work identify the parent and review order. When authorized to open, check for an existing PR first and verify the returned URL and base.

## Babysit

Choose the requested scope. Use check for one read-only pass, threads-only for feedback, or drive for repeated work toward readiness. Check conflicts first, then feedback, then CI. Report stale bases and conflicts without rewriting or retargeting branches.

Inspect required checks, unresolved feedback, conflicts and approvals for the current revision. Read the earliest meaningful failure. Distinguish a reproducible failure from an infrastructure retry using logs. Address valid feedback, rerun relevant tests and refresh remote status. Avoid repeated blind retries. Report remaining blockers and leave merging to a separate authorized step.

## Shipping

Record the exact head and base. Require current checks, reviews and mergeability per project policy. Recheck the integrated behavior. In a stack, land only the verified contiguous prefix from the bottom when authorized. After each merge verify the target and refresh the next diff, base and checks. Stop at the first gap. Never bypass protections or treat a queued merge as complete.

## Autopilot-stack

Group changes by dependencies. Start independent branches at the common base and stack only actual dependents. Track parent, head, verification and PR link for each. After a parent changes, inspect every affected child diff and repeat impacted checks. Leave the verified set for human review without merging.

## Autopilot-full

Use the same dependency map. Carry each authorized change through review and shipping. Reassess any changed revision and pause affected descendants on failure. Continue independent branches where possible. Summarize merged, pending, blocked and unverified items separately.
