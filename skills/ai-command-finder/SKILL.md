---
name: ai-command-finder
description: Use when the user asks which skill, plugin, connector, command or shortcut in the current AI interface does something, and recommend it without executing. Not for checking the tools a project needs (use existing-tools-audit) or running shell work (use terminal-first-workflow).
---

# AI command finder

1. Identify the actual platform, signed-in context and surface (web, desktop, CLI or remote). Distinguish skill, plugin, connector, model, command and keyboard shortcut.
2. Inspect the visible picker or current official product documentation before naming an exact command. A cached inventory is not proof of current access; do not treat CLI commands as web commands or assume slash menus are available.
3. Explain a verified option, location, effect, and one copy-ready example. Offer a simpler fallback or say no skill is needed. If availability is unknown, label it unknown.
4. Distinguish read-only actions from execution, project changes, scheduling, sending data, and spending. This skill recommends only; do not invoke anything or change settings without authorization.
5. For multiple agents, use parallelism only for independent work and with permission; don't promise quota savings or use an unverified command. Verify the current menu and plan.

Output: best option | where | copy-ready request | simpler alternative. If a command is unconfirmed, report that instead of guessing.

Official starting points: [Codex CLI commands](https://developers.openai.com/codex/cli/slash-commands), [Claude Code commands](https://code.claude.com/docs/en/commands), [Gemini CLI commands](https://geminicli.com/docs/reference/commands/), [Antigravity commands](https://antigravity.google/docs/slash-commands/). Recheck feature availability before use.
