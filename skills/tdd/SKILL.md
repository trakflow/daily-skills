---
name: tdd
description: "Write a test first, develop one behaviour at a time or check whether a test catches incorrect results while allowing internal changes."
---

# TDD

## Choose what to observe

Use a public interface where a caller can see the result. Reuse the boundary agreed in the project or plan. If it is new, unclear or changing, explain what the check covers and misses. Confirm the choice.

Work out the expected result independently of the implementation.

## Red

Write one small test for a specific behaviour. Run it. Confirm that the expected mismatch caused the failure. Resolve setup errors before changing the product.

If the test already passes, find out why. Check that it exercises the intended behaviour. If the product already meets the requirement, leave it alone. Keep valid expectations intact. To check the test itself, try a deliberately incorrect result in isolation.

## Green

For a requested product change, make the smallest change that corrects the observed failure. Run the new test and relevant existing checks. Repeat for the next behaviour. Reserve structural changes for a separate review.

## Check the test

Would a wrong value, missing effect or duplicate make it fail? A count alone can hide a missing record replaced by a duplicate. Would the test still pass after an internal rewrite that preserved behaviour?

Base test doubles for external systems on verified contracts or recordings. Check call order only when callers rely on it.

If no lasting test reaches the fault, use the closest repeatable comparison and explain the gap. If you cannot run the test, provide its inputs and predicted failure. Leave the result unverified.
