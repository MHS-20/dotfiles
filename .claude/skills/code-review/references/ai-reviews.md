# AI-assisted review: limits to respect

This skill is usually run by an AI agent, so it inherits the known limits of AI reviewers. [LGTM ch. 13]

## What an AI review is good for

- A consistent, tireless first pass: smells, missing tests, obvious security problems, PR summaries. [LGTM ch. 13]
- Letting the author be their own first reviewer before a human looks. [LGTM ch. 13]
- Helping a reviewer put a vague concern into words. [LGTM ch. 13]

## Limits, and what to do about each

| Limit | What to do |
|---|---|
| **Missing domain context.** A "vulnerability" may already be mitigated elsewhere, and code that's slower but more readable may be deliberate. | Before flagging, search the surrounding code for mitigations. Phrase uncertain findings as `question:`, not `needs change:`. |
| **Missing intent.** A valid change may be meant to merge later, such as a migration waiting on prerequisites or scaling for a peak event. | Never imply a PR is ready to merge or auto-merge it. Merging stays a human decision. |
| **False positives and negatives**, especially with new frameworks or rare edge cases. | Say how confident you are. List what wasn't checked under "Open questions". |
| **Hallucination**, e.g. suggesting the same code as the "fix", or inventing APIs. | Check every suggested fix against the actual code and the actual library API (see never-guess). |
| **Partial input.** PR-summary tools may cover only the first ~30 files of a large PR. | Say which files were actually read. Never summarize unread files. Prefer small PRs. [LGTM ch. 13] |
| **"The bot reviewed it, so I'm done."** | An AI review is a starting point. A human validates each finding (flagged ≠ valid) and spends the saved time on higher-level issues. [LGTM ch. 13] |
| **Over-reliance** erodes the human's own reviewing skill. | When the user is the reviewer, frame findings as points for them to check, not verdicts. Leave architecture, maintainability and fit with project goals to their judgment explicitly. |

## Data

Don't send proprietary code to external AI review services without the user's agreement. [LGTM ch. 13]

Reviewing code that an agent *wrote* (as opposed to AI acting as reviewer) → **agentic-engineering** `references/reviewing-agent-output.md`, `checklists/agent-pr-review.md`.
