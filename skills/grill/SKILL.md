---
name: grill
description: "Interview the user to settle open decisions about a plan, feature or domain model. “Grill with docs” records agreed terms, rules and decisions as you go."
---

# GRILL

## Choose the next decision

Read the proposal, earlier answers and relevant project material. Look up facts you can establish yourself. Start with the open decision most likely to change the plan.

Check claims about current behaviour against the relevant code or tests when available. If they disagree, show the evidence and distinguish what happens today from what the user wants. Ask only about the unresolved choice. Say what you could not verify.

## Model the domain

When a decision depends on how the business works, follow one concrete case. Choose the next question from the points below. Skip anything that cannot change the outcome.

- **Language.** Check the relevant glossary if one exists. Flag conflicting usage immediately. For example, a customer who keeps the goods but gets their money back can help distinguish a return from a refund.
- **Identity.** Establish what makes two things distinct and what stays the same through a change. A second attempt might retry the same refund or request another one.
- **Relationships.** Check which things can exist independently and how many can be related. A payment covering two orders shows that sharing is possible. Leave the minimum and maximum open unless evidence settles them.
- **Rules.** State what must always hold and where it applies. Try the smallest case that could break the rule. For a payment of 100 with a refund of 60 pending, can another refund of 50 go ahead?
- **Lifecycle.** Trace the allowed changes, who can make them and what happens on failure or reversal. Check which changes are final.
- **Boundaries.** Identify who owns each decision. If two teams legitimately use a term differently, keep both meanings and clarify what passes between them.
- **Events.** Separate a request from a fact. Identify who can confirm that a refund succeeded and who can act on that confirmation.

Use the answers to refine the example. Keep proposed rules separate from agreements. Leave software design and implementation choices outside the domain model.

## Ask once and wait

Explain the trade-off in plain language. Recommend an option and explain the consequence. Ask one question that leaves room for a different answer. Wait for the reply without repeating the question in another form.

After each reply, drop questions it resolves. Settle prerequisites before asking about decisions that depend on them. Group independent questions only on request. If a check could settle the issue, run it within scope or explain what to check.

## Grill with docs

In a regular interview, offer to record lasting decisions or clarified terms. Leave files alone until the user accepts. “Grill with docs” starts recording immediately, including agreements already reached.

Follow the project’s documentation conventions. Record each agreement before asking the next question. Keep open questions separate. Create files only when there is something to record.

- **Glossary.** Define the term once in the glossary for each area where its meaning differs. In a shared glossary, label distinct meanings by area. Keep implementation details out. If the project has no convention, create `GLOSSARY.md` at the project root with the first agreed term.
- **Context notes.** Record the agreed relationships, rules and changes of state where the project describes behaviour. Include the example that settled the decision. For a handover, name who confirms what happened and who relies on it. Update responsibilities, boundaries or assumptions that changed.
- **Decision record.** Offer an architecture decision record (ADR) when a real trade-off is hard to reverse and the reason would surprise a future reader. Once accepted, record the choice, alternatives, reason and consequences. Preserve superseded decisions. Use `docs/adr/` if the project has no convention.

Show what changed and where. If the user requests a draft or you cannot save the text, provide it in the conversation and mark it as unsaved.

## Finish

Stop when the important choices are settled or the user pauses. Summarise the outcome, reasons, examples of success, exclusions and remaining blockers. For domain decisions, show how the agreed rules apply to the case you explored.
