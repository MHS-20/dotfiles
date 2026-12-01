# Sources

Every rule carries a short tag (book + chapter). Exact locations (page, verbatim phrase) live in `TechBooks/_extracts/<book>.md`. **Read by** says who read the text: the main session or an agent. Agents ran one at a time after the main session's books, each from the shared brief `_extracts/_agentic-engineering-brief.md`. The main session checked each agent extract for a triage row per chapter and an end summary, and re-ran every quote by script against its own PDF dump. Locations are printed pages unless the row says PDF pages.

## Books and docs

| Tag | Source | Role | Read by | Format / offset | Chapters used | Skipped (owner or reason) | Extract |
|---|---|---|---|---|---|---|---|
| AINSE | Graziano, *AI-Native Software Engineering* (O'Reilly, Early Release, 4th release 2026-08-18) | primary | main | PDF (calibre; the plan says EPUB), PDF pages, no folios | 1, 3, 5–10 in full; 2, 4 read in full, practice rules only | Preface and ch. 11 not in this release; LLM internals, API, RAG, framework/agent building (ch. 2), MCP protocol and server building (ch. 4) → out of scope; prompt injection as security → security-audit; deploy/runtime/AIOps (ch. 8 layers 3–4) → devops-sre; test design → testing; ADR format → design-decisions; adoption leadership → tech-lead-coach | `ai-native-software-engineering.md` |
| BVC | Osmani, *Beyond Vibe Coding* (O'Reilly, 1st ed., Aug 2025) | primary | main | PDF, printed + 14 | Preface, 1–11 all read; rules from 1–6, 8, 10; skim 7, 9, 11 | tool and model tours (ch. 1, 6, 10) → dated; framework walkthrough (ch. 7); security mechanics → security-audit; deployment → devops-sre; test design → testing; career strategy (ch. 4) → work-coach; AI-product bias/fairness, model cards, legal doctrine (ch. 9) → out of scope; future speculation (ch. 11) | `beyond-vibe-coding.md` |
| AIAP | Taulli, *AI-Assisted Programming* (O'Reilly, Apr 2024) | secondary | agent | PDF, printed + 20 | front matter, 1–10 all read; core 3, 7–9; tool-independent rules from 1–2, 4–6, 10 | LLM internals, RAG (ch. 2–3) → out of scope; tool tours and pricing (ch. 4–6) → dated; market research/brainstorming (ch. 7) → out of scope; refactoring mechanics → refactoring; PR descriptions, AI review → code-review; deploy → devops-sre; test design → testing; PRD/SRS → design-decisions | `ai-assisted-programming.md` |
| GAISD | Pereira, *Generative AI for Software Development* (O'Reilly, 2025) | secondary (low priority) | agent | PDF, printed + 14 | all read; core 1, 3, 4, 6; skim 2, 5, 8 (ch. 8 the most useful) | ch. 7 chatbots → out of scope (building AI systems); tool ratings in every chapter → dated; AI as reviewer → code-review; test design → testing; docs discipline → doc-corpus; data analytics (ch. 5) → out of scope | `generative-ai-for-software-development.md` |
| Anthropic | Claude Code docs (best-practices, memory, sub-agents, security, iam, permissions, common-workflows) and the engineering post "Effective context engineering for AI agents" (2025-09-29) | web | web-fetch agent; quotes checked by the main session against downloaded pages | **fetched 2026-12-03** (code.claude.com) | all listed pages | iam (auth mechanics); summary-only parts of the sub-agents/permissions pages not quoted | `anthropic-claude-code-docs.md` |

## Owned-by chapters routed here

Read by one agent from the PDFs. Extract `_agentic-engineering-owned.md`.

| Tag | Book | Chapters read | Offset | Skipped (owner) |
|---|---|---|---|---|
| CC2 | Martin, *Clean Code* 2nd ed. | ch. 13 "Enter AI", ch. 17 "AIs, LLMs, and God Knows What" | PDF pages (no folios) | rest of ch. 13 → object-design, testing |
| ESE | Osmani, *The Effective Software Engineer* | ch. 12 (AI-collaboration parts), ch. 13 in full, Closing Note, ch. 2 sidebar p. 33, ch. 5 sidebar pp. 48–49 | printed + 16 | hybrid IC/career → work-coach; AI as reviewer → code-review; ADR content → design-decisions; SAST/regulation → security-audit; DORA → devops-sre |
| FDSD | Brikman, *Fundamentals of DevOps and Software Delivery* | ch. 11 (Generative AI section; one rule from Secure by Default) | PDF pages | infrastructureless, platform, IfC → devops-sre; RAG over infra → out of scope; devops-sre keeps one common-mistakes line on AI-generated infra code |
| LGTM | Braganza, *Looks Good to Me* | ch. 13 (author-side rules only) | PDF pages | AI as reviewer → code-review `references/ai-reviews.md` |

## Library and Notion check

- Local library and `DRIVE_BOOKS.txt`: no other book on developing with agents (*AI Systems Performance Engineering* is about building AI systems: out of scope). No book was added.
- Notion root `3466da3fac8580fcb451c097e3aa71a0`: only the *Clean Code* ch. 17 digest is relevant, and it is covered from the PDF.

## Known source issues (not used as rules)

- **AINSE (Early Release):** many typos and markup leftovers ("tihs", "spend give minutes", "TITLE TO COME", `++|++`); dated tool and product details (spring/summer 2026); second-hand vendor and survey numbers (Codex 1M lines, 90.2%, 41–86.7% failure rates, "over 40% of real GitHub issues", Faros, Bain); the 50% effective-window heuristic is the author's rule of thumb; 4 vs. 5 EARS patterns (ch. 3 vs. 7); the deep-research script (ch. 9) passes an unquoted prompt to a shell.
- **BVC:** hype numbers (10–100×, 55%) without method; dated tools and models (2025); "(the capital O stands for memory usage)" is wrong; a garbled few-shot example (ch. 2); "Most modern coding models excel at reviewing their own output" (ch. 1) is contradicted by AINSE and BVC ch. 8; the transfer example debits before checking the balance (fine inside a transaction, but worth a reviewer's note).
- **AIAP:** written for 2023-era chat and autocomplete; several products renamed or gone; untested generated regexes (the date regex accepts 02/31); the AI chooses the methodology and stack without question; vendor productivity numbers.
- **GAISD:** single-run tool reviews; the text says Example 4-1 "fulfills the instructions" while it hardcodes credentials and drops the timeout; calls Claude and GPT-4o "open source LLMs"; inconsistent ratings and user figures; "mid-2024" vs. "mid-2025"; green tests called "a solid confirmation" with no test-gaming caveat.
- **ESE:** attributes SWE-bench to OpenAI (it came from Princeton researchers); acceptance-rate figures are from the autocomplete era; "Sam's day" is fictional. The plan's "printed p. 49" note is actually printed p. 33.
- **CC2:** examples use Grok 3 beta (March 2025) with whole-program regeneration; "LLMs do not reason" rests on one experiment; ch. 13 and ch. 17 disagree on regeneration.
- **FDSD:** 2025 snapshot; the "no citations" claim about AI tools is dated.
- **Anthropic docs:** product syntax, numbers and modes change often (marked *as of 2026-12*); auto mode is probabilistic (a classifier).

## Quote policy

All quoted phrases were checked by script (`qcheck.py`), which normalizes ligatures, all quote marks and line-break hyphens and splits on ellipses. The script ran against the full text of every source: PDF dumps for the books, and for the web pages the downloaded docs with markdown links and emphasis stripped. Own phrases are in italics and unquoted.
