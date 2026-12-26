# Team practices

Shared standards, review norms, disclosure, policy, adoption and measurement when a team develops with agents. Leading the adoption program and team shape → **tech-lead-coach** `references/technical-direction.md` §6–7. PR process → **code-review**. CI/CD → **devops-sre**. License compliance and data protection depth → **security-audit**.

Format: **Rule** → *Why* →. Quotes are verbatim.

Contents: 1. Licenses aren't adoption · 2. Standardize the shared harness · 3. Review norms for agent work · 4. Coordination · 5. Policy: data, IP, tools · 6. Adoption · 7. Measuring · 8. Disagreements and Apply lines

## 1. Licenses aren't adoption

- **"We bought the licenses for AI tools, but nothing really changed."** "Scaling AI-native engineering is not a tooling problem–it's a people-and-standards problem."
- **Speeding up coding alone has a low ceiling:** coding and testing are ~25–35% of the lifecycle, so 2× coding ≈ 15–25% overall; the bottleneck moves to decisions and review.
- **"AI is a mirror and a multiplier"** (DORA 2025): it amplifies a healthy team and makes a fragmented one "break faster".
- **Team-scale failure modes:** tool fragmentation, *silent divergence* (two engineers' agents resolve one vague spec two ways), trapped knowledge (good prompts die in private chats).

## 2. Standardize the shared harness

- **Standardize what touches shared work** — the coding agent(s), shared context files, verification gates, the spec workflow; leave editors and personal prompt style free. "The real stack is the shared context".
- **Check the harness into the repo:** CLAUDE.md/AGENTS.md, path-scoped rules, shared skills and scripts, subagent definitions, approved MCP/tool list, permission settings ("Share approved permission configurations through version control"). "Your specs, rules files, and MCP server configurations are the durable artifacts; the assistant on top is interchangeable."
- **Organize rules as a tree:** org base → language → framework → project, with cross-cutting branches (testing, observability, infra).
- **Someone owns the shared stack** (platform team or tech lead): defaults, arguments, pruning.
- **Feed the harness right after a change works:** should this become a shared rule, skill or check? "Promote method and principle, not one-off implementation details."
- **Sanction experiments** (time, small budget, short write-up) "on the edges, not on production-critical paths or the shared config", so the standard doesn't become a cage people work around in secret.
- **Share prompts that worked** (a prompt repository, a README "AI Usage Tips" section); re-tune shared prompts when the model changes.

## 3. Review norms for agent work

- **All code gets the same review, whoever or whatever wrote it;** the developer who delegated the task owns the PR and reviews it first; at least one teammate reviews AI-heavy PRs too.
- **Never skip human review because a bot reviewed it** (complacency: AI feedback "leaves them feeling less urgency to review their peers' code").
- **Juniors verify before handing over;** seniors push back on raw AI output *thrown over the wall*.
- **Path gate + CODEOWNERS for high-risk areas;** log reviewer/scorer overrides and tune from them; climb the trust ladder (shadow → advisory → autonomous on low-risk paths) and keep critical paths at "a firm no".
- **Review respectfully:** "This part seems to have a security issue—likely an oversight from the AI suggestion; let's fix it." (etiquette → code-review)
- **Keep docs in the PR that changes behavior** (doc discipline → doc-corpus).

## 4. Coordination

- **Say in stand-up what you'll generate** so two people don't each generate a `formatDate`.
- **Assign streams, not single stories:** agent-speed stories finish in hours and adjacent ones collide in the same files; "Pick the assignment unit to match how the code is organized, not how the tracker is organized."
- **Review specs together, live, at design altitude** to prevent silent divergence.
- **Ticket → agent flow keeps a human gate:** a lead approves the ticket for AI; a human reviews, tests and closes. Link tickets and specs; don't duplicate.

## 5. Policy: data, IP, tools

- **Follow your company's AI-tool guidelines;** keep a vetted tool list (approve new tools and MCP servers centrally, make the approved path the easy one).
- **No confidential data, PII or production details in prompts;** use training opt-outs or self-hosted options for sensitive code; know whether a tool trains on your code.
- **Treat AI output as possibly licensed:** search unusual verbatim-looking output, keep attributions, scan licenses; "When in doubt, leave it out." Check an open-source project's contributor policy before submitting AI-generated patches (→ open-source).
- **Non-engineers explore and propose; engineers own the build:** "Nonengineers explore and propose. Engineers still own the real build, the verification, and everything that reaches production." Widen code access only inside the same tool and data rules.
- **Keep a short log of AI-usage decisions** ("We tried AI for module X, but it tended to produce too much duplicate code, so we wrote that part manually").
- **Disclose honestly with clients:** "all AI-generated code was rigorously reviewed and tested to meet our quality standards."
- **Label agent PRs and keep the transcript as a "flight recorder"; announce scheduled agents** so nobody meets "nightly ghost commits".
- **Allowlist the repositories where AI may operate and blocklist sensitive modules;** opt out of vendor training.
- **Cap usage costs** (per-token billing can run away).

## 6. Adoption

- **Run the AI-Native Team Canvas once per project (60–90 min, answer only from what you already do):** north star; use cases by verifiability and risk; roles ("Which decisions must never be delegated? Who owns incidents caused by AI-assisted work?"); context and specs; tooling; verification and delivery safety; security and governance; metrics and learning. Outputs go into AGENTS.md, specs and tickets. Checklist → `checklists/team-adoption.md`.
- **Classify each gap:** skill gap (fix with enablement, pairing) or system gap (fix with a standard, ritual or artifact).
- **Pair on the agent, heavily, in the first weeks;** accept a small delivery dip. (→ `junior-growth-with-ai.md` §4)
- **Treat senior resistance as a signal:** precision on unique systems, skill atrophy, identity. Answer with specs and context that make output reliable, protected practice, and the higher-value work — not "Just use it".
- **Let a small team evaluate tools** (productivity and data protection) before company-wide rollout.
- **Pick tools by real backlog tasks** ("see whether it produces work you would merge"), context control, latency/cost, privacy, auditability and portability; don't spend weeks comparing.
- **Expect slow, uneven uptake:** Shopify ~26% suggestion acceptance; seniors first saw it as "more of a toy".
- **90-day rollout:** days 0–30 tool, policy, baseline, volunteers; 31–60 tip sheet, AI-assisted reviews, one narrow agent pilot, a security checkbox in the PR template; 61–90 compare against baseline, audit merged AI code for bugs, security near-misses and license issues, write the playbook. Run it "as a scientific experiment rather than a leap of faith".
- **Argue with recent evidence, not hype** ("use sources from the last 12 to 18 months"); vendor studies need "a grain of salt" (GitHub 55% faster vs. Uplevel: no significant gain "but it did result in 41% more bugs").

## 7. Measuring

- **Don't measure seats, AI-written lines or acceptance rate;** high adoption produced PRs ~50% larger with more bugs and rework (Faros 2026). Don't trust self-reported speed.
- **Measure practice use** (specs written, gates used, shared rules reused), **outcomes** (cycle time, escape and revert rates, change failure rate, human minutes per PR — "Watch these numbers together, never alone") and **culture** (people share what works). DORA 2025 links AI adoption to lower stability "unless you have strong tests and safety nets".
- **Track whether accepted AI changes survive review** (Accenture: "88% of those changes sticking even after code reviews").
- **Read acceptance rate as a symptom, not a target:** ~5% means bad prompts or wrong tasks; "If it's 60%, that might actually be a red flag that people are overly trusting of it". Track production stability alongside speed.

## 8. Disagreements and Apply lines

| Debate | Apply |
|---|---|
| Paste standards into every prompt vs. memory files | Standards live in the repo's memory/rules files; prompts carry the task-specific context. |
| Mandate a tool vs. let engineers choose | Standardize the default and the shared harness; allow sanctioned experiments at the edges. |
| "Four engineers can deliver what used to take ten" | Top-end anecdote; plan on the 15–25% coding-only ceiling until your own cycle-time and escape data say otherwise. |
| Spend the multiplier on headcount cuts vs. quality | Leadership call (→ tech-lead-coach); the engineering case is to spend it on tests, debt and reliability. |
| 55% faster (GitHub, cited by ESE ch. 13) vs. no significant gain and 41% more bugs (Uplevel, FDSD ch. 11) | Measure your own baseline and outcomes; treat vendor numbers as marketing. |
