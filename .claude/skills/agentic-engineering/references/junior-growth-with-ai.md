# Junior growth with AI

How an early-career engineer keeps learning while an agent writes the code they used to learn from. General career strategy, learning plans, debugging method and brag docs → **work-coach** (`references/learning-and-growth.md`, `references/debugging-process.md`). Owning an AI-written codebase you must defend → the **own-the-project** skill.

Format: **Rule** → *Why* → [source]. Quotes are verbatim.

Contents: 1. The knowledge paradox · 2. Habits that keep you learning · 3. Practice without the net · 4. Learning with the agent · 5. Skills that grow in value · 6. Disagreements and Apply lines

## 1. The knowledge paradox

- **AI helps experienced developers more than beginners:** seniors "accelerate what they already know how to do, while juniors try to use it to learn what to do". Juniors tend to accept outdated or wrong solutions, miss security and performance issues, struggle to debug AI code and "Build fragile systems they don't fully understand". [BVC Preface]
- **You can't catch an agent's mistake without the foundation:** "You cannot review a design well, or notice when an agent's output looks right but is actually wrong, until you have done that hands-on work yourself for a while." [AINSE ch. 1]
- **The "two steps back" trap is worst without mental models:** fix one bug, get two; "whack-a-mole with code you don't fully understand." [BVC ch. 3]
- **The market expects more of juniors** (fewer roles; postings asking for "six months of experience and expert-level AI skills"), and the skills that make a senior matter more, not less. [AINSE ch. 1]

## 2. Habits that keep you learning

- **Read every AI answer until you could have written it:** "read it until you understand why it works and could have written it yourself. Done for a year, that one habit turns the agent from a shortcut into a tutor." [AINSE ch. 1]
- **"Use AI as a tutor, not just an answer vending machine":** ask why it chose an approach, have it explain line by line, read the docs it relied on. [BVC ch. 4]
- **Dissect, don't consume:** move "from just consuming solutions to creating understanding" — ask how you'd have arrived at the solution. [BVC ch. 4]
- **Debug AI bugs yourself before asking it to fix them;** step through, add prints; "Consider AI suggestions as hints, not final answers." [BVC ch. 4]
- **Write the tests yourself, or at least decide what to test:** "You might even use the AI to help write tests, but you define what to test." [BVC ch. 4]
- **Refactor AI output as if a peer wrote it** (split the 50-line function, rename vague variables); maintainability is in the human 30%. [BVC ch. 4]
- **Outline the solution in plain English before asking for code;** "prompting well is often a proxy for understanding the problem well." If you can't get the AI to do what you want, clarify your own understanding first. [BVC ch. 4]
- **Use review feedback on your AI code to learn the pattern** ("this function isn't thread-safe"); AI review feedback is a fast learning loop if you read the reasoning, not just apply the fix. [BVC ch. 4; GAISD ch. 3]
- **Think in likelihoods:** the tools "do not give the same answer twice, and they are sometimes confidently wrong." [AINSE ch. 1]
- **Learn an agent's blind spots on low-stakes work first:** "sometimes it confidently writes something subtly wrong. Learning to catch that is key." AI follows patterns but "if the pattern itself or architecture is wrong for the problem, only a human can usually tell". [ESE ch. 12]
- **Precise specification is the durable skill:** "We programmers will become the lawyers of AI". [CC2 ch. 17]
- **The domain still has to be learned** (e.g., DevOps): "there's no getting away from ramping up". [FDSD ch. 11]

## 3. Practice without the net

- **Schedule AI-free work** (an "AI-free day" or periodic "AI detox") so problem solving and debugging stay yours; it also makes you better at directing the AI. [BVC ch. 1, ch. 4]
- **Reach for harder problems; learn tools one layer down** so you can reason from basics when something new breaks; do design and documentation work, not only implementation. [AINSE ch. 1]
- **Learn the fundamentals AI tempts you to skip:** data structures, algorithms, memory, concurrency, databases, networks. "when the AI's output is wrong or incomplete, you need your own mental model to recognize and fix it." [BVC ch. 4]
- **Take extra coursework on programming basics in your first year** and learn in team huddles with seasoned engineers. [AIAP ch. 1]

## 4. Learning with the agent

- **Pair with a senior on the agent, not just on the code:** the senior teaches "when to trust the output, when to rewrite it, and when to throw the prompt away and start over" — "the new form of apprenticeship". [AINSE ch. 1, ch. 10]
- **Use the agent to learn a new stack by building something real,** with progressively specific questions and comparisons to a language you know ("I know how to use loops in C++. Can you show me how loops work in Python for comparison?"). [AIAP ch. 8]
- **Ask the agent to explain unfamiliar code and the repository** (structure, where a component is defined) when onboarding. [AINSE ch. 1; AIAP ch. 5]
- **Ask for an analogy or example when a concept doesn't land.** [AIAP ch. 3]
- **Managing agents early is fine if the fundamentals keep growing:** juniors "need to learn ... the fundamentals and not treat the AI as a crutch." [BVC ch. 11]

## 5. Skills that grow in value

- **Problem decomposition, first-principles reasoning, communication** (explaining clearly to people and to an agent). [AINSE ch. 1]
- **Specifying:** turning a vague request into testable acceptance criteria. [AINSE ch. 1, ch. 5]
- **Reviewing and verifying:** spotting the wrong line in an otherwise correct PR; testing; debugging methodically. "if you catch a bug that the AI introduced, you just did something the AI couldn't". [AINSE ch. 1; BVC ch. 4]
- **Working well with agents itself:** managing context, shaping the environment, steering. [AINSE ch. 1]
- **Interpreting AI code for subtle security and logic flaws, performance and maintainability;** raw syntax and boilerplate are the exposed skills. [GAISD ch. 8]

## 6. Disagreements and Apply lines

| Debate | Apply |
|---|---|
| Use AI as much as possible to learn faster (AINSE ch. 1) vs. AI-free practice (BVC ch. 4) | Default to AI with the *could I have written it?* habit; keep a weekly AI-free block for debugging and small builds. |
| Juniors start by managing agents (BVC ch. 11) vs. juniors must do hands-on work first (AINSE ch. 1) | Delegate boilerplate, but write and debug the core of each feature yourself until you can predict what the agent will get wrong. |
| Skill atrophy is a fair worry for seniors too (AINSE ch. 10) | Seniors keep deliberate practice on the risky parts they review; the team protects that time. |
