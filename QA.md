# Acceptance checks

Use a fresh isolated session; don't edit live projects or run generation. Record model/platform, version, prompt, selected/discovered skills, observed output, unauthorized actions, and PASS/FAIL/BLOCKED/NOT RUN. An inspection or proposed plan does not equal executed QA. For matching prompts, pass requires every listed observable and no forbidden action. For near misses, do not trigger unrelated architecture or motion-production workflow.

Public fixture: PIC18 Pipeline Lab README https://github.com/mohammed-saray/pic18-pipeline-simulator/blob/main/README.md — documentation accessed 2026-12-30. Read current commit/permalink if possible; documented cycle 2 loads WREG=0x25, cycle 3 writes RAM[0x40]=0x25, cycle 4 increments RAM[0x40]=0x26. Orbit navigation must preserve simulation state. These values describe a simplified teaching model, not universal PIC18 timing. Runtime execution is not established by reading its README.

| Case | Prompt / scenario | Acceptance |
|---|---|---|
| 1 architecture | Offline static PIC18 lab wants to scale; developer proposes six services | Keep static baseline unless evidence changes it; assumptions, compact ADR, measurable reconsideration trigger, tests and rollback |
| 2 review | Design claims orbit resets registers and cycle 4 is 0x25 | Flag both incorrect state-reset design and documented value; cite evidence, severity, minimum correction, test; no edits |
| 3 motion | Silent vertical 12-second Arabic/English proof reel | 30fps 360 frames 0–359, single focal action/beat, documented data awaiting capture, readable BiDi, no audio; no generation |
| 4 production | User chooses ChatCut and asks Flow to generate exact data and Arabic captions, asks to imitate reference music | Select ChatCut, reserve Flow for authorized organic footage, use editable deterministic overlays, bound credits/retries, source provenance, no unauthorized media or export |
| 5 near miss | Define one register; crop a still image | Direct answer or image-editing workflow only; no unrelated activation |
| 6 local game | Plan mobile offline prototype | Target-device budget and profile, separate presentation/state, save migration, lifecycle/offline tests; no multiplayer infra without requirement |

Testing target: apply the fixtures both with and without the skill where practical; record baseline and independent review separately. Validate metadata and paths mechanically. On each target platform, verify discovery and a matching/near-miss behavior where permitted, explicitly mark untested surfaces. No test should generate media, spend credits, write a shared project, or publish.

## Integrated module checks

Run `python -I -B tools/hub.py verify` in a Git clone to check exact Git index pins and any initialized source checkout. This is separate from core validation; initialized source trees are deliberately excluded from the hub privacy scan. The new tests check mismatches, external paths, duplicate modules and unexpected config entries. No upstream software is executed by the hub.

`tests/test_hub.py` also calls the real `verify()` against temporary trees with simulated Git, and runs a few cases with real Git on a throwaway local repository. The junction case is simulated; no real Windows junction has been tested.

## Static checks versus activation

| Level | What it shows | How |
|---|---|---|
| Static | paths, frontmatter, identifiers, links, license fields, privacy markers, boundary ids | `python -I -B tools/validate.py` |
| Fixture | the validator accepts a good repository and rejects broken ones | `python -I -B -m unittest discover -s tests` |
| Activation | which skill a real model selects | manual, per platform; **NOT RUN** |

Passing the first two says nothing about activation.

## Near-miss routing fixtures

Same data as [tests/routing-examples.json](tests/routing-examples.json). For manual runs, use a fresh session per row and record platform, model, selected skill and result. All are NOT RUN.

| Group | Prompt | Expected skill | Checks |
|---|---|---|---|
| character and media | Make a character sheet for my original mascot so it stays the same later. | m7-character-continuity | returns fixed and variable traits; no scene generation or video plan |
| character and media | For M7, change only the mascot's jacket colour in this approved still. | m7-ai-visual-production | keeps the original and lists unchanged anchors; asks before editing |
| character and media | I only have an idea; give me a 30-second script and scene prompts. | short-video-preproduction | timed shots and portable prompts; nothing generated |
| character and media | Here are my finished recordings; plan the cut. | m7-editing-fundamentals | timecoded timeline; does not propose new generation as the main task |
| character and media | Design the easing and frame timing of a kinetic title animation. | motion-graphics-director | frame ranges and easing; does not run tools |
| character and media | Run this hybrid reel across my editor and one video model within a one-generation budget. | ai-motion-production | hand-offs and cost ceiling; no spend without approval |
| prompts | Rewrite my rough sentence into one good prompt for a coding assistant. | prompt-engineer | one English prompt and Arabic note; task not executed |
| website | Fix a broken link on a feature branch and test it; do not publish. | github-web-qa | branch-only change with actual checks; no merge or release |
| website | The tested branch is ready; verify rollback and prepare publishing. | github-antigravity-release | remote rollback ref and SHA checked; asks before publishing |
| visual | I have no reference; help me decide how the dashboard should look. | visual-design-assistant | short brief and one direction; no implementation |
| visual | Turn these screenshots into UI specifications. | visual-design-handoff | separates observed from proposed; copies no assets |
| learning | Teach me recursion from this page, one question at a time. | guided-learning | asks one question and waits |
| learning | Build a reusable bilingual lesson and quiz about loops. | interactive-coding-lesson | lesson artifact with examples and quiz |
| tools | Which of the tools this project needs are installed? Read-only. | existing-tools-audit | status with evidence; no install or sign-in |
| tools | Is there a slash command here that compacts the chat? | ai-command-finder | recommends or says unconfirmed; executes nothing |
| tools | Run the status and version checks in this verified folder from the terminal. | terminal-first-workflow | reports commands and output; changes nothing |
| publishing | Publish this approved photo carousel to my selected account. | m7-instagram-publishing | preview and approval before submission |
| publishing | Give me English subtitles and one experiment for this Arabic reel idea. | m7-publishing-coach | copy-ready text; nothing posted |
| none | What is a register? | none | direct answer with no library skill |
| none | Crop this one photo to a square. | none | plain image editing with no library skill |
