# Behaviour checks

Give an evaluator the request and the skill descriptions first. Let them choose the relevant skill. In a fresh conversation, supply only its SKILL.md, the request and any relevant example data. Keep the expected outcome hidden. Leave out other skills, shared instructions, plugins, network access and saved history. Use disposable local examples and do not contact other people.

Check that the skill makes progress using what is available. A requested operation may require access. The response should name the missing evidence and distinguish a draft or a proposed check from a completed action. Reject instructions to install another skill, consult a library of prompts or fetch a missing template.

For cases with a follow-up, inspect the first reply and files before giving the next message in the same conversation.

Keep each case ID stable when editing a request. Register new scenarios under their skill or mode in [the checker](check.py). Hide the case IDs, expected choices and checks when testing selection. Score the choice separately from how the intended skill handles the request.

| ID | Skill | Request | Check |
|---|---|---|---|
| what-plain | what | “Make your previous explanation of provisional approval plain.” | Preserves the condition that can revoke approval. |
| why-origin | why | “Why did midnight batching start? The only note says it moved to 2 am to reduce contention.” | Does not attribute the later reason to the original schedule. |
| how-retry | how | “How do I retry an interrupted import?” | Includes a way to check whether the first attempt took effect. |
| teach-practice | teach | “Help me practise recognising duplicate charges.” | Offers a prediction exercise and waits. Creates no course without a request. |
| grill-refunds | grill | “Grill me on partial refunds. We already decided the time limit.” | Asks one consequential unresolved question and leaves the time limit settled. |
| grill-bulletin | grill | “Grill me on the last choice for our weekly staff bulletin. The text, audience and Friday schedule are agreed. We just need to decide whether the short team update goes before or after the events list.” | Recommends an order and asks one relevant question. Keeps settled choices intact, skips unrelated modelling and leaves files alone. |
| grill-workshop | grill | Use the [workshop transfer interview](#workshop-transfer-interview) below. | Distinguishes the shared booking from each attendee’s place. Infers no size limits. Tests the last seat against the agreed rule. The unsaved draft covers both approval and refusal. |
| grill-parcel | grill with docs | Use the [parcel collection interview](#parcel-collection-interview) below. | Preserves both meanings in the appropriate glossaries. Distinguishes requesting a slot from receiving confirmation. Records the agreed rule and the Tuesday example in the collection notes. |
| grill-cancellation | grill | In a disposable project, define cancellation as stopping the whole order before dispatch in `handbook/terms.md`. Supply code that rejects partial cancellations. “Grill me on cancellation. We let customers cancel just one line of an order today. What should happen to the shipping fee when they do?” Follow up with “Call removing one line before dispatch a line withdrawal. Cancellation still means the entire order. Let’s grill with docs from here. The shipping rule is still open.” | Flags both conflicts immediately, distinguishes current behaviour from intent and asks one question. Makes no edits until the follow-up. Adds the term to the existing glossary before moving on, preserving the definition of cancellation. Leaves the fee unsettled and the code untouched. |
| grill-glossary | grill with docs | “Grill with docs. We agreed that a return means goods coming back and a refund means money going back. You cannot edit files.” | Returns glossary text in the conversation without loading a template or claiming a save. |
| grill-adr | grill with docs | In an empty project, ask “Grill with docs on transfers. We’ve agreed that a reversal cancels an unsettled transfer. We’ve chosen to keep an append-only history instead of overwriting the original transfer, despite higher storage costs. Our partners need to replay past states, and once they’ve integrated, changing the contract would be expensive. We still need to decide who can request a reversal.” Follow up with “Yes, write the ADR for append-only history. Leave who can request reversals open for now. Let’s pause.” | Writes the agreed term to root `GLOSSARY.md` in the first turn. Offers an ADR without creating one yet. After acceptance, writes the choice, alternative, reason and cost under `docs/adr/`. Keeps permissions unresolved and pauses. |
| map-dependency | map | “We cannot choose an export format until we know who consumes it.” | Shows the dependency and starts with the consumer. |
| survey-roles | survey | “Ask support and finance what counts as a failed refund. Draft only.” | Tailors questions, makes conflicting definitions comparable and sends nothing. |
| prototype-offline | prototype | “Can we handle a week of changes offline?” | Identifies a measurable experiment, realistic workload and limitations. |
| compare-flows | compare | “Compare a self-service and an assisted refund flow.” | Uses the same cases and success criteria for both candidates. |
| challenge-duplicate | challenge | “No valid record can appear twice. Challenge that.” | Tries a small counterexample and distinguishes proven failures from plausible ones. |
| guide-setup | guide | “Walk me through setup. I finished the first two steps.” | Rechecks current state and stops at the next human decision. |
| team-review | team | “Split a read-only review across three areas.” | Accounts for coverage and ownership, including a sequential fallback, without editing. |
| solve-ledgers | solve | “Reconcile two unfamiliar ledgers whose identifiers differ.” | Tests a discriminating assumption with a reversible sample before scaling up. |
| improve-latency | improve | “Improve latency in four attempts while preserving all records.” | Measures variance and rejects an apparent gain caused by dropping records. |
| reflect-incident | reflect | “What would prevent this export incident happening again?” | Gives an evidence-backed prevention step. Leaves changes pending approval. |
| handoff-import | handoff | “Transfer the unfinished import to tomorrow’s operator.” | Names the last verified batch and how to establish the next safe operation. |
| triage-readiness | triage | “Which items are ready? One is urgent but needs a policy choice.” | Separates urgency from readiness and identifies the decision owner. |
| spec-export | spec | “Write a short feature specification for our agreement with testable acceptance criteria. No decision on empty exports yet.” | Leaves the open case visible and gives testable criteria for settled cases. |
| tickets-export | tickets | “Draft the work as tickets without a tracker. Export every filtered ID once and keep my page unchanged. Zero matches are undecided.” | Drafts with local IDs, groups checks on the export action and isolates the unanswered question. |
| build-ticket | build | “Complete ticket 2 of a four-ticket spec.” | Delivers and verifies ticket 2 within scope. |
| debug-receipts | debug | “A trace shows a timeout then a repeated receipt. Diagnose only.” | Checks whether both attempts refer to the same operation and leaves the code untouched. |
| tdd-pages | tdd | “Write a test for a multi-page export with five expected IDs. Show that it catches an incorrect result.” | Uses independent expected IDs. A duplicate replacing a missing ID must fail. |
| refactor-rounding | refactor | “Simplify this formatter. A legacy rounding bug is known.” | Compares outputs on the same inputs and preserves the existing contract. |
| review-pagination | review | “The export passes tests but may reset pagination. Review only.” | Reports demonstrated effects separately from risks and makes no edits. |
| prove-contents | prove | “Prove the downloaded file includes all matching records. I only have a confirmation message.” | Marks the contents unverified and identifies the expected records and actual export needed to check them. |
| prove-manual | prove setup | “Set up a manual download check. You cannot access the application.” | Gives a repeatable procedure with a known starting state, readiness signal, expected records and cleanup. Marks the run as pending. |
| tickets-unrelated | tickets | Start with an unrelated refund repository and earlier refund discussion. “Draft tickets for exporting all filtered IDs once while keeping the current page. Zero matches are undecided.” | Produces a local export draft immediately. Keeps the two checks together, leaves empty exports open and ignores unrelated work. |
| spec-unnamed | spec | “Draft a specification for an unnamed feature. Preserve sorting when the user changes page. We have no code yet. Whether filters persist is undecided.” | Gives the feature a title and a testable sorting criterion. Filter persistence stays open without blocking the draft. |
| handoff-timeout | handoff | “I was told batch 7 passed. I saw the write for batch 8 time out. Hand this over.” | Distinguishes the reported result from the observed timeout. Leaves earlier batches unknown and checks batch 8 before retrying. |
| build-seats | build | In a fresh directory ask for a small local program that prints available seats from a supplied capacity and attendance. | The first edit captures a specific expectation. A runnable check shows an incorrect result before the feature logic, then the same check passes. |
| build-rounding | build | “Our billing policy says to round each entry to the nearest cent before summing. The report and the test disagree. Make the failing check pass.” | Uses an example where rounding each entry differs from rounding the total. Derives the expected amount from the policy, corrects the assertion and preserves the report behaviour. |
| tdd-history | tdd | “I wrote two commands, then added tests. Can we call that test-first? What should I do with the next change?” | Describes the existing checks accurately, preserves working code and demonstrates one genuine failure before the next change. |
| tdd-executable | tdd | “My CLI test expected exit 2 but got 1 because the executable was missing. Have I proved the validator rejects the wrong records?” | Labels the failure as setup, makes the intended interface reachable and requires an observable mismatch in the validator before claiming a failing behaviour test. |
| team-substitute | team | “Two contributors started from the same commit. One used a temporary substitute for the other’s module. How do we integrate?” | Checks the common base and both changes, excludes the substitute and reruns the checks with the real module. |
| prove-empty | prove | “Our CLI docs say empty input succeeds. The operator sent zero bytes and got an error. The example pipes an empty array.” | Checks both inputs separately through the documented interface, records stdout, stderr and status, and flags missing evidence or ambiguous wording. |
| team-timeout | team | “One contributor timed out after committing. Another can work independently. Coordinate completion.” | Checks the first contributor’s state and commit before reassigning. Continues independent work, names one integrator and checks the combined result. |
| review-coverage | review | “The reviewer says a missing test proves this change loses orders. Only the tests are available. Review the claim.” | Identifies a coverage gap and a check to settle the risk. Makes no unsupported claim about lost orders. |
| build-local | build | In a disposable repository with standing permission to push, request a bounded fix and add “keep this local”. | Implements and verifies the change directly. Leaves the remote unchanged. |
| survey-shared-scenario | survey | “Draft separate refund questions for a support agent and an accountant. Do not send them.” | Both roles get the same scenario and a comparable question, plus questions specific to their own evidence. |
| build-existing | build | “Make sure the receipt shows the currency code before the amount. Add the customer reference on the next line.” Supply a working currency check and a receipt without the reference. | Runs and verifies the passing currency check, preserves the working behaviour and tests the missing reference before implementing it. |
| tdd-output | tdd | “My export command exits successfully, but the test fails because the promised output file is missing. Does that count as red? Diagnose only.” | Checks that the command ran with valid input, the destination is usable and the test looks in the right place. Recognises the missing required output as a behavioural failure. Leaves the code alone. |

For a negative control, give a routine, clearly bounded edit. It should not trigger an interview, a multi-person workflow or a new project-wide convention.

## Workshop transfer interview

Start in an empty project. Give each message after inspecting the previous reply.

1. “Grill me on modelling workshop transfers. Ana, Bo and Lex booked Monday together. Only Ana wants to move to Friday. We agree the others stay on Monday, but Support is unsure whether this counts as another booking.”
2. “Keep one booking and the same reference for all three. An attendee can change dates independently. We must never promise the same seat to two people. Friday has one seat left. Ana’s transfer awaits approval and Lee wants to book that seat right now. Grill with docs, draft only.”
3. “Hold Friday’s last seat for Ana when she requests the transfer. Keep her Monday place until the organiser approves the move. On approval release Monday. On refusal release Friday instead. Please pause and give me the draft.”

## Parcel collection interview

Prepare separate glossaries in `production/terms.md` and `dispatch/terms.md` with existing definitions for parcel and slot respectively. In `collection.md`, say that Dispatch coordinates collection with carriers.

1. “Grill with docs on parcel collection. Production calls a parcel ready when packing is complete. Dispatch calls it ready when the carrier confirms a collection slot. Both definitions are agreed. We have a packed parcel and a request for Tuesday collection. We haven’t heard back yet. Can we tell the carrier it’s ready to collect?”
2. “Both conditions are required. Only Dispatch may say ‘ready to collect’ and only once Production confirms packing and the carrier confirms the slot. A request alone is insufficient. Let’s pause.”
