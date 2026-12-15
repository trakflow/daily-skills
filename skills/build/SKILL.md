---
name: build
description: "Implement and verify a feature, ticket or agreed change. Implement a whole specification when asked. Requests only to compile an existing project or explain a plan fall outside this skill."
---

# BUILD

## Set the scope

Identify the outcome and how to verify it. A ticket limits the work even if it belongs to a larger specification. A clear request is enough to begin without a formal plan, tracker or team.

For a whole specification, map the prerequisites. Deliver the work in small steps you can verify. Continue independent tasks when another task is blocked.

## Choose an approach

Trace the affected behaviour and who relies on it. If the request changes a basic assumption, consider what you would have built had you known it from the start. Compare that design with a smaller extension. Use the same constraints and include migration costs.

Follow project conventions. If an unresolved product decision would change the outcome, ask the person responsible.

## Build and check

Work on one observable behaviour at a time. Demonstrate the failure at the agreed interface. Make the smallest useful change and repeat the check. Consider retries, errors and other callers.

Update any examples or instructions the change makes inaccurate. Keep closely related changes under one owner. Work directly on a single, bounded change. When teamwork is requested and available, split independent work by ownership and give each worker a completion check. Have one coordinator integrate the results in dependency order and verify the combined change.

## Finish

Exercise the combined result through its actual interface. Compare the changes with the request. Correct confirmed defects within scope.

If you can only inspect supplied code, provide the proposed change and a concrete check. Say what you proposed, applied and tested. Report the evidence and remaining gaps. Respect standing permission to commit, merge or publish without asking again. Check the intended destination, current state and required checks first. A narrower instruction for this task takes priority. Treat deployment and tracker changes as separate actions requiring their own authority. Report what actually landed and what remains pending.
