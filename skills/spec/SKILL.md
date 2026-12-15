---
name: spec
description: "Write or update a feature specification, define requirements or turn agreed decisions into a product requirements document (PRD). Include testable acceptance criteria."
---

# SPEC

Start with the outcome in the latest brief. Use earlier decisions and project terms when they concern that outcome. Derive a title even if the feature has no name or implementation yet. Treat behaviour described in a drafting request as requirements to document.

Draft the agreed scope now. Put assumptions, proposals and unanswered questions in separate sections as needed. Only settled requirements get acceptance criteria. If the empty result is undecided, specify the populated case and leave the empty case open. Ask only about decisions that materially affect the outcome and cannot wait.

## Describe the change

For a small feature, state the problem, desired result, acceptance examples and exclusions. For a larger change, include affected users, key scenarios, failure cases and measurable constraints.

Record agreed technical choices and their reasons. If a new requirement changes an assumption, consider what you would design with that requirement known from the start. Compare it with extending the current design. Keep proposed alternatives distinct from decisions.

## Make each requirement testable

Give each independently testable criterion a stable ID. State the starting conditions, action and observable result. Describe the evidence a reviewer can check.

For example, to test “export every match”, use more matches than fit on one page. Compare the downloaded records with the full set of expected matches.

When revising the specification, keep IDs for unchanged criteria. Mark the ones that later decisions supersede.

## Finish

Show what can proceed and what remains undecided. Return the specification here or in the requested document. Publish only on request. Leave implementation planning, ticket creation and execution for separate requests.
