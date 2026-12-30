# Expansion candidate validation

- The four v0.1.0 skill directories are preserved unchanged.
- 18 adapted original instruction-only skills; catalog contains 22 entries. The generic public adaptations remove personal destinations, private links, raw account configuration and unverified tool assumptions.
- Static checks: one SKILL.md per added directory, required name/description, folder name matches skill name, no duplicate identifiers, JSON catalog parses, no executable files under skills/, and a limited scan for private file/chat links, machine paths, account identifiers and common credential markers.
- This is a static candidate, not a live behavioral, integration, or installation test. Existing release validation is in VALIDATION.md. Do not represent the new collection as installed or tested on a particular account.
- Independent structural review recommended a separate workflow layer, public project links, versioning, platform guidance, and privacy/license checks.
- External integrations are reference-only; original Markdown is MIT. Upstream products and assets retain their own license.

## Update 2026-12-30
- Input: review findings from Claude Duet and an Antigravity Helium read-only review, as summarized by the maintainer; their original reports were not available to this pass. No research was rerun.
- Run: `python -I -B tools/validate.py` and `python -I -B -m unittest discover -s tests` on Linux, Python 3.13. Both passed. The validator enforces boundaries, 0.x versions, links, license fields, privacy markers, guide coverage and unchanged v0.1.0 files.
- Not run: model activation or routing, platform installation, any skill's actual workflow, the usage prompts, Windows or macOS execution, and independent re-review of this update.
- Limits: the privacy scan matches a few patterns only. The frontmatter parser covers the flat subset used here, not full YAML. ai-motion-production (frozen v0.1.0) has no skill-id boundaries, so its overlap with m7-ai-visual-production is narrowed from one side only.

## ASNA independent Windows check
- Original Claude Code candidate: Python 3.13.17, validator clean, 23/23 unit tests passed.
- Added portable hub instructions and out-of-root path protections; hardened validator clean, 25 tests passed, 1 symlink fixture skipped because Windows did not permit creating it. Runtime skill activation and other platform/account installs remain unverified. External source links remain references only.

## Integrated module check, 2026-12-30
- All 13 pinned public MIT repositories initialized on Windows; exact commit and four native skill paths verified. No upstream code invoked.
- Hub validator clean; 34 unit fixtures: 33 passed, 1 Windows symlink creation skipped; no real model activation or cross-account installation asserted.

## Module verification hardening, 2026-12-30
- Linux, Python 3.13, Git 2.43: 68 unit tests passed, 0 skipped; validator clean; `hub.py verify` reported 13 pins, all pin-only (no upstream source initialized here).
- Local throwaway repositories: a real submodule checkout with `core.autocrlf=true` and a linked worktree verified; an edited skill file was rejected.
- Not run: these rules against the 13 real upstream checkouts, anything on Windows, a real junction, or any host activation.

### Independent Windows verification of hardening
- Python 3.13.17: 13/13 real initialized module checkouts matched the pinned trees (0 pin-only); static validator clean.
- 68 fixture tests: 62 passed, 6 skipped because symlink creation was not permitted. A fixture incorrectly removed an already-absent directory after a skipped subtest; fixed only its setup and reran. No actual Windows symlink/junction test or model activation is asserted.
