# Architecture Decision Record (ADR) template

One ADR per architecturally significant decision, one or two pages, stored as its own file or page in a single place everyone can reach. Write one when the decision affects **structure, characteristics ("-ilities"), dependencies, interfaces (including contract versioning and deprecation), or construction techniques (platforms, frameworks, tools, processes)** (Nygard's test). Sources: [FoSA ch. 19; HP ch. 1, 15; CCo ch. 3, 5; LST ch. 7, 10; SEG ch. 1].

---

# <NNN>. <Short noun phrase: what was decided>
<!-- Sequential number + descriptive title, e.g. "42. Use of Asynchronous Messaging Between Order and Payment Services". -->

**Status:** Proposed · RFC (comments by <date>) · Accepted · Superseded by <NNN> · (Supersedes <NNN>)
<!-- RFC with a deadline avoids analysis paralysis. Only an Accepted ADR can be superseded; link both directions. Set "Proposed" when it exceeds the self-approval limits agreed with your lead (e.g. cost over a threshold, cross-team impact, security implications). [FoSA ch. 19] -->

**Deciders:** <names/roles> · **Date:** <yyyy-mm-dd> · **Door:** one-way / two-way · **Blast radius:** <teams/customers affected by reversing>

## Context
<!-- The forces: "what situation is forcing me to make this decision?" State the business driver (cost, time to market, user satisfaction, strategic positioning) and the measurable facts (load, latency, incidents, team constraints). Name the alternatives considered here or in the next section. [FoSA ch. 19] -->

## Options considered
| Option | Key pros | Key cons | Rough cost / numbers |
|---|---|---|---|
| A | | | |
| B | | | |
| Do nothing | | | |
<!-- At least two real alternatives plus "do nothing". Rationale for rejected options is "at least as important for maintenance as the design itself". [CCo ch. 3; PoSD ch. 11] -->

## Decision
<!-- Affirmative voice: *we will use asynchronous messaging between Order and Payment*, not *I think X would be best*. Give the full justification and emphasize why over how. Connect it to the business driver. [FoSA ch. 19] -->

## Consequences
<!-- Good and bad, honestly, including the trade-off accepted, so it isn't re-argued later. Example: async review posting cut response time from 3,100 ms to 25 ms; more complex error handling was accepted with the business. List follow-up work, costs ("to be determined" is allowed but say so), migration and rollback. [FoSA ch. 19; HP ch. 3] -->

## Compliance
<!-- How we will know it's being followed: a fitness function (e.g. ArchUnit/NetArchTest rule, dependency check, latency SLO alert) or a manual review step. Note any stories needed to create it. [FoSA ch. 19; HP ch. 1] -->

## Revisit when
<!-- The trigger that should reopen this decision, e.g. scalability needs exceed one orchestrator, app-store approval becomes fast enough, or a fixed date. Decisions "need to be revisited from time to time" as data changes. [HP ch. 11, 13; SEG ch. 1] -->

## Notes
<!-- Author, approved by, approval date, last modified by/date. Links to the design doc, diagrams and related ADRs (link, don't repeat). [FoSA ch. 19; LST ch. 10] -->

---

## Writing rules
- **Write it when the decision is made, not later as a tick-box.** [SWEG ch. 15]
- **Never paste the decision into e-mail or chat.** Post the context and a link to the ADR, sent only to the people directly impacted. *Why:* e-mail creates several "systems of record" and drops the justification. [FoSA ch. 19]
- **Store it where everyone who must follow it can read it.** Keep application ADRs with the app; put integration and enterprise ADRs in a shared wiki, not one team's repo. [FoSA ch. 19]
- **Use ADRs to justify standards.** If you can't fill Decision and Consequences for a standard, don't impose it. [FoSA ch. 19]
- **An ADR records reasons, not just outcomes.** "these can be the same thing but they often aren't". [LST ch. 10]

## Ceremony vs speed (when to skip the ADR)
*Disagreement:* FoSA wants an ADR for "every architecture decision… no matter how obvious". SWEG reports that Uber payments ($60B/yr) and Skype for Xbox One were designed with whiteboards and plain documents, without UML, C4 or ADRs, and formal methods should be used "only when you're convinced it adds value". CCo lists lighter capture: header comments, wiki, e-mail summaries, whiteboard photos. **Apply:** write an ADR for one-way doors, cross-team contracts, and decisions likely to be questioned later (Groundhog Day risk). For two-way doors inside one team, a short note in the PR, the code header or the design doc is enough. Keep every ADR to one or two pages. [FoSA ch. 19; SWEG ch. 25; CCo ch. 5]
