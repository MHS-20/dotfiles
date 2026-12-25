# The 16 LPs in an SDE-I's day

The LPs are a decision framework, not slogans. "if a company's principles must be memorized, it's a warning sign that they aren't sufficiently woven into the fabric of that company." Peer and manager feedback at review time "focuses on how a person exhibited, or fell short of exhibiting, the Amazon Leadership Principles", so they matter for your growth too.

Don't name-drop them in messages: "If you say it, you must also live it." / "Nothing is as toxic as a poser." Show them in behavior. And the LPs come with an invitation to improve them: "Unless you know better ones."

| LP | Looks like (SDE-I) | Anti-pattern |
|---|---|---|
| Customer Obsession | Asks "who uses this and what breaks for them?"; reads raw tickets, logs and metrics for their service; internal callers count as customers | Optimizing code nobody needs; closing a ticket without confirming the problem is gone |
| Ownership | Finishes end to end: code, tests, deploy, alarms, docs, ticket closed; fixes what they find; loops in the owner when it's another team's system | "I merged it" = done; silently working around another team's bug |
| Invent and Simplify | Deletes code, proposes simpler designs, reuses existing tools; asks "If I had to completely automate the process and eliminate all manual steps, how would I design it?" | A new framework for one use; complexity to look smart |
| Are Right, A Lot | States confidence and evidence; asks a skeptic to poke holes before the review; "When the facts change, I change my mind." | Strong opinions without data, or no opinion at all |
| Learn and Be Curious | Reads the service's code and docs beyond the task; asks why things are the way they are; keeps notes | Learning only what the ticket needs |
| Hire and Develop the Best | Writes onboarding notes for the next hire; does thoughtful CRs; later, treats interview loops as real work with detailed notes | Hoarding knowledge |
| Insist on the Highest Standards | Tests and alarms in the same CR; root-causes instead of retrying; does the invisible work | "Fix later" TODOs; using "standards" as a weapon against colleagues |
| Think Big | Notices a recurring pain and proposes a mechanism (script, alarm, runbook) for the whole team | Only ever tactical fixes |
| Bias for Action | Moves on two-way doors without waiting; sends a draft instead of waiting to be perfect; "always moving forward on things without waiting to be asked to do so." | Waiting days for permission on reversible things; *or* rushing one-way doors |
| Frugality | Right-sizes resources, cleans up test stacks, respects people's time ("the one non-replenishable asset: time") | Leaving test infra running; meetings that could be a thread |
| Earn Trust | Does what they said by when; admits mistakes first; listens; credits others | Overpromising; hiding a slip; pointing fingers |
| Dive Deep | Checks logs/metrics/code personally; notices when the dashboard and the anecdote disagree | "It works on my machine"; repeating a claim without checking |
| Have Backbone; Disagree and Commit | Raises a concern with data before the decision; then commits and executes fully | Silent in the meeting, complaining after; or relitigating forever |
| Deliver Results | Ships the committed thing on time with quality; when blocked, finds another path or escalates | Busy but nothing finished; missing dates silently |
| Strive to Be Earth's Best Employer | Helps peers, includes quieter voices, respects time zones and focus time | Pinging at 11pm expecting answers; talking over people |
| Success and Scale Bring Broad Responsibility | Thinks about security, privacy, accessibility, blast radius; "Security is not a role." | "Only internal, security doesn't matter" |

## In the books' words

**Customer Obsession**
- "It's everyone's job to know and have empathy and passion for the customer." / "If everyone thinks it's someone else's job to be obsessed with the customer, the vast majority of your team is not doing it." → state customer impact yourself in tickets and CRs; don't leave it to the PM.
- "customers are always beautifully, wonderfully dissatisfied, even when they report being happy and business is great." → "no complaints" isn't done.
- "Listen to customers, but don't just listen to customers—also invent on their behalf."
- "When we're at our best, we don't wait for external pressures." → fix the latency or rough edge before someone escalates it.
- "We build automated systems that look for occasions when we've provided a customer experience that isn't up to our standards" → detect bad experiences in code, don't wait for tickets.
- "Don't rely too much on surveys" / "don't delegate figuring out the root causes." → go to raw data.

**Ownership**
- "Owners are different from tenants." The tenant family "nailed their Christmas tree to the hardwood floors instead of using a tree stand." → don't take the expedient hack someone else pays for later.
- "Ownership means not only mastering your domain but also being willing to go beyond the boundaries of your role whenever it's needed to improve customer experience or fix a problem."
- "underpromise and overdeliver".

