# Security review report: <component / PR / design>

**Appraisal:** <secure as is | secure with suggestions | concerns: fix before release>, reviewed against <standard, e.g. *public internet-facing, handles PII*>.
**Scope:** <commit range / files / design version>. **Not reviewed:** <explicit exclusions>.
**Summary:** <n> Must, <n> Ought, <n> Should. Key positives the design depends on: <e.g. parameterized queries throughout, PKCE flow>.

---

## <ID> <Component>: <bug class> lets <attacker> <impact>

| | |
|---|---|
| Severity | Critical (no login needed, or open sign-up and many customers' data) / High (needs a login, a staff account or internal access) / Medium / Low / Info, by the scale in SKILL.md step 5; <CVSS vector or org metric if used> |
| Priority | Must / Ought / Should |
| Status | confirmed (test/trigger attached) / unconfirmed (reachable, not reproduced) |
| Exposure | anonymous internet / authenticated user / internal network / admin only |
| Location | `path/file.ext:line`, endpoint, config key |

**Attack scenario.** Step by step in plain language: who the attacker is, what they send, what happens, what they gain. No exploit jargon.

**Evidence.** Code excerpt, request/response, config, scanner output (triaged).

**Root cause.** The exact lines and which value needed handling (validation, authorization, encoding) and why it didn't get it.

**Fix.** Concrete change in developer language, with a code sketch. Mention the safer default or library if one exists.

**Variants.** Search done (grep / Semgrep / CodeQL rule) and its results, plus known blind spots of the rule.

**Regression test.** The test that fails before and passes after, generalized beyond the exact input.

**References.** Skill reference file and section; CWE; source book tag.

---

## Recommendations declined (if any)
| ID | Recommendation | Team's reasoning | Consequence if the risk materializes |
|---|---|---|---|

## Accepted risks
| ID | Risk | Reasoning | Invalidating condition | Owner | Expires |
|---|---|---|---|---|---|
