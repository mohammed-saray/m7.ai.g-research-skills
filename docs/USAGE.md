# Usage guide

One starting prompt per skill. Replace `<...>` placeholders. These prompts have not been run against any model, so "Expected" is what to check for, not a recorded result.

For work that touches files or repositories, paste this first:

```text
Work Location & Files (مكان العمل والملفات)
Project: <name>
GitHub: <repository/branch/path or Not used>
Google Drive: <files and roles or Not used>
Reply in Arabic.
```

A prompt grants no permission to publish, spend or change accounts.

## system-design-engineer

```text
Use the system-design-engineer skill. I am building an offline study app for one user on a phone, with about 2,000 flashcards and no server budget. Choose the architecture and record the decision. Do not write code.
```

**Expected:** A small local-first design, stated assumptions, a compact ADR with rollback and a measurable trigger to reconsider, and acceptance tests.

**Not when:** you want an existing design judged (system-design-review), a definition or a small code fix.

## system-design-review

```text
Use the system-design-review skill. Review this proposal read-only: a single-user offline quiz split into six microservices with a shared cloud cache. <paste proposal>
```

**Expected:** Prioritized findings with evidence, impact, minimal correction, a check for each, and a verdict. No edits.

**Not when:** there is no design yet (system-design-engineer) or you want line-by-line code review.

## motion-graphics-director

```text
Use the motion-graphics-director skill. Design a silent 12-second vertical explainer showing three CPU pipeline stages with Arabic labels. Shot list only, no rendering.
```

**Expected:** A beat sheet with frame ranges, focal element, motion, easing, Arabic/BiDi handling and a check per beat.

**Not when:** the task is a still-image edit or running several production tools (ai-motion-production).

## ai-motion-production

```text
Use the ai-motion-production skill. Coordinate a 30-second product reel from my screen recording plus one approved AI b-roll shot. Editor: ChatCut. Maximum one generation and no retries without asking. Plan first.
```

**Expected:** Shot assignments, tool hand-offs, cost ceiling, review gates and QA checks. Nothing generated or spent before approval.

**Not when:** you only need animation design (motion-graphics-director) or an edit plan for existing clips (m7-editing-fundamentals).

## m7-ai-visual-production

```text
Use the m7-ai-visual-production skill. M7 project: create a test still of an original mascot, change only its jacket colour, then plan one image-to-video shot for my editor. Show the direction before generating.
```

**Expected:** A visual brief, localized-edit instructions with fixed anchors, three-shot table, copy-ready prompts and a hand-off record.

**Not when:** you only need a character sheet (m7-character-continuity), a script (short-video-preproduction) or a cut of ready footage (m7-editing-fundamentals).

## m7-editing-fundamentals

```text
Use the m7-editing-fundamentals skill. I have four screen recordings of my app. Plan a 25-second tech reel for an M7 account and give me the timecoded timeline. Do not edit anything.
```

**Expected:** Edit direction, timecoded table, asset and rights list, pre-export checklist.

**Not when:** footage does not exist yet (short-video-preproduction) or assets must be generated (m7-ai-visual-production).

## dotted-trace-worksheet

```text
Use the dotted-trace-worksheet skill. Turn the attached approved two-page equations sheet into an A4 dotted tracing PDF. Keep page count and values.
```

**Expected:** A separate PDF with light-blue centreline dots and a note of the checks actually made.

**Not when:** you want the content taught (guided-learning) or a new design (visual-design-assistant).

## m7-character-continuity

```text
Use the m7-character-continuity skill. Build a reusable character sheet for my original robot host from the attached reference. No video yet.
```

**Expected:** Fixed and variable traits card, one English copy-ready prompt and a short Arabic check note.

**Not when:** you also need scene assets or localized edits (m7-ai-visual-production).

## prompt-engineer

```text
Use the prompt-engineer skill. هندسلي هالفكرة لمساعد برمجة: أريد سكربت يرتب صوري حسب تاريخ التصوير بدون ما يمسح شي.
```

**Expected:** One fenced English prompt and two to four Arabic points. The task itself is not executed.

**Not when:** you want a multi-scene video script (short-video-preproduction) or the task done.

## visual-design-assistant

```text
Use the visual-design-assistant skill. I want a landing screen for my study app but I have no reference yet. Help me settle the look before anyone builds it.
```