**Insist on the Highest Standards**
- "High standards are contagious. Bring a new person onto a high standards team, and they'll quickly adapt." → copy the best reviewers and docs on the team.
- "high standards are domain specific, and that you have to learn high standards separately in every arena of interest." → strong coder ≠ strong at ops, writing or estimates; ask for feedback in each.
- "you have to be able to recognize what good looks like in that domain. Second, you must have realistic expectations for how hard it should be" → find an example of "good" before you start.
- "a culture of high standards is protective of all the 'invisible' but crucial work" / "The work that gets done when no one is watching."
- CAVEAT: "some of the worst leaders I encountered at Amazon were the ones who hid behind ridiculous standard critiques." The goal "always needs to be 'How do we get better?'"

**Are Right, A Lot / Learn and Be Curious**
- Seeking out diverse opinions to override confirmation bias "is perhaps the most unnatural requirement asked of leaders at Amazon."
- "Math-based decisions command wide agreement, whereas judgment-based decisions are rightly debated" → separate data from judgment, and label the judgment.
- "I had to let go of the ego of being right and become curious again."
- Experts stay "'fresh' with a beginner's mind. They see the way we do things as just the way we do things now." → as a new hire, question politely; "that's how we've always done it" is a description, not a reason.
- "what Jeff Bezos cannot tolerate is someone making the same mistake over and over or failing for the wrong reasons."

**Invent and Simplify / Think Big**
- "somebody has an idea, other people improve the idea, other people come up with objections for why it can never work, and then we solve those objections." Prime started when "a junior software engineer came up with the idea" → write your ideas up; objections are part of the process, not rejection.
- The Just Do It award: "the idea doesn't have to be implemented—nor does it have to actually work".

**Earn Trust**
- "The way you earn trust, the way you develop a reputation is by doing hard things well over and over and over." / "It's doing what you said you were going to do—and delivering."
- "Learn to take accountability and admit faults—not recklessly or in a way that lets people exploit you but rather in a way that demonstrates honesty and pursuit of improvement."
- "When bad things happen, resist the temptation to point the finger." / "Never try to take sole credit for something good that your team did."
- New-hire trap: "I insisted on personally handling too much of my team's work, feeling too anxious and untrusting to delegate".
- "Some people come into the meeting and add energy to the meeting. Other people come into the meeting, and the whole meeting just deflates."

**Dive Deep**
- "skeptical when metrics and anecdotes differ." / "Data and anecdotes make a powerful combination when they're in sync, and they are a valuable check on one another when they are not."
- "it takes experience to learn when it's necessary to dive deep and when it's better to leave things at an abstract or aggregate level."

**Have Backbone; Disagree and Commit**
- "It would certainly be much easier and socially cohesive to just compromise and not debate, but that may lead to the wrong decision."
- "it's important not to twist this notion to mean that being a great colleague or respectful to others is not important. It's just that it's not enough, and it's not the top priority." / "You can't achieve the right results if you leave nothing but burned bridges behind you." → blunt about the idea, never about the person.
- "'If I drive us over a cliff,' Jeff would say, 'you're as much at fault as I am.'"

**Frugality**
- Now "less on managing everyday expenses and more as an emphasis on designing and building capabilities and services that scale in efficient manners."

## Tensions (name the trade-off)

- **Bias for Action vs Dive Deep / Highest Standards** → resolved by door type: reversible → act; irreversible → dig and get sign-off. "There's experimental failure—that's the kind of failure you should be happy with. And there's operational failure." An outage in a well-understood process is "just bad execution", not experimenting.
- **Ownership vs scope** → own the outcome, not every task: if fixing it means touching another team's system, file/tell, don't patch it yourself. Integrate only through their APIs.
- **Backbone vs Earn Trust as a new hire** → disagreement is expected even from juniors; earn the right by asking questions first and bringing data. "you have more ground truth than I do" is a valid reason to defer, so when you have the ground truth, bring it.
- **Deliver Results vs Highest Standards** → don't silently cut quality to hit a date; make the trade-off explicit to the owner and let them choose.
- **Customer Obsession vs short-term revenue** → "Yes, we are actively telling customers they're paying us more than they need to." Flag waste to internal customers too.
