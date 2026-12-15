---
name: prove
description: "Verify a result through the actual user or consumer interface. Check what happens when documentation, examples and observed behaviour disagree. Set up or maintain repeatable checks on request."
---

# PROVE

## Check the outcome

Turn each claim into an action with a visible result that would count as a pass. During delivery, cover the affected behaviours and likely regressions. Run the full set when requested or required by the project.

Use the request and the product’s entry points if there is no test plan. Reuse evidence only if it covers the same change, environment and outcome.

Choose the smallest check that reaches the actual interface. Confirm the version, environment, account and starting state. Use isolated data. Avoid external effects outside the request.

- **Command line.** Run the documented commands through the actual input and output streams. Check stdout, stderr and exit status separately. Where relevant, distinguish a missing input, a zero-byte stream and a valid empty collection. For large output compare all records, including the last one.
- **Export.** Inspect the downloaded records. A success message cannot establish their contents.
- **Repair.** Replay the original failure.
- **Refactor.** Compare the results for the same inputs before and after the change.

If you lack access, inspect any available evidence. Explain what a substitute cannot establish. Give the exact check still needed. Never count a proposed check as a pass.

## Report and clean up

Mark each outcome as passed, failed, blocked or unchecked. Limit each conclusion to the conditions you actually checked. Name any missing prerequisite. Distinguish a broken check from a product defect.

Record the initial state, action, result and relevant side effects. Link to or summarise the evidence after removing sensitive details. Even after failure, clean up only processes and data you created. Confirm the evidence remains accessible.

## Set up a check on request

Reuse existing tools and records. A repeatable manual procedure is enough when automation is unavailable.

Document how to start cleanly, isolate concurrent runs and recognise readiness. A process can respond before its data is ready. Include the entry point, controls, representative action, expected result, evidence location and clean-up steps.

Try the procedure from a clean start when possible. Report any steps you could not verify.

## Maintain a check on request

Compare documented coverage with current entry points. For each path, check the access, data, actions, expected effects and clean-up steps. Run each reachable path in scope. Record where and why others were blocked.

After a surprising result, restore a known state and recheck readiness before retrying. Correct only the verification instructions or helpers in scope. Repeat corrected checks. Report product defects separately. Verification alone does not authorise product changes.
