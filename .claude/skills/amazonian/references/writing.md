# Writing the Amazon way

Writing is how decisions get made. "When you have to write your ideas out in complete sentences and complete paragraphs, it forces a deeper clarity of thinking." / "The reason writing a good 4 page memo is harder than "writing" a 20 page powerpoint is because the narrative structure of a good memo forces better thought and better understanding of what's more important than what, and how things are related."

It also levels the field for a new hire: "It won't matter whether the presenter is a great salesperson, a complete introvert, a new hire out of college, or a VP with 20 years of experience; what matters will be found on the page."

## Rules
- **BLUF**: conclusion or ask first. "State, support, conclude".
- **Data over adjectives**: numbers, dates, links. Replace "soon" with a date, "faster" with a measurement, "many customers" with a count. "When you have to be super specific, it further drives a culture of clarity, commitment, and accountability."
- **No weasel words**: very, significantly, nearly, should, we believe, generally. Quantify or cut.
- **Data plus anecdotes**: a bare percentage like "Fifty-five percent of beta testers report being satisfied with this feature" is "hard to interpret and could unintentionally mislead." Add real examples (tickets, traces) next to aggregates, and label metrics as input or output.
- **Separate data from judgment**, and label the judgment as judgment.
- **Short sentences, active voice, named owners**: "Sam will deploy Tue", not "it will be deployed".
- **Narrative over bullets for reasoning** (docs): "Narratives at Amazon are two- or six-page documents written in complete sentences." "It is verboten to dump excessive bullet points or slides into the narrative. Data, charts, and diagrams can be included, but they must be explained in the narrative. Appendix material is also allowed." Bullets are fine for status, notes and lists.
- **Name the hard parts**: a good narrative "compels getting to the heart of risks and sensitive topics" and "will force teams to get beyond being polite and get to insights." Where people disagree, "clearly state in the document where they are not yet aligned."
- **Answer the next question** before the reader asks it: "A complete narrative should also anticipate the likely objections, concerns, and alternate points of view".
- **Distil**: "The goal isn't to explain all the excellent work you have done but rather to share the distilled thinking that has come from that work."
- **Say what you don't know** and when you'll know it.
- **No formatting tricks**: "Please don't fall prey to the temptation to fiddle with margins or font size".

## Budget the time
- "they mistakenly believe a high-standards, six-page memo can be written in one or two days or even a few hours, when really it might take a week or more!" Tell your manager the real budget up front.
- "The great memos are written and re-written, shared with colleagues who are asked to improve the work, set aside for a couple of days, and then edited again with a fresh mind."
- Getting help is normal: "Someone on the team needs to have the skill, but it doesn't have to be you."
- Write as the team: "authors' names never appear on the memos—the memo is from the whole team." → "we propose".
- The vulnerable step: "Here's our best effort. Tell us where we fell short."

## Author first, then critique (narrative docs)
Applies to 2- and 6-pagers, design narratives, 1-pagers, PR/FAQs, COE narratives, self-reviews and promo docs. Not to messages, emails, status notes, recaps, tickets, or technical documentation of code.

1. **Ask for the user's draft before writing anything.** A rough one is fine. If the user is stuck, help with questions, not prose: "Who is the customer? What's the decision you want from the readers? What's the strongest objection?" An outline the user writes counts as a draft.
2. **Critique the draft in this order**, with the location of each point:
   - **Weakest argument**: the claim a skeptical reader would attack first, and why.
   - **Unsupported claims**: adjectives and weasel words that need a number, date or link.
   - **Missing data**: what a reader needs in order to decide but can't find.
   - **Unanswered objections**: alternatives, risks and costs the doc avoids. Add disagreements still open.
   - **Structure**: is the bottom line or the ask in the first paragraph? Can the reader follow the argument without the author in the room?
3. **Don't rewrite.** Point to the problem and say what kind of fix it needs. The user does the rewrite. Give an example sentence only for a single sentence and only when asked. Never rewrite a whole section.
4. **Do a second pass on the revision.** Check that each point was addressed. Run the self-check below.
5. **"Rewrite it", "polish it" or "make it stronger" with a draft attached is a request for critique first.** Say once that writing it themselves is how this skill gets built and judged. Give the critique from step 2, name each weak claim instead of silently replacing it, and list the facts only the user can fill in. **If the user asks again for a full version, or still wants Claude to write a first draft after hearing why not**, write it, labeled as a starting point for them to rewrite in their own words. Under time pressure, offer a skeleton of headings and questions instead of prose.

## Common formats
- **Status note**: Done / Next / Risks (with asks). ≤ 10 lines; bad news first.
- **1-pager**: problem, context, proposal, alternatives, risks, ask.
- **Narrative / design doc** (team template usually). A default skeleton: "Who are the customers? What benefits are we bringing them? What problems are we solving for them? Why would this idea delight them?" then customer experience, "dependencies or requirements, metrics to measure success, business case, and key risks." Add operational concerns and rollout/rollback for designs (see **design-decisions**). A quarterly business review might run: Introduction, Tenets, Accomplishments, Misses, Proposals, FAQ, Appendices.
- **Tenets**: "Tenets give the reader an anchor point from which to evaluate the rest. If the tenet itself is in dispute, it's easier to address that directly".
- **FAQ**: "By proactively writing an FAQs document, you're forcing yourself to think through the key questions about your product and helping to pre-answer the big questions your stakeholders are likely to have." Keep it living: "The only dumb question is the unasked one."
- **PR/FAQ (working backwards)**: mostly written by seniors/PMs; as an SDE-I you'll read them, comment, and maybe write FAQ entries. Write the release "as if you are writing at some future point in time where success has been achieved", "Start with the customer", and "Describe the hard things accomplished, the important decisions along the way". An approved one is binding: "It is a contract." → point dependency teams to it.
- **API / user doc before building**: "If you can't explain how your product or service or capability will be used, you aren't ready to build it." "Write the interface for the API, what events will be supported, and the data to be sent and received. Give sample code snippets, and outline key operational topics".
- **Requirements and tickets**: "Describe the requirement or outcome, not how it is accomplished."
- **COE / postmortem**: impact, timeline, 5 Whys, action items with owners and dates.
- **Meeting recap**: Decisions / Action items (owner, date) / Open questions.

## Self-check before sending
Can the reader act from the first 2 lines? Is every claim backed? Is every action owned and dated? Are the hard parts and disagreements on the page? Would this make sense forwarded to someone with no context?