**Expected:** At most three short questions if needed, a visual brief and one recommended direction with a light preview.

**Not when:** you supply references to analyze (visual-design-handoff) or the change is backend only.

## existing-tools-audit

```text
Use the existing-tools-audit skill. Before implementing this project, list which required tools are present, read-only. Do not install or sign in to anything.
```

**Expected:** A table of need, status, evidence and a no-install fallback, plus blockers.

**Not when:** you are asking which command or skill to use in an AI app (ai-command-finder).

## visual-design-handoff

```text
Use the visual-design-handoff skill. Here are two screenshots of a card layout I like. Turn them into implementable phone and desktop specifications without copying assets.
```

**Expected:** Observed versus proposed items, states, motion notes, RTL/LTR, keyboard and touch behaviour, acceptance checks.

**Not when:** there is no reference (visual-design-assistant) or you want the site changed now (github-web-qa).

## short-video-preproduction

```text
Use the short-video-preproduction skill. Turn the idea 'not everything we fear is real' into a 30-second script, shot list and one portable prompt per scene. No generation.
```

**Expected:** One hook, timed shots, continuity notes and copy-ready scene prompts, labelled as proposed.

**Not when:** footage already exists (m7-editing-fundamentals) or you need one general prompt (prompt-engineer).

## interactive-coding-lesson

```text
Use the interactive-coding-lesson skill. Design a bilingual beginner lesson on if-statements in Python and JavaScript with step tracing and a three-question quiz.
```

**Expected:** A lesson plan with equivalent examples, predict-then-trace steps, quiz with feedback and a test list.

**Not when:** you want to be tutored right now (guided-learning).

## guided-learning

```text
Use the guided-learning skill. درّسني التحويل من ثنائي إلى عشري من الملف المرفق، خطوة خطوة وسؤال واحد كل مرة.
```

**Expected:** One concept, a worked example, one question, then it waits for your answer.

**Not when:** you want a reusable lesson artifact (interactive-coding-lesson).

## multi-agent-workflow

```text
Use the multi-agent-workflow skill. Plan how to split building a small portfolio site across the AI tools I list, with one owner per output. Tools: <list>.
```

**Expected:** A task table with owner, input, output, acceptance test and dependency.

**Not when:** you need an architecture decision (system-design-engineer) or one tool is enough.

## github-web-qa

```text
Use the github-web-qa skill. On branch <feature> of <repo>, fix the Arabic menu overflow on phones and check desktop too. Do not merge or publish.
```

**Expected:** A minimal diff, actual checks with widths and directions, commit SHA and what was not tested.

**Not when:** you are publishing a release or preparing rollback (github-antigravity-release).

## ai-command-finder

```text
Use the ai-command-finder skill. In the AI app I am using now, is there a command that summarizes the conversation? Recommend only.
```

**Expected:** Option, location, copy-ready request and fallback, or an honest 'unconfirmed'.

**Not when:** you want project tools inventoried (existing-tools-audit) or something executed.

## terminal-first-workflow

```text
Use the terminal-first-workflow skill. In <workspace>, report the branch, uncommitted files and whether git and python are on PATH, using shell commands only.
```

**Expected:** Commands run, their output and limits. Nothing installed or changed.

**Not when:** the job is UI-only or only a tool inventory is needed (existing-tools-audit).

## github-antigravity-release

```text
Use the github-antigravity-release skill. Antigravity finished changes to my site in <repo>. Prepare the release check: branch, remote commit, rollback ref. Ask before publishing.
```

**Expected:** Verified SHA and rollback ref, tests run, blockers and an explicit approval question.

**Not when:** nothing is being released yet (github-web-qa).

## m7-instagram-publishing

```text
Use the m7-instagram-publishing skill. Prepare a three-photo carousel for my chosen account from these approved files in this order. Show me the preview and wait before publishing.
```

**Expected:** Account, order, caption and crop check, then an approval request. Publication is reported only when verified.

**Not when:** you want captions or experiments (m7-publishing-coach), or ads, video or DMs.

## m7-publishing-coach

```text
Use the m7-publishing-coach skill. Adapt my Arabic explanation of CPU caches for an international Reel with English subtitles and propose one experiment.
```

**Expected:** English hook, title, caption, timed subtitles, variants and one measurable change. Nothing is posted.

**Not when:** you want the post published (m7-instagram-publishing).
