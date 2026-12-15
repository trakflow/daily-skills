---
name: refactor
description: "Simplify or reorganise working code while preserving observable behaviour. Use for local clean-up or an agreed structural change."
---

# REFACTOR

## Define what must stay the same

Name the complexity you want to remove. Identify who relies on the current behaviour and what they expect. If several changes are possible, explain how their scope differs.

Before removing a layer, check whether that would simplify the system or pass the complexity to every caller.

## Establish a baseline

Use passing tests through the real interface, recorded results or a repeatable comparison. Include relevant errors, ordering and side effects. Where coverage is weak, add a test that captures current behaviour.

If you cannot establish a baseline, propose the change and comparison cases. Leave equivalence unverified.

## Change one thing at a time

Remove proven duplication before adding structure. Check indirect references and external consumers as well as direct callers. A breaking change needs a separate migration decision.

Compare the same inputs after each step. Keep expectations fixed for behaviour that must stay the same. Investigate any difference before continuing. Record existing defects separately.

Reconsider the change if it merely moves complexity or makes an important case harder to understand.

## Report

Explain how responsibilities changed and what became simpler for callers or maintainers. Show the comparison results and identify any untested paths.
