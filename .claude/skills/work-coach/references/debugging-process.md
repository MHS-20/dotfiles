# Debugging process

Code-level bug-fix rules (failing test first, read the error, suspect your own change, `git bisect`) are in **code-quality** `references/pragmatic-principles.md` "Fixing a bug". Test design is in **testing**. This file is the personal method and mindset, owned here (Code Complete ch. 23).

Contents: 1 Why method matters · 2 Anti-patterns · 3 The scientific method · 4 Stabilize · 5 Locate · 6 Fix · 7 Time boxes and brute force · 8 Psychology · 9 Tools · 10 Checklist

## 1. Why method matters

- **Good and poor debuggers differ by 10–20×.** In Gould 1975, the fastest three averaged 5.0 minutes, missed 0.7 defects and put in 3.0 new ones; the slowest three took 14.1 minutes, missed 1.7 and put in 7.7. The best found everything and introduced nothing. [CC ch. 23]
- **Every defect is a chance to learn** about the program, the kinds of mistakes you make, your code's readability, and how you solve and fix problems. [CC ch. 23]
- **"There are no random bugs, there are only bugs."** Software is deterministic. "Intermittent" usually means initialization, timing or a dangling pointer. [SSSE ch. 2; CC ch. 23]

## 2. Anti-patterns

- **Guessing:** scattering prints, changing things "until something seems to work", keeping no backup or record of changes. [CC ch. 23]
- **Fixing the symptom:** `if (client == 45) sum += 3.45` piles up special cases and fails tomorrow. [CC ch. 23]
- **"Voodoo programming":** changing −1 to +1 at random. Being wrong about a change "should leave you astonished." [CC ch. 23]
- **Superstition:** blaming the compiler, the machine or the library. "If you have a problem with a program you've written, it's your fault." Assuming that also makes you more credible. [CC ch. 23]
- **Archaeology:** "digging randomly and hoping to stumble upon artifacts." [ESE ch. 2]
- **Starting with a solution in mind:** your questions will be shaped to prove that theory. [SSSE ch. 2]
- **"It fixed itself":** "There is no such thing as a bug that fixes itself." Find out what changed. [SWEG ch. 26]

## 3. The scientific method of debugging

1. **Stabilize** the error: make it happen reliably.
2. **Locate** the source: gather data, form a hypothesis, design a test or inspection, prove or disprove it.
3. **Fix** the defect.
4. **Test** the fix.
5. **Look for similar errors.**

[CC ch. 23; ESE ch. 2]

## 4. Stabilize

- **Gather evidence first:** "What are the exact symptoms? Can you reproduce the problem consistently? What changed recently?" [ESE ch. 2]
- **Get reproduction details from the reporter.** An email exchange revealed the user's 5 a.m. timing. "You can't solve a bug if you can't reproduce it 100% of the time." [SSSE ch. 2; SWEG ch. 7]
- **Narrow the test case until changing any aspect of it changes the behavior.** Hypothesize which factors don't matter, vary them, and drop the ones that don't affect it. [CC ch. 23]
- **Can't reproduce it?** Add logging, ask for more info, replicate the user's configuration. [SWEG ch. 7; CC ch. 23]

## 5. Locate

- **Form a specific hypothesis:** "the authentication token is expiring before the API call completes", not "something's wrong with the login". [ESE ch. 2]
- **Use all the data.** If some data doesn't fit, ask why rather than discarding it. Refine the hypothesis until it explains everything. [CC ch. 23]
- **Triangulate:** reproduce it several ways, and run a nearby case that should *not* fail. [CC ch. 23]
- **Negative results count.** They narrow the search. [CC ch. 23]
- **Brainstorm several hypotheses** before chasing the first. Keep a notepad list of things to try. [CC ch. 23]
- **Narrow the region by binary search** (breakpoints, disabling halves). Expand it if the bug isn't where you were sure it was. [CC ch. 23]
- **Check recently changed code:** run the old version, diff it, read the log, `git bisect` (small commits make bisect work). [CC ch. 23; ESE ch. 2]
- **Suspect code that has had defects before.** [CC ch. 23]
- **Exercise the code in a unit test** to isolate it. [CC ch. 23; SWEG ch. 9]
- **Ask "why" until you reach the root cause** (the RCA "five whys"): why it happens, how to solve it, how to prevent it. [SSSE ch. 2]
- **Keep debugging notes:** observations, tests, dead ends. "Cognitive offloading". Engineers have solved bugs by rereading their notes. [ESE ch. 2]
- **Talk it through** ("confessional debugging"). The explainer often solves it mid-sentence ("Thanks, Jennifer"). [CC ch. 23; SWEG ch. 12; PP Tip 61]

