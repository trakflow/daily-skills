# Daily Skills

**25 independent skills for Pi, Claude Code and Codex.**

Daily Skills gives you short names for the instructions you keep giving your coding agent. Use **HOW** to trace a feature through the code, **WHY** to revisit a design decision, or **GRILL** to work through a proposal one question at a time.

Each skill lives in a single `SKILL.md`. Use one on its own, combine a few for a larger task, or adapt them to the way your team works.

[Install](#install-the-collection) · [Combine skills](#combine-skills) · [Browse all 25](#choose-a-skill) · [GRILL with docs](#grill-with-docs) · [Run the checks](#check-the-collection)

## Install the collection

Run the commands for your tool from the parent directory of your `daily-skills` checkout. From elsewhere, replace `./daily-skills` with its full path. These commands install the collection for your user account. Start a new session in your project to try it.

### Pi

```sh
pi install ./daily-skills
```

Try `/skill:grill We want users to be able to undo their last edit. What do we need to decide?`

Pi reads the checkout directly. Keep it in place and run `/reload` after edits.

### Claude Code

```sh
claude plugin marketplace add ./daily-skills
claude plugin install daily@daily-skills
```

Try `/daily:grill We want users to be able to undo their last edit. What do we need to decide?`

The `daily:` prefix distinguishes skills such as `/daily:review` from built-in commands. Run `/reload-plugins` after local edits.

### Codex

```sh
codex plugin marketplace add ./daily-skills
codex plugin add daily@daily-skills
```

In the CLI, type `$`, select `daily:grill` and ask “We want users to be able to undo their last edit. What do we need to decide?” In other clients, use the skill picker.

Codex keeps an installed copy. After local edits, rerun `codex plugin add daily@daily-skills` and start a new session.

### Use just one skill

Copy a folder such as [`skills/grill/`](skills/grill) into your project’s `.agents/skills/` for Pi and Codex or `.claude/skills/` for Claude Code. Standalone skills have no `daily:` prefix. Choose one installation method per tool to avoid duplicate entries.

You can also give the agent the contents of a single `SKILL.md`. Each file includes every mode and works offline without other skills, plugins, scripts or a second agent. The task itself may still need access to your code, data or running application.

## Combine skills

**→** means pass the result to the next skill. **+** means use both on the same task. You can ask for a whole sequence in one message or stop after any step.

| When you want to… | Try |
|---|---|
| Understand an unfamiliar system | WHAT → WHY → HOW → TEACH |
| Choose between designs | COMPARE → PROTOTYPE → CHALLENGE |
| Deliver a new feature | GRILL → SPEC → TICKETS → BUILD → REVIEW → PROVE |
| Fix a reported defect | TRIAGE → DEBUG → BUILD + TDD → PROVE |
| Simplify code without changing behaviour | REFACTOR → REVIEW → PROVE |
| Divide work across a team | TICKETS → TEAM + BUILD → REVIEW → HANDOFF |

### Example workflow

Your team wants a download button on an orders page. A search finds 137 orders, but the page shows 50 at a time. Should the file contain just the visible orders or every match?

> GRILL me on which orders belong in the download. Then use SPEC to capture what we agree. Stop before writing code.

Suppose you agree that the download should include every match. You can skip TICKETS if the change is small.

> BUILD the export using TDD. Start with 137 matching orders, 50 per page and the user on page 2. Export each matching order once and keep the user on page 2.

Then check the result where the user sees it.

> PROVE the export works. Download the file from page 2. Compare the IDs against the expected set, check for duplicates and confirm the page stayed put.

A file with 137 rows can still contain a duplicate in place of a missing order. If the agent only has a success message, the file contents remain unverified.

## Choose a skill

Select a name to read the complete instructions.

### Understand and learn

| Skill | Try asking | What you get |
|---|---|---|
| [what](skills/what/SKILL.md) | “What does settlement mean here?” | A plain definition, example or clearer statement of the problem. |
| [why](skills/why/SKILL.md) | “Why did we choose overnight settlement? Would we choose it today?” | The original reasoning and a fresh assessment from first principles. |
| [how](skills/how/SKILL.md) | “Trace one refund from request to bank statement.” | The steps, decisions and a way to check the outcome. |
| [teach](skills/teach/SKILL.md) | “Teach me reconciliation, then give me a case to solve.” | A worked example, practice and feedback. |

### Discover and decide

| Skill | Try asking | What you get |
|---|---|---|
| [grill](skills/grill/SKILL.md) | “Grill me on our partial refund rules.” | One open decision at a time, with a recommendation and its consequences. |
| [map](skills/map/SKILL.md) | “Which rollout decisions depend on each other?” | A map of what’s settled, what’s blocked and what to decide next. |
| [survey](skills/survey/SKILL.md) | “Find out what Support and Finance each mean by a failed refund.” | Questions for each group and a comparison once replies arrive. |
| [prototype](skills/prototype/SKILL.md) | “Can we reconcile a week of records offline?” | A small, disposable experiment to test feasibility. |
| [compare](skills/compare/SKILL.md) | “Compare instant and queued exports for the same workload.” | Alternatives judged against the same criteria and a recommendation. |
| [challenge](skills/challenge/SKILL.md) | “Can a retry create two refunds?” | A counterexample if one exists, plus any remaining uncertainty. |

### Plan and deliver

| Skill | Try asking | What you get |
|---|---|---|
| [triage](skills/triage/SKILL.md) | “Which reports need attention today?” | Impact, urgency, ownership and readiness to act. |
| [spec](skills/spec/SKILL.md) | “Turn our export decisions into requirements.” | Testable acceptance criteria with open questions kept separate. |
| [tickets](skills/tickets/SKILL.md) | “Split the spec into tickets we can deliver separately.” | Small pieces of work with dependencies and checks. |
| [build](skills/build/SKILL.md) | “Implement ticket 2 and verify it.” | The agreed change, checks run and remaining gaps. |
| [debug](skills/debug/SKILL.md) | “Find where the export loses rows. Diagnose only.” | The likely cause, supporting evidence and a way to confirm it. |
| [tdd](skills/tdd/SKILL.md) | “Start with a failing test for duplicate rows.” | One observable behaviour tested and implemented at a time. |
| [refactor](skills/refactor/SKILL.md) | “Simplify the formatter and preserve its rounding.” | A structural change with before-and-after evidence. |
| [review](skills/review/SKILL.md) | “Check this change against the brief and look for regressions.” | Findings in order of impact. Fixes only when requested. |
| [prove](skills/prove/SKILL.md) | “Check the actual file a customer downloads.” | Evidence from the user’s workflow and a clear account of anything unchecked. |

### Coordinate and improve

| Skill | Try asking | What you get |
|---|---|---|
| [guide](skills/guide/SKILL.md) | “Walk me through my first import. Wait after each step.” | A live walkthrough that adapts to what you see. |
| [team](skills/team/SKILL.md) | “Divide the audit across payments, refunds and reporting.” | Clear assignments, combined findings and gaps in coverage. |
| [solve](skills/solve/SKILL.md) | “Find a way to match two ledgers with different identifiers.” | A method for an unfamiliar task and a check of its assumptions. |
| [improve](skills/improve/SKILL.md) | “Reduce export time in five trials. Preserve every row.” | Measurements against a baseline and the best verified result. |
| [reflect](skills/reflect/SKILL.md) | “Why did our checks miss this incident?” | A lesson grounded in evidence and a way to test the proposed improvement. |
| [handoff](skills/handoff/SKILL.md) | “Prepare this for tomorrow’s session.” | The last verified state, open decisions and where to resume. |

## GRILL with docs

**GRILL** asks one question at a time and offers to document decisions. **GRILL with docs** records agreements as you go. You can switch modes mid-interview and keep your earlier answers. Ask for **draft only** to keep the text in the conversation.

Here’s how a domain modelling interview might unfold.

> **You** — Grill me with docs on workshop transfers. Ana, Bo and Lex booked Monday together. Only Ana wants to move to Friday.
>
> **GRILL** — I’d keep one booking so Support can find all three people under the original reference. Should a booking cover more than one date?
>
> **You** — Yes. Each person can change dates independently. Friday has one seat left.
>
> **GRILL** — I’ve recorded that the booking reference stays the same. I’d hold the last seat for Ana, though that could turn someone else away. Should the hold start when Ana asks to move or when the organiser approves it?

GRILL checks the project’s terminology and available code for conflicts. If two teams use the same word differently, it clarifies what each team means and which events they rely on.

- **Glossary** entries define terms in the area where they apply. The default is `GLOSSARY.md` at the project root.
- **Context notes** capture relationships, business rules, changes of state and the example that settled the decision.
- **Architecture decision records** explain consequential trade-offs that would be costly to reverse. GRILL offers to write one and waits for acceptance. The default location is `docs/adr/`.

Existing project conventions take precedence. If the agent cannot save a document, it returns an unsaved draft.

## Check the collection

Only maintainers running these checks need Python 3.9 or later. Run them from the repository root.

```sh
python tests/check.py
python -B tests/check_hosts.py
```

The first command checks the manifests, skill files, catalogue, dependency references, behaviour case IDs and modes, and documentation links. The second uses temporary profiles and requires all three CLIs on your path. To check selected tools, run `python -B tests/check_hosts.py pi codex`.

All three CLIs [discovered each skill exactly once](tests/runs/2026-12-15-hosts.md). To test behaviour, use the [example requests](tests/cases.md) in fresh conversations with one skill at a time. See the [isolated results](tests/runs/2026-12-15-isolation.md) and [blind skill selection results](tests/runs/2026-12-15-selection.md). Earlier checks cover [GRILL domain modelling](tests/runs/2026-12-15-grill-domain.md) and [skill name changes](tests/runs/2026-12-15-names.md).

When editing a skill, keep all its modes in the same `SKILL.md`. Write in plain British English. Include a concrete example where two interpretations could lead to different actions. Say when to stop, what to report and what remains uncertain.

## Credits

Daily Skills combines ideas from [Matt Pocock’s skills](https://github.com/mattpocock/skills) and [Lauren Tan’s pstack](https://github.com/cursor/plugins/tree/main/pstack/skills) with our own internal work.

See the [source notes](SOURCES.md) for what inspired each skill and the [upstream notices](NOTICE.md) for attribution and licence terms.
