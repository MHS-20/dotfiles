# Issue templates

Use the project's own template if it has one. Map these fields onto it. Sources: [HtOS Reproducing bugs; HtOS Debugging issues; HtOS Giving feedback on feature requests; OYTC ch. 4].

## Bug report

```markdown
**Title:** <Component>: <what goes wrong> when <condition>
  e.g. "url_for: raises 'No route matches' without naming the missing :id key"

Thanks for <project>. <One specific line on what it does for you.>

### What happened
<Actual behavior. Paste the exact error and the relevant stack trace in a code block.>

### What I expected
<Expected behavior, and why: docs link, previous version's behavior, or spec.>

### Reproduction
Repo: <link to a minimal public repo made only for this bug>
```sh
git clone <url> /tmp/repro && cd /tmp/repro
<install command>
<command that triggers the bug>
```
Output:
```
<actual output>
```

### Environment
- <project> version: <x.y.z> (also reproduced on main @ <sha>: yes/no)
- Language/runtime: <version>; OS: <name version>
- Services: <e.g. Postgres 16.2>
- Lockfile: committed in the repro repo

### Notes
- Last version that worked: <x.y.z> (regression?) / never worked
- Bisected to: <commit sha / PR link>, if known
- Related: #<issue> (<why it's related>)
- Workaround I'm using: <if any>
```

Before posting: searched open and closed issues, tried latest release and main, re-ran the repro from a fresh clone.

## Feature request

```markdown
**Title:** <Problem in user terms>, not <your proposed API>
  e.g. "No way to tell which route key is missing from a url_for error"

Thanks for <project>. <Specific line.>

### Problem
<What you were trying to do, what got in the way. A concrete example.>

### Impact
- How often: <e.g. every new contributor on our team hits this>
- How painful: <time lost, incidents>
- Others affected: <links: Stack Overflow, duplicate issues, blog posts>

### Current workaround
<What you do today and why it's not enough. Be honest if it's easy.>

### Proposal (optional)
<Sketch of a solution; alternatives considered; what it would cost to maintain.>
Precedent: <similar merged change, if any>

I'm happy to send a PR if this direction sounds right. / I can't implement this myself.
```
