# Platform adapters

The canonical skill is each directory's SKILL.md. Platform differences belong in this guide, not cloned variants with conflicting instructions.

| Surface | Recommended handoff | Verify before claiming |
|---|---|---|
| ChatGPT | documented Skills upload or approved instruction text in a specific project | visible skill list and a sample activation; do not assume all modes share capabilities |
| Codex | documented local/user or project skill roots | actual skill discovery; workspace scope, branch and evidence |
| Claude / Claude Code | documented upload or supported skill directory | chat vs Code access and the actual delivered result |
| Gemini | approved Gem instruction template or project prompt when the app lacks portable skill upload | selected account, saved Gem/instructions, actual tool availability |
| Google Antigravity | documented skill directory / Desktop Skills & Rules or supported remote feature | local and remote discovery separately per selected account |

## Optional adapters (not tested)

Duet and Skydive are optional hand-off targets, not integrations of this library. No runtime connection to either has been built or tested here; skip them if you do not already use them.

| Adapter | Hand-off | Verify |
|---|---|---|
| Duet | a clear task brief | access and the actual delivered result |
| Skydive | bounded navigation or settings inventory; no credential changes or unapproved actions | visible account, destination and actual result |

Reference documentation: [Agent Skills format](https://agentskills.io/specification), [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), [Codex Skills](https://learn.chatgpt.com/docs/build-skills), [Claude Code Skills](https://code.claude.com/docs/en/skills), [Antigravity Skills](https://antigravity.google/docs/skills/). Recheck official documentation and product UI as features change.

## Portable prompt adapter

```text
Work Location & Files (مكان العمل والملفات)
Project: <name>
GitHub: <authorized URL/branch/path or not used>
Google Drive: <authorized reference and role or not used>
Task: <one concrete outcome>
Constraints and permission scope:
Inputs / outputs / acceptance checks:
Report: <requested language>; list confirmed results, limitations and next action.
```

No raw account rules, login information, private export links, service tokens or installed third-party plugin files are bundled. This guide does not grant access or modify platform configuration.
