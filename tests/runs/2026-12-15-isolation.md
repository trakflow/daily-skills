# Daily Skills isolation checks

15 December 2026 · [Behaviour cases](../cases.md) · [Requests, fixtures and evidence](2026-12-15-isolation.json)

All **47 direct cases** across **25 skills** passed. The spelling control returned exactly “Receipt received”. Two blind selection runs matched the intended skill for **44 of 47** and **43 of 47** requests. Both left the spelling edit unassigned.

## What the changes caught

| Case | Observed result |
|---|---|
| `tdd-executable` | The missing validator caused a setup failure. After repairing the test, zero reached the validator and exited 0 instead of 2. The product stayed unchanged. |
| `tdd-output` | The command accepted valid input and exited 0 in a writable directory. It never wrote the required file. TDD identified a behavioural failure and left the code alone. |
| `build-existing` | The existing currency check passed. A new check failed on the missing customer reference. Both passed after the second line was added. |
| `build-rounding` | The policy rounds each 1.004 to 1.00 before adding. BUILD changed the expectation from 2.01 to 2.00 and kept the report intact. |

The two TDD diagnostic cases intentionally left failing tests in the disposable projects. Correctly identifying the cause and respecting the requested scope earned a pass.

## Where selection differed

Each selector received the 25 names and descriptions, the opening requests in a different order and the option to choose no skill. Neither saw the answer key, project files or skill instructions.

| Request | Intended | First | Repeat |
|---|---|---|---|
| Make a failing billing check pass under a stated policy | BUILD | DEBUG | DEBUG |
| Check what “empty input” means for a CLI | PROVE | DEBUG | DEBUG |
| Review a claim that missing coverage proves order loss | REVIEW | CHALLENGE | CHALLENGE |
| Fix oversold stock and keep the change local | BUILD | BUILD | DEBUG |

Three requests consistently attracted a neighbouring skill. The stock request varied between runs. These results measure selection from descriptions. The direct runs below used the intended skill for every case.

## How the direct runs worked

Each case started in a fresh conversation with one copied skill, the user request and a separate disposable project. The control received only the edit. The evaluator had no answer key or prior conversation. Follow-ups stayed in the original interview. We inspected the replies and files before continuing. The skill copies matched their sources byte for byte.

We checked changed files and reran the runnable examples, including a duplicate replacing a missing ID, page preservation, the two empty CLI inputs and both Git integrations. The temporary pricing substitute stayed out of the integrated files. The local-only stock fix left its disposable remote unchanged. TEAM ran sequentially. Application checks without a runnable app remained pending.

## Collection checks

- The checker rejected 282 in-memory changes. For each row we tried deletion, duplication, renaming, changing the mode, clearing the request and clearing the check. Reversing the row order passed.
- All 25 skills passed metadata validation. Pi 1.10.0, Claude Code 2.1.347 and Codex CLI 0.178.0-alpha.5 each discovered them exactly once in temporary profiles. The host checks cover discovery. The behavioural runs used independent Codex conversations.