## 6. Fix

- **Understand the problem before fixing it,** well enough to predict when it occurs. Also understand the code around it ("a few hundred" lines). [CC ch. 23]
- **Confirm the diagnosis** and rule out competing causes. [CC ch. 23]
- **Relax. "Never debug standing up."** More than 50% of first fixes are wrong. [CC ch. 23]
- **Save the original first, then make one change at a time.** [CC ch. 23]
- **Fix the cause, not just the symptom.** [CC ch. 23; ESE ch. 1]
- **Check the fix** against the same triangulation cases, ideally with someone else, and rerun the regression suite. [CC ch. 23]
- **Add a test that exposes the defect.** [CC ch. 23; ESE ch. 2]
- **Look for similar defects.** "If you can't figure out how to look for similar defects, that's a sign that you don't yet completely understand the problem." [CC ch. 23]
- **Write down gotchas** (the two-hour SSL issue) as a comment or wiki entry. [ESE ch. 2]
- **Think long-term:** how to stop it recurring (a test) and how to detect it fast next time (monitoring). [SWEG Part III intro]

## 7. Time boxes and brute force

- **Set a maximum time for quick-and-dirty debugging.** Past it, switch to a method guaranteed to work. "How often have you spent two hours debugging code that took only 30 minutes to write?" [CC ch. 23]
- **Before a hard bug, ask:** "If I get stuck… is there some way that I am guaranteed to be able to fix the problem?" [CC ch. 23]
- **Brute-force options:** full review of the broken code, rewrite the section, a debug build, the pickiest warning level, a unit harness, an overnight test suite, stepping through, instrumenting, another compiler or environment, replicating the user's machine, integrating in small pieces. [CC ch. 23]
- **Persistence when stuck is mostly stubbornness.** Give up on a bug after about 15 minutes of no progress and try another approach, come back later, or rewrite. [CC ch. 33]
- **Take a break when anxiety starts.** "The onset of anxiety is a clear sign that it's time to take a break." [CC ch. 23; PP Tip 81]
- **Ask for help** following `stuck-and-asking-for-help.md`. Ask to pair with a strong debugger and watch how they work, and pair with each teammate once. [SWEG ch. 9]

## 8. Psychology

- **"Psychological set":** you see what you expect (`SYSTSTS` vs `SYSSTSTS`, an unbraced `if`). [CC ch. 23]
- **Mental slicing speeds you up but can slice away the defect.** Back up when you're stuck. [CC ch. 23]
- **Ego says your code is fine.** Assume the error is yours. [CC ch. 23, 33]
- **Patience is required, not a sign of being junior.** [SSSE ch. 1]

## 9. Tools

- **Master the debugger:** conditional and exception breakpoints, watchpoints, evaluating expressions, drop-to-frame. It beats "change and run and hope it works". [SWEG ch. 9; ESE ch. 2]
- **Without a debugger:** logs, paper debugging (then confirm with the debugger), tests. [SWEG ch. 9]
- **Compiler and linters:** pickiest warning level, warnings as errors, understand each warning. [CC ch. 23, 33]
- **Profiler:** it can reveal defects as well as bottlenecks. [CC ch. 23]
- **AI:** paste logs or stack traces to brainstorm hypotheses, then verify each one. [ESE ch. 2]
- **Disagreement:** Mills called debuggers a crutch. CC: "The debugger isn't a substitute for good thinking. But… thinking isn't a substitute for a good debugger either." **Apply:** think first, then use the tool to test the hypothesis. [CC ch. 23]

## 10. Checklist

- [ ] Reproduced reliably, with a minimal case
- [ ] Specific hypothesis that explains all the data
- [ ] Proved it with a test or inspection, and ruled out alternatives
- [ ] Understood the cause before changing code; one change at a time
- [ ] Fixed the cause, not the symptom
- [ ] Added a failing-then-passing test; reran the suite
- [ ] Searched for similar defects
- [ ] Wrote down the gotcha and the lesson (what made me slow? how could I have prevented it?)
