---
name: terminal-first-workflow
description: Use when authorized routine inspection, build or test work should run as deterministic shell commands in a verified workspace. Not for a tool inventory only (use existing-tools-audit), finding an AI interface command (use ai-command-finder) or UI-only tasks.
---

# Terminal-first workflow

- Confirm workspace, device, target file, branch and authorization. Prefer a non-model shell tool for deterministic inspection/build/testing tasks. Use the requested browser or app for UI-only work.
- On Windows, check specific commands using `Get-Command -Name <command> -CommandType Application,ExternalScript`; PATH absence is not proof of noninstallation. Resolve app shortcuts via `Get-StartApps` if needed.
- On macOS or Linux (POSIX shell), use `command -v <command>`; the same PATH caveat applies. Do not search unrelated personal files, credentials, histories, or guess paths.
- Inspect Git status, remotes, and branch before changing files. Respect existing uncommitted work. Do not auto-install, change defaults, launch model calls, switch accounts, or spend credits without authorization. Verify each requested result instead of assuming a command completed.
- Open apps/links through authorized mechanisms; keep unsaved work intact. Browser first for web tasks where requested; use computer control only for UI-only tasks and when authorized. A model CLI still consumes allowance.
- Handoff: start with Work Location & Files (مكان العمل والملفات), then workspace, GitHub repo/branch/commit and allowed paths, authorized reference role, outcome, checks run, blocker, next action. Unknown links remain unverified; unused sources are marked not used. No secrets or blanket permission.

When unavailable, give an exact safe command for the user rather than claiming execution.
