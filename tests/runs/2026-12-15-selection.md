# Blind skill selection

15 December 2026 · [Previous results](2026-12-15-isolation.md) · [Descriptions, orders and choices](2026-12-15-selection.json)

Both evaluators chose the intended skill for **47 of 47 requests**. Each also handled the spelling edit without selecting a skill.

| Run | Previous | Revised |
|---|---:|---:|
| First order | 44/47 | 47/47 |
| Second order | 43/47 | 47/47 |

## What changed

Five descriptions now distinguish the work the user wants done. The instructions inside each skill stayed the same.

| User’s goal | Skill |
|---|---|
| Implement a known requirement, including correcting a mistaken test | [BUILD](../../skills/build/SKILL.md) |
| Find the cause of an unexplained failure, with a repair if requested | [DEBUG](../../skills/debug/SKILL.md) |
| Check actual behaviour when observations differ from the documentation | [PROVE](../../skills/prove/SKILL.md) |
| Assess a change or a reviewer’s finding against the available evidence | [REVIEW](../../skills/review/SKILL.md) |
| Look for a counterexample to a rule or guarantee | [CHALLENGE](../../skills/challenge/SKILL.md) |

Both runs selected BUILD for the billing and stock fixes, PROVE for the conflicting descriptions of empty input, and REVIEW for the claim about missing test coverage. No previously correct choice changed.

## Method

Two fresh evaluators received the 25 names and descriptions and the numbered opening requests. Each run repeated its [original request and description order](2026-12-15-isolation.json). We kept the wording and expected choices fixed. Evaluators saw no answer key, project files, prior results or skill bodies.

A third evaluator matched all [14 earlier selection checks](2026-12-15-names.json) and **10 new requests**. The new requests used invitations, build failures and parcel handling to test each revised description twice. The earlier checks included compilation, spelling and arithmetic requests that needed no skill.

These runs measure selection from descriptions. The [direct behavioural tests](2026-12-15-isolation.md) and CLI discovery checks measure separate outcomes.
