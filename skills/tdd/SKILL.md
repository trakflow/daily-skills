---
name: tdd
description: "Write a test first, develop one behaviour at a time or check whether a test catches incorrect results while allowing internal changes."
---

# TDD

Before implementing the first behaviour, write or select one test and see it fail for the intended reason. Repeat that order for each new behaviour. If implementation already came first, describe the tests as checks of existing code. Do not undo working code to recreate a test-first history.

## Choose what to observe

Use a public interface where a caller can see the result. Reuse the boundary agreed in the project or plan. If it is new, unclear or changing, explain what the check covers and misses. Confirm the choice.

Work out the expected result independently of the implementation. When you change an expected value, show how the requirement leads to the corrected value.

## Red

Start with one small test for a specific behaviour. Use an existing test if it expresses the requirement.

1. Check that the program exists and can run. If the entry point is missing, create a minimal runnable skeleton within the allowed scope. Leave the behaviour unimplemented.
2. Run the test against that working entry point. Inspect the failure, including any child process error. A missing file, failed import or broken fixture is a setup failure. Repair the setup and run the test again before implementing the behaviour.
3. Establish red with the actual and expected values for the requested behaviour. For example, a command that starts and returns the wrong output exercises the output check. A command that never starts cannot demonstrate that failure.

If the test already passes, find out why. Check that it exercises the intended behaviour. If the product already meets the requirement, leave it alone. Keep valid expectations intact. To check the test itself, try a deliberately incorrect result in isolation.

## Green

For a requested product change, make the smallest change that corrects the observed failure. Run the new test and relevant existing checks. Repeat for the next behaviour. Reserve structural changes for a separate review.

## Check the test

Would a wrong value, missing effect or duplicate make it fail? A count alone can hide a missing record replaced by a duplicate. Would the test still pass after an internal rewrite that preserved behaviour?

Base test doubles for external systems on verified contracts or recordings. Check call order only when callers rely on it.

## Report the evidence

Report the observed mismatch at the working interface and the passing result for the same check. If the only failure was setup, state that the behavioural red step is unverified. Never label that run red.

If no lasting test reaches the fault, use the closest repeatable comparison and explain the gap. If you cannot run the test, provide its inputs and predicted failure. Leave the result unverified.
