---
name: review
description: "Review a change or assess a reviewer’s finding against the available code and tests. Check requirements, project standards, coverage gaps and evidence of regressions. Fix only on request."
---

# REVIEW

## Establish what changed

Compare the relevant versions or inspect the supplied change. Include uncommitted edits when reviewing work in progress. If you have only one version, report visible issues and explain what you cannot compare.

## Check three questions separately

- **Requirements.** What is missing, incorrect or outside the request? Cite the brief. Identify anything you cannot assess from it.
- **Standards.** Which documented rules apply? Cite the rule for each violation. Label optional suggestions clearly.
- **Regressions.** What could break for a caller or user? Check stored data, timing and repeated actions where relevant. Try to reproduce the most consequential plausible failure.

## Report the findings

Lead with confirmed problems in order of impact. For each, identify the location, trigger, expected behaviour and actual result. Cite a reproducing check or trace the code path that establishes the result. State which form of evidence you used and suggest a specific correction.

A missing test establishes a coverage gap. A possible failure belongs under risks until evidence confirms it. Check a worker’s finding against the original change before accepting it.

Separate new defects from existing ones. Combine duplicate findings without losing the affected criteria. List unresolved risks separately with the check that would settle each one. If you find no defect, describe what you checked and what remains untested.

Keep a review read-only unless the user asks for fixes. In that case, correct confirmed issues within scope. Repeat the checks and inspect the revised changes. Distinguish resolved issues from remaining work.
