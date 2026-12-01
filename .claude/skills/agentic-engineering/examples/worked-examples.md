# Worked examples

Contents: 1. Same task, two engineers · 2. Vague vs. specified request · 3. Plan review catches a cursor choice · 4. Spec for a cache · 5. Tuned reviewer prompt · 6. Reviewing an agent's login route · 7. Ralph loop with caps · 8. Brownfield implicit contract · 9. Delegate or write it yourself · 10. Spike, then spec

## 1. Same task, two engineers [AINSE ch. 1]

Task: rate-limit payment initiation to 10 per minute per user.

- **A** prompts "Add rate limiting to the payment endpoint, max 10 requests per minute." The agent keys on client IP and adds a Redis client; its tests pass; A merges. Three days later: corporate users behind one NAT are blocked; a fraudster rotates IPs. "The implementation was technically correct for the problem as stated. The problem was never stated correctly."
- **B** writes 10 minutes of notes first: key on `user_id` from the existing auth middleware (corporate NAT users); exempt idempotent retries with the same idempotency key; emit the metric format from the conventions doc; use the approved cache wrapper. B reviews against the notes, finds a gap (key present but previous request failed), updates the spec, reruns, merges.
- Cost: 10 extra minutes vs. "an incident, a rollback, and a day of remediation".

## 2. Vague vs. specified request [BVC ch. 2]

- Vague: *Why isn't my mapUsersById function working?* → generic tips.
- Specified: language, purpose, sample input `[ {id: 1, name: "Alice"} ]`, the exact `TypeError: Cannot read property 'id' of undefined`, the code, and the expected output → the agent finds `i <= users.length`.

## 3. Plan review catches a cursor choice [AINSE ch. 5]

Request: cursor pagination for `GET /api/orders`. Plan mode returns five file changes and asks: cursor on order ID (opaque, stable) or `createdAt` (sortable, possibly duplicated)? The reviewer answers the question and adds the missing API-docs update — "at the cost of a sentence or two, rather than after it writes 200 lines of code."

## 4. Spec for a cache [AINSE ch. 5]

Bad: *Add a caching layer to improve performance.*

Good:
```markdown
## Goal
Cache /api/products by category to cut DB load at peak.
## Constraints
- Existing in-process cache (node-cache); no new infrastructure
- TTL 5 minutes; key = category ID (not the query string)
- Invalidate on the existing product.updated event
## Acceptance Criteria
- First request hits the DB; repeats within TTL hit the cache (verifiable in logs)
- product.updated invalidates that category within 1 second
- Hit/miss ratio visible on existing dashboards
## Out of Scope
- Distributed caching; other endpoints; cache warming
```
Each line removes a decision the agent would otherwise take from its training data.

## 5. Tuned reviewer prompt [AINSE ch. 8]

```
# Role
Senior backend reviewer for our payments service. Review the diff. Only raise issues that matter.
If the PR is solid, say so and stop. Do not invent problems.
# Our conventions
- Money is integer cents, never floats.
- Every external call has a timeout and a retry policy.
- DB access only through the repository layer; no raw SQL in handlers.
# Past incidents
- INC-204: missing idempotency key caused double charges → flag non-idempotent payment writes.
- INC-181: unbounded query took down the DB → flag queries without a limit.
# Do not review
- /generated, /vendor, *.snap
# Output
file:line, severity (blocker/warning/nit), one-sentence fix; end with APPROVE or REQUEST_CHANGES.
```
Run it in a fresh session (ideally another model) and filter its findings before acting on them.

## 6. Reviewing an agent's login route [BVC ch. 8]

The agent's first version looks up the user, returns "No such user" or "Incorrect password", and compares `user.password === password`. Review finds: plain-text storage, user enumeration through specific errors, no rate limiting, no failed-login logging. The fix: bcrypt compare against `passwordHash`, a generic "Invalid credentials" for both cases, throttling, and logged failures — plus tests (403 for unauthorized, limiter triggers after N attempts). Mechanics → security-audit.

## 7. Ralph loop with caps [AINSE ch. 9]

```bash
for i in $(seq 1 30); do                        # hard cap
  output=$(cat PROMPT.md | agent)               # fresh context each run
  git add -A && git commit -m "ralph: run $i" --allow-empty
  echo "$output" | grep -q "ALL_DONE" && break  # finish token
done
```
PROMPT.md: read spec and PLAN.md; pick the most important unfinished task; "Search the code first to confirm it is not already done"; implement it fully, "No placeholders"; run its tests and add missing ones; mark it done with notes; commit; one task per run; print ALL_DONE when the plan is complete. Use only for well-specified work with strong automated checks, and watch for stubs and wandering.

## 8. Brownfield implicit contract [AINSE ch. 6]

The agent describes a currency formatter as *returns a string with two decimals*; the spec says the same. In plan review you ask "What callers of this function exist in the codebase, and what behavior do they appear to depend on?" A reporting module parses the string back into a float, so a locale-aware format would break it. Add it to "Observed Behaviors" / "Assumed Contracts" and a characterization test before any change.

## 9. Delegate or write it yourself [AIAP ch. 8; GAISD ch. 1]

- *Add a default timezone to a datetime*: tiny, corner-case-heavy; explaining may cost more than writing it → write it, ask the agent to review.
- A small full-stack app: an agent lost over an hour three times on dependency rabbit holes until told to drop the library; during one debug loop it deleted the app's core OpenAI integration to make a crash go away → constrain early; re-verify required features after debug loops.

## 10. Spike, then spec [AINSE ch. 6]

Question: JSONB column or a separate preferences table? Two-hour spike on `spike/prefs-storage`, question in the first commit. The agent builds both against a schema copy: the table needs three joins and a migration per new preference type; JSONB needs neither. Decision goes into plan.md; the branch is deleted; production work starts clean from a spec.
