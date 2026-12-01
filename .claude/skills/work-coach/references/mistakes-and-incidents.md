# Mistakes and incidents (the personal side)

Incident command, on-call, SLOs and the postmortem process belong to **devops-sre** (`references/incident-response-and-postmortems.md`, `alerting-and-on-call.md`, `slos-and-error-budgets.md`). This file covers what *you* do when you caused, or are part of, a problem.

Contents: 1 In the moment · 2 Talking to your manager · 3 The blameless write-up · 4 Learning from it · 5 Mindset · 6 Small mistakes

## 1. In the moment

- **Take ownership at once.** Don't hide it, minimize it, or blame others. Alert the team and stakeholders: "I deployed a change that's causing checkout failures. I'm rolling it back now and will investigate the root cause." [ESE ch. 7]
- **Fix the impact first, find the root cause second.** Roll back or mitigate, then investigate. [ESE ch. 7]
- **Don't cause collateral damage in the rush.** Like the firefighters who rolled out a mat before the hoses: "don't cause collateral damage just because there's a crisis." [PP Topic 3]
- **"Never debug standing up."** Slow down before shipping the fix. A rushed, unverified fix before a ski trip made things worse, while a Windows 2000 developer went to play basketball for an hour before checking in. [CC ch. 23]
- **Change one thing at a time and keep the original version.** [CC ch. 23]
- **If you see an outage nobody's flagged, flag it.** You may be the first to notice. [SWEG ch. 7]

## 2. Talking to your manager

- **Bring what every stressed manager wants: what we'll do to fix it, why it's a fix, and when it'll be done.** [SDCH ch. 13]
- **Bring a complete, prioritized recovery list.** Gaps erode confidence that you have a plan. [SDCH ch. 13]
- **No excuses or spin.** "Any fool can defend his or her mistakes—and most fools do." Admit it "quickly and emphatically". *Why:* refusing to admit a mistake makes you look "prideful… not completely honest", which is "a more damning fault than making a simple error." [CC ch. 33; SDCH ch. 12; PP Topic 2]
- **Don't blame the vendor, the language or a coworker.** If a vendor risk existed, you needed a contingency. Offer options. [PP Topic 2, Tip 4]
- **Accept extra oversight during the crisis.** If questioning goes nowhere, ask: "Hey, Boss, what are you really trying to figure out here?" [SDCH ch. 13]
- **When corrected publicly, acknowledge it at once, thank them, correct yourself, and show you learned.** The business fear is repetition, not the error. [OYTC ch. 12]
- **Late or bad news in general:** `status-and-standups.md` §5.

## 3. The blameless write-up

- **Write it so the team learns.** "Not just a useless list of apologies or excuses or finger-pointing." [SEG ch. 2]
- **Contents:** [SEG ch. 2]
  - Brief summary
  - Timeline: discovery, investigation, resolution
  - Primary cause
  - Impact and damage assessment
  - Action items with owners to fix it now
  - Action items to prevent it happening again
  - Lessons learned
- **Focus on systems and processes, not people.** Most failures are systemic. [ESE ch. 7; OYTC ch. 9]
- **Find the root cause with the three RCA questions:** why it happened, how to solve it, how to keep it from happening again. Ask "why" until you reach the cause; stopping at the third "why" (reschedule the backup) misses the better fix (incremental backups). Don't start with a solution in mind. [SSSE ch. 2; PP Tip 10]
- **Tell it as a story:** "At 2 a.m., our pagers went off—the database had hit connection limits. We discovered that a code change earlier that day caused a connection leak. We rolled it back… Here's what we learned…" [ESE ch. 11]
- **Be brutally honest, include numbers, mark the fix clearly, and thank the people who helped.** [WBD ch. 8, 11]
- **Make it accessible and follow through on the action items.** [SEG ch. 2]

## 4. Learning from it

- **Ask the personal questions:** "how and why you made it. How could you have found it more quickly? How could you have prevented it? Does the code have other mistakes just like it?" [CC ch. 23]
- **Propose the systemic fix:** a test for the gap, monitoring, validation, rollback. "Making it harder to make catastrophic mistakes benefits everyone." [ESE ch. 7; SWEG Part III intro]
- **Add a test that reproduces the defect** (testing skill), and look for similar defects. [CC ch. 23]
- **Ask for feedback on how you handled it:** "The outage last night which I commandeered: how do you think I did?" [SWEG ch. 2]
- **Repeating the same failure is different from failing.** "If you do the same thing over and over and keep failing, it's not failure, it's incompetence." [SEG ch. 2]

## 5. Mindset

- **Mistakes are expected.** "Failure is an option"; a CEO wouldn't fire someone after spending "$10 million training you". As long as you weren't negligent, "no one will hold mistakes against [you]". [SEG ch. 2; CC ch. 33]
- **Forgive yourself and move on.** Dwelling helps no one. [ESE ch. 7; SDLM ch. 70]
- **Assume the error is yours until proven otherwise.** It helps you debug, and saves you from having to "recant publicly". [CC ch. 23]
- **"It's a random bug" signals the product isn't worth your time.** There are no random bugs. [SSSE ch. 2, 7]
- **Say "Let me review it and I'll get back to you" to any bug report,** never "but we've always done it like that". **Never "not my fault!"** Help troubleshoot, or be the rubber duck. [SSSE ch. 7]
- **Own up without excuses for personal lapses** (late after a party): acknowledge the impact on the team, no story. [SSSE ch. 7]
- **Sign your work.** "I wrote this, and I stand behind my work." [PP Tip 97]
- **A manager who expects initiative but punishes every mistake** "probably [isn't] a person you should work for". [CTC ch. 16]

## 6. Small mistakes and defects you notice

- **Fix small defects in your own area right away** rather than parking TODOs. If you can't fix one now, file it in the team tracker with context. Never leave a silent TODO. CCC 21.2 argues for avoiding defect trackers by fixing immediately; the reviewer adjustment is that at high-bar companies the tracker is the team's shared priority list. [CCC ch. 21; PP Tip 5]
- **Don't live with broken windows.** If there's no time for a proper fix, "board it up" and say so. [PP Tip 5]
