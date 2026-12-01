# Communication and community

Workplace writing in general → **work-coach** `references/writing-and-communication.md`. Review-comment tone in general → **code-review** `references/writing-comments.md`. This file covers async, public communication with strangers in a project.

Contents: 1 Gratitude · 2 Writing for async strangers · 3 Giving feedback on someone's issue or PR · 4 Conflict (NVC) · 5 Answering questions · 6 Inclusion and norms · 7 Language

## 1. Gratitude

- **Thank maintainers specifically, in issues and PRs.** "The more specific the 'thanks', the more impact it seems to have." "Appreciation and respect are the currencies of open source." [HtOS Why do projects need contributors?; HtOS What makes a good pull request?]
- **Thank people who file issues, even ones you close.** They spent effort. Validating it keeps them around. [HtOS Giving feedback on feature requests]
- **Treat maintainers' time as donated.** Maintainers give "free emotional labor" as well as free code. "The owners of these projects have lives too." [HtOS Navigating conflict; SSSE ch. 5]

## 2. Writing for async strangers

- **Make requests explicit.** Not "I see you don't have a new line at the end of your file" but "Please add a new line at the end of your file." *Why:* async readers can't tell an observation from a request, which costs a full feedback cycle (often days). [HtOS Giving feedback on feature requests]
- **State uncertainty openly:** "...but I'm unsure. Maybe someone else can verify." [HtOS Giving feedback on feature requests]
- **Show what you tried before asking.** "I've searched this term and found <link>, but I'm still unsure." *Why:* it shows you're not being lazy, and tells them where you're stuck. [HtOS Responding to comments]
- **Make each message complete enough to act on without a follow-up:** versions, commands, links, what you need from them. (Reviewer judgment, consistent with the time-asymmetry point in [HtOS Reproducing bugs].)
- **Echo back your understanding when a thread was hard to follow:** "I researched and found <link>. It looks like ... Is that right?" *Why:* if it confused you, it confused others, maintainers included. [HtOS Giving feedback on feature requests]
- **Have a draft tone-checked when nervous:** "gentle blows from an archeologist's hand-held hammer ... rather than a massive sledgehammer". [HtOS Reproducing bugs]

## 3. Giving feedback on someone's issue or PR (as a non-maintainer or maintainer)

Checklist: [HtOS Giving feedback on feature requests]
1. **Restate the problem in your own words.** If you can't, ask ("What problem were you having that led you to identify this as a possible change?").
2. **Validate (or not) the opportunity separately from the implementation:** "You've described a very valid pain point, and I feel strongly that we should solve this somehow."
3. **State direction *and* strength, with evidence.** Link the reason ("What's so bad about in-line CSS"). Hold strong opinions "weakly held" and invite the use case ("Could you share your use case where this feature would be helpful?").
4. **Weigh impact against maintenance:** high impact + low maintenance = yes; low + high = no; the rest are maybes.
5. **Offer alternatives,** especially ones that lower the maintainer's burden (an app-level helper instead of a framework option).
6. **Ask for explicit changes.**
7. **Thank them.**

- **Your goal is to move it forward, "not to add blockers".** [HtOS Giving feedback on feature requests]
- **Don't imitate a terse, overworked maintainer.** Showing up as a "whole contributor" with time to explain is part of your value. [HtOS Project research exercises]
- **Never write a mean review on a public PR.** *Why:* a first-time contributor who gets one "will likely not contribute again", and the whole project looks unwelcoming. [LGTM ch. 7] General comment-writing rules → code-review `references/writing-comments.md`.

## 4. Conflict: Non-Violent Communication (NVC)

**Observe** what you saw → **Emote** how it made you feel → **Need** what you need (not tied to a specific action) → **Request** a specific action ("a request is not a demand"). [HtOS Navigating conflict]

- **Use NVC when you're "revved up",** typically after "Why don't you just", "You can simply", "This is taking forever". [HtOS Navigating conflict]
- **Separate intent from action:** "If they're intending to be rude, I shut it down. If the injury was an accident, they will usually apologize." Genuine people apologize. Trolls double down, so disengage and point to the code of conduct. [HtOS Navigating conflict]
- **Avoid the flame-war moves:** "no true Scotsman" ("From the people that actually use [library name]"), mischaracterizing the other side, name-calling, "keep politics out", claiming a change is "not going to accomplish anything" as if it were fact ("State your opinions as opinions"), "get over yourself". [HtOS Navigating conflict]
- **Disagree with the content, never the person:** "I disagree with certain parts of that answer, and let me try to explain why", never "That's a stupid answer". [OYTC ch. 4]
- Script for the "It is simple, you just…" reporter: `examples/scripts-and-scenarios.md` §6.

## 5. Answering questions (issues, forums, chat)

- **Every answer carries at least one helpful link, plus why it applies to their case.** "If you respond to a forum post with 'read the <freaking> manual,' then you are an unhelpful jerk." Never say "You can Google that." [HtOS Documenting unfamiliar code; OYTC ch. 3]
- **If the docs you'd link don't answer the question, fix the docs.** That's a contribution. [HtOS Documenting unfamiliar code]
- **Post back what you learned.** When you settle a question that has conflicting answers across forums, link the canonical fix from those threads. When you answer your own question, post the answer. [HtOS Documenting unfamiliar code; SEG ch. 3]

## 6. Inclusion and norms

- **Advocate for a code of conduct** (the Contributor Covenant is the common default) **and model the norms yourself.** A CoC is only the "law". Behavior is shaped also by norms (how you act), architecture (moderation features you build) and market (which projects get your time). [HtOS See yourself as a contributor]
- **Don't assume meritocracy.** Under-represented contributors do more work for the same recognition. Notice who's missing and who gets talked over. [HtOS See yourself as a contributor]
- **Don't gatekeep newcomers** in forums, chats or reviews. [SSSE ch. 5]

## 7. Language

- **Many contributors aren't native English speakers.** "Be gentle when critiquing someone else's language". Avoid colloquialisms and inside jokes in anything important. [HtOS Documentation descriptions]
- **If English isn't your first language,** ask a trusted ally to proofread. When words fail, "code is highly effective at communicating ideas". [HtOS Documentation descriptions]
