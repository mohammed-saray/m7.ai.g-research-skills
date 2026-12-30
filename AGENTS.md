# M7 AI.G Skills Hub — portable agent instructions

This public library is a reusable reference, not a claim of persistent memory or a grant of permissions. The repository is the source of truth for its published, original skills.

## Start here
1. Identify the user's goal, constraints, platform, approved workspace, and required result.
2. Read [catalog.json](catalog.json) and choose only the smallest relevant skill. Open that skill's `SKILL.md`, then its references only if needed. Use [docs/USAGE.md](docs/USAGE.md) for example prompts, and [QA.md](QA.md) to distinguish verified checks from untested behavior.
For tool execution, check [integrated modules](modules/README.md) and [registry](modules/registry.json) on demand. Choose a single matching module, confirm its pin, read its native skill (if present), and inspect actual capabilities and permissions before execution. Do not initialize or install modules automatically.
3. Respect the current user's instructions, host policies and permission boundaries. If a platform cannot load skills natively, pass the relevant public instructions as context; do not claim persistence or automatic activation.
4. For model handoffs, start with **Work Location & Files (مكان العمل والملفات)**: project, verified repo/branch/path, permitted Drive or other files and their roles. Mark unused sources "not used" and unknown links "unverified". Split work by demonstrated capabilities, input/output and acceptance criteria. One writer per shared artifact; parallel work only on independent tasks.
5. Before consequential generation, edits, installs, spending or publication, establish scope and confirm as required. Use only authorized files and tools. Keep originals and rollback points; test before self-reporting completion. Never invent model activity, test results or installed capabilities.
6. Use the platform's documented skill-loading method. See [platforms/README.md](platforms/README.md) for bridges and caveats; no hidden hooks or automatic installation. Third-party tools are references, not re-licensed assets.

## Maintain the hub
- New skills: add a unique, lowercase hyphenated directory under `skills/`, with `SKILL.md` describing trigger, exclusions, steps, tools and checks. Document sources, original authorship, MIT status and version; link third-party dependencies rather than copying them.
- Update catalog, README, usage guide, changelog and QA examples in the same proposed change. Preserve older released skills unless explicitly revising them.
- Work on a separate branch; ensure a verified rollback ref exists before release. Inspect the diff for private account details, chat/session links, secrets, local paths and rights restrictions. Run `python -I -B tools/validate.py` and `python -I -B -m unittest discover -s tests`. Static checks are not runtime activation tests.
- Report what is verified, what is untested, and what remains. Do not add private memory, hidden instructions, personal account settings, or protected third-party materials to this public repository.

## استخدام عربي مختصر
هذا المستودع محطة موحّدة للمهارات الأصلية العامة، وليس ذاكرة دائمة تلقائياً لأي نموذج. اقرأ الفهرس، استدعِ المهارة المناسبة فقط، واطّلع على أمثلتها ومراجعها حسب الحاجة. اتّبع تعليمات المستخدم وحدود المنصة، واختبر النتيجة قبل النشر. عند إنشاء مهارة جديدة، أضفها بفرع مستقل وحدّث الفهرس والأمثلة والاختبارات، ثم راجعها قبل الدمج.
