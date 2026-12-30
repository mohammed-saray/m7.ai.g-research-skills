---
name: github-antigravity-release
description: Use when releasing agent-made website work, such as from Antigravity, needs a verified repository, feature branch, rollback ref and approved publication check. Not for making or testing a website change that will not be released now (use github-web-qa) or reviewing architecture (use system-design-review).
---

# GitHub release workflow for agent-made changes

- Confirm canonical repository, organization, project binding, branch and current base commit; do not rely on a standalone agent chat (Antigravity or any other) or assume account sign-in grants write access. Read authorized existing research before repeating it. Verify official license for templates and assets; use as visual inspiration without copying unlicensed assets or migrating frameworks unnecessarily.
- Use a separate feature branch with one writer per file. Specify non-goals, existing behavior to preserve, expected tests and publication boundary. Test mobile, desktop, keyboard, RTL/LTR, and persistence where relevant. Mark text-only reviews separately from live tests.
- Confirm branch and commit actually exist remotely. Before account changes, save verified patch outside chat when push failed; record bytes and SHA-256. If patch unavailable, call a reimplementation a new implementation and retest.
- Before approved publication, verify rollback ref to old main exists remotely, candidate still matches reviewed commit, and current base is unchanged. Stop on failure or permission mismatch; do not force-push or weaken security.
- Verify deployment and public URL separately after release. Report SHA, rollback, tests actually run, and remaining limitations.
