---
name: build
description: "Implement and verify a feature, ticket, full specification or specific fix. When the required behaviour is clear, correct the code or test that violates it. Skip requests just to compile a project or explain a plan."
---

# BUILD

## Start with one check

For a code change with a runnable check, make the first edit a test or an example with a known expected result. Reuse an existing check if it already captures the requirement. Run it before writing the feature logic. If the interface does not exist yet, add just enough of an entry point to run that check. Confirm the failure shows a wrong result at that interface. A missing program alone demonstrates a setup problem.

If the check already passes, confirm it exercises the requested behaviour. If it misses the requirement, strengthen the check and run it again. If the behaviour is already correct, leave the working code alone, report what you verified and continue with any remaining work.

If execution is unavailable or the user limits what may change, give the check and state what remains unverified. Do not remove working code to recreate an earlier failure.

## Set the scope

Identify the outcome and how to verify it. A ticket limits the work even if it belongs to a larger specification. A clear request is enough to begin without a formal plan, tracker or team.

For a whole specification, map the prerequisites. Deliver the work in small steps you can verify. Continue independent tasks when another task is blocked.

## Choose an approach

Trace the affected behaviour and who relies on it. If the request changes a basic assumption, consider what you would have built had you known it from the start. Compare that design with a smaller extension. Use the same constraints and include migration costs.

Follow project conventions. If an unresolved product decision would change the outcome, ask the person responsible.

## Build and check

Make the smallest useful change and repeat the same check. Work through the remaining behaviours one at a time.

If a test disagrees with the program, work out the expected result again from the requirement. Correct the side that is wrong and keep evidence for the decision. Consider retries, errors and other callers.

Update any examples or instructions the change makes inaccurate. Keep closely related changes under one owner. Respect the user’s scope and the tools available. If sharing the work, split independent changes by ownership and give each contributor a completion check. Have one coordinator integrate the results in dependency order and verify the combined change.

## Finish

Exercise the combined result through its actual interface. Compare the changes with the request. Correct confirmed defects within scope.

If you can only inspect supplied code, provide the proposed change and a concrete check. Say what you proposed, applied and tested. Report the evidence and remaining gaps. Respect standing permission to commit, merge or publish without asking again. Check the intended destination, current state and required checks first. A narrower instruction for this task takes priority. Treat deployment and tracker changes as separate actions requiring their own authority. Report what actually landed and what remains pending.
