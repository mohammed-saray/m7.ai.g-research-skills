# M7 AI.G Research Skills

An original, portable library of Agent Skills and collaboration guides by Mohammed Al-Saray (M7 AI.G), with ASNA as the workflow coordination method. Existing release v0.1.0 includes the four reviewed research skills. This expansion is a review candidate, not a claim of installation or platform testing.

For AI agents, start with [portable hub instructions](AGENTS.md). Start with the [usage guide](docs/USAGE.md). Adapted skills are 0.1.0-untested; no activation or platform test has been run on them.

## Integrated projects

The [integrated module registry](modules/README.md) connects 13 original pinned projects and four native agent skills to the hub. They are actual Git submodules, not duplicate repositories or automatic installs. Use `python -I -B tools/hub.py list` and `python -I -B tools/hub.py verify`.

## Skill catalog
- [system-design-engineer](skills/system-design-engineer/SKILL.md) — 0.1.0
- [system-design-review](skills/system-design-review/SKILL.md) — 0.1.0
- [motion-graphics-director](skills/motion-graphics-director/SKILL.md) — 0.1.0
- [ai-motion-production](skills/ai-motion-production/SKILL.md) — 0.1.0
- [m7-ai-visual-production](skills/m7-ai-visual-production/SKILL.md) — 0.1.0-untested
- [m7-editing-fundamentals](skills/m7-editing-fundamentals/SKILL.md) — 0.1.0-untested
- [dotted-trace-worksheet](skills/dotted-trace-worksheet/SKILL.md) — 0.1.0-untested
- [m7-character-continuity](skills/m7-character-continuity/SKILL.md) — 0.1.0-untested
- [prompt-engineer](skills/prompt-engineer/SKILL.md) — 0.1.0-untested
- [visual-design-assistant](skills/visual-design-assistant/SKILL.md) — 0.1.0-untested
- [existing-tools-audit](skills/existing-tools-audit/SKILL.md) — 0.1.0-untested
- [visual-design-handoff](skills/visual-design-handoff/SKILL.md) — 0.1.0-untested
- [short-video-preproduction](skills/short-video-preproduction/SKILL.md) — 0.1.0-untested
- [interactive-coding-lesson](skills/interactive-coding-lesson/SKILL.md) — 0.1.0-untested
- [guided-learning](skills/guided-learning/SKILL.md) — 0.1.0-untested
- [multi-agent-workflow](skills/multi-agent-workflow/SKILL.md) — 0.1.0-untested
- [github-web-qa](skills/github-web-qa/SKILL.md) — 0.1.0-untested
- [ai-command-finder](skills/ai-command-finder/SKILL.md) — 0.1.0-untested
- [terminal-first-workflow](skills/terminal-first-workflow/SKILL.md) — 0.1.0-untested
- [github-antigravity-release](skills/github-antigravity-release/SKILL.md) — 0.1.0-untested
- [m7-instagram-publishing](skills/m7-instagram-publishing/SKILL.md) — 0.1.0-untested
- [m7-publishing-coach](skills/m7-publishing-coach/SKILL.md) — 0.1.0-untested
See [catalog.json](catalog.json), [workflows](workflows/), [platform adapters](platforms/README.md), and [original public projects](references/original-projects.md). Third-party integrations are [reference-only](references/external-integrations.md).

## Check the library (optional)
Python 3.9+ standard library only, no network, nothing installed:

```bash
python -I -B tools/validate.py
```

```bash
python -I -B -m unittest discover -s tests
```

These are static and fixture checks, not model activation tests ([QA](QA.md)).

## Install responsibly
Use a platform's documented installation mechanism; load only the applicable skill. Preserve an existing version; verify discovery and behavior. Skill content grants no access, permission, publication authorization or billing authority. Original text is MIT; external code, assets and linked tools retain their own licenses.

The four existing skills retain their original content and reference files. Adapted earlier skills remove private context, account-specific details and stale assumptions. See [expansion validation](VALIDATION-EXPANSION.md) for what has and has not been verified.
