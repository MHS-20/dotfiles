# Worked scenarios

Each scenario shows the situation, the coached actions, and the words to use. Tags point to the rules applied.

Contents: 1 Stuck for hours · 2 Vague task with a deadline · 3 Running late · 4 Prod mistake · 5 Promo case paragraph · 6 Disagreeing with a manager · 7 Too many requests · 8 Should I switch jobs?

## 1. Stuck for three hours on a failing integration

**Situation:** first month at the job, calling another team's internal API, getting a 403, three hours spent, embarrassed to ask.

**Coach:**
1. Three hours is past the 30–60 minute line. Ask now. New joiners are expected to ask more.
2. Spend five minutes preparing the ask, then post in the team channel rather than DMing one person.
3. If the answer is "access is owned by team X", ask your manager to help get the access.
4. Afterwards, add the fix to the team's onboarding doc.

**Message:**
> I'm stuck on calling the Billing API from orders-service in staging: every call returns 403 `PERMISSION_DENIED` (log link). I've checked the service account exists, compared headers with the example in their README, and tried a token minted locally (same 403). My guess is our service account isn't on their allow-list. Does anyone know who owns that list, or have 10 min to pair? It blocks the checkout task due Thursday.

## 2. Vague task with a deadline

**Situation:** "Add free shipping on orders over $50, ship by next Friday."

**Coach:**
1. Clarify the edge cases before coding.
2. Write a one-page spec and confirm it with the PM.
3. Break the work down and estimate with assumptions.
4. Bake in tests and monitoring.

**Message to PM:**
> Before I start: does the $50 include tax and the shipping charge itself? Do ebooks count? Which shipping methods and regions? One risk: if shipping counts toward $50, a $25 book plus $30 overnight shipping would ship free. Want me to exclude shipping from the total? I'll write it up as a one-pager for you to confirm.

**Estimate:** "About 4 days: rule engine change 1.5d, checkout UI 1d, tests + metrics 1d, rollout behind a flag 0.5d. Assumes the pricing service exposes order subtotal pre-tax (checking today). If it doesn't, add 2 days."

## 3. Running late on Wednesday for a Friday date

**Coach:** tell people now, with options, not on Friday. No excuses and no blame.

**Message to manager/PM:**
> Heads-up on the export feature (due Fri): I'm ~2 days behind. The CSV library doesn't stream, so large accounts time out; I found it in load testing today. Options: (A) ship Fri for accounts <10k rows behind a flag, full rollout Tue after switching to streaming; (B) ship everything Tue; (C) ship Fri with a 30s timeout and an email-the-file fallback (+1 day later). I recommend A. Which works for you?

## 4. You broke production

**Situation:** your config change disabled login for 20% of users for 25 minutes.

**Coach:**
1. Roll back first, announce, and own it.
2. Bring your manager the fix, why it's a fix, and when.
3. Write a blameless postmortem with prevention items.
4. Add the test or guardrail.
5. Ask for feedback on how you handled it.

**In the incident channel:**
> My config change at 14:02 (link) broke login for ~20% of users. Rolling back now; will confirm recovery and post a write-up today.

**To your manager afterwards:**
> Rolled back at 14:27; error rate back to baseline. Cause: the new flag defaulted to `true` in one region's config. Fix: validated config schema + a canary step for auth config (PR today, canary by Thu). Postmortem draft in the doc by EOD. Happy to walk through it.

**Postmortem skeleton:** summary · timeline (14:02 deploy → 14:09 alert → 14:27 rollback) · root cause (why ×5: default true → no schema validation → auth config skips canary → …) · impact · fix-now items with owners · prevention items with owners · lessons.

## 5. Promo case paragraph (mid → senior)

**Weak:** "Worked on the payments migration. Fixed many bugs. Helped teammates."

**Strong:**
> **Led the payments-v2 migration (Q2–Q3) end to end.** Turned "reduce payment failures" into a 3-phase plan agreed with PM and two partner teams; coordinated 4 engineers. Found via shadow traffic that the new currency service mis-handled 2% of requests (would have overcharged Brazilian users); drove the fix with the currency team and added alerting. Result: payment failures −38%, $1.2M/yr fewer refunds, zero customer-facing incidents during cutover. Mentored two new hires through their first on-call. *Competencies: execution (ambiguous goal → plan), collaboration (cross-team), technical judgment (shadow testing), citizenship (mentoring).* Evidence: design doc, dashboard, postmortem links.

## 6. Disagreeing with your manager in a planning meeting

**Situation:** manager proposes spinning up a real database in Docker for every unit test run. You think that will make the suite slow and flaky.

**Coach:** don't argue in the room. Raise it privately as a question, bring data, offer an alternative, then disagree and commit.

**Words, after the meeting:**
> Quick question on the DB-in-Docker plan, I might be missing context: I measured it on my branch and the suite went from 40s to 6 min, and 2 of 20 runs flaked on container startup. Would it work to keep unit tests on an in-memory fake and run the real-DB tests only in the integration stage? If you still prefer the original plan, I'm happy to go with it.

If overruled, commit fully. Don't relitigate it in standup.

## 7. Too many requests

**Situation:** three people asked you for help today, your #1 (the export feature) slipped, and you're working evenings.

**Coach:**
1. Protect the #1 priority. Say "yes, but", give pointers instead of solving, timebox help to 10 minutes.
2. Take the full list to your manager and ask what to drop.
3. Log the help you gave in the brag doc.

**Words:**
> Yes, I'd like to help, BUT the export feature is my #1 this week. Here's the runbook section that covers it. If it's still stuck tomorrow afternoon, ping me and we'll pair for 15 min.

**To your manager:**
> I'm overcommitted: export (due Fri), two review requests, the on-call follow-up, and Sam's data question. Which can move or go to someone else?

## 8. "Should I switch jobs?" (14 months in)

**Coach:** don't decide while angry. Run the checks: Have I learned something significant in the past three months? Is someone challenging me daily? Is there next-level work available? Is my manager investing in me?

- **Learning and the manager is investing** → stay and ask for a stretch project.
- **Growth blocked** (no next-level work, vague promo deferrals twice) → try an internal transfer, then look outside, with the next job lined up.
- **Toxic and unfixable** → plan an exit without shame.
- **Just bored for a week** → that's coasting; change the work first.

At 14 months, a switch early in your career is normal, but staying until your decisions play out builds judgment. See `references/learning-and-growth.md` §8.
