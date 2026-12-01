# Agent permissions baseline (Claude Code example)

A starting point for a project's shared `.claude/settings.json`. Product syntax as of 2026-12 (Anthropic permissions docs); adapt to your tool. Rules are evaluated deny → ask → allow; "An allow rule can't carve an exception out of a deny rule." Bash rules are not a security boundary — for real isolation use the sandbox or a container/VM. Sources: Anthropic permissions, security, best-practices; AINSE ch. 4; ESE ch. 13.

```json
{
  "permissions": {
    "allow": [
      "Bash(make check)",
      "Bash(npm run *)",
      "Bash(git status)",
      "Bash(git diff *)",
      "Bash(git commit *)"
    ],
    "ask": [
      "Bash(git push *)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)",
      "Read(./secrets/**)",
      "Bash(git push --force *)",
      "Bash(rm -rf *)"
    ]
  }
}
```

Policy around it:
- Allowlist read-only and routine local commands; ask for side effects outside the repo (push, deploy, DB writes, messages, network fetches).
- Bypass/skip-permissions mode only inside a disposable container or VM.
- MCP servers: none by default; add per need with least-privilege tokens; never commit tokens.
- Unattended runs: sandbox branch, turn/step/time cap (e.g., 30 min or 50 steps), allowed directories, no deploy or destructive actions, main protected by a branch rule.
- Audit regularly; share the file through version control.
