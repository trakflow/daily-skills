---
name: team
description: "Coordinate people or agents working on different parts of a review or implementation. Divide the work, combine results and check for gaps."
---

# TEAM

## Assign the work

Define the shared outcome and starting point. Resolve choices that affect several assignments first. For each assignment, name the owner, scope, prerequisites and completion check. Supply only the context, sources and constraints that person needs.

Respect the host’s rules for delegation. If separate workers are unavailable, work through the assignments in sequence. Say who did the work and track coverage explicitly.

## Review for coverage

Keep investigations read-only. Record what each reviewer examined, what they found and what they missed. Resolve conflicting reports against the original evidence. Combine duplicate findings and repeat the checks that determine the conclusion.

## Implement on request

Give each contributor a separate area to change. Assign one owner to each shared resource and one coordinator to integrate and publish. Define what each prerequisite must deliver. Start independent work while dependencies are pending.

Have each contributor return the exact change, checks, remaining risks and any side effects. If a worker stops or times out, inspect saved changes and completed operations before retrying. Confirm the old worker has stopped before reassigning its scope. Preserve completed work and retry only the missing part.

Have the coordinator combine changes one at a time in dependency order. Recheck the current target before each integration. Independent contributions may have started from the same earlier version. Check their common starting point and the changes on each side. Compare like identifiers, such as full commit IDs, when verifying versions. Verify each contribution and rerun the acceptance scenario against the combined result before publishing within the agreed scope.

If a contributor substituted a dependency, identify which checks used the substitute. Confirm that no temporary replacement entered the delivered change. Repeat those checks with the real dependency before marking the integration complete.

## Report

Summarise the outcome and supporting evidence. Identify any areas without an owner, missing checks and work still needed to combine the changes.
