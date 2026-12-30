# Changelog

## Module verification hardening (2026-12-30)
- `hub.py verify` compares initialized checkouts with the pinned tree (no `git status` or filters) and rejects unverified, modified or extra content before reading a module's license or skills.
- Empty module folders are reported as pin-only, not source-verified.
- Rejects linked paths, extra source entries and any unexpected `.gitmodules` line; malformed registries give a message instead of a traceback.

## Module integration (2026-12-30)
- Add 13 pinned original projects as Git submodules, including four native skill files.
- Add offline module list/show/verify CLI, registry, safe usage examples and fixture tests.
- Separate hub static validation from upstream module source trees; no automatic install, execution or runtime activation claims.

## Unreleased: review candidate (2026-12-30)
- 18 adapted skills: added "Not for" boundaries that name exact skill ids, to reduce overlapping triggers.
- Their versions change from 1.0.0-public to 0.1.0-untested in catalog, README and skill headers. The earlier labels overstated testing; source editions remain noted in headers as provenance.
- Replaced fixed model and editor assignments with conditional, capability-based wording. Added POSIX `command -v`, the bilingual Work Location & Files heading and an Arabic typo fix.
- Added docs/USAGE.md, tools/validate.py, unit tests, routing example prompts and near-miss fixtures.
- Marked Duet and Skydive as optional, untested adapters.
- Add portable AGENTS.md for future skill discovery, maintenance and safe cross-platform handoffs. Harden static validation against out-of-root reads and private session links.
- The four v0.1.0 skills and their references are unchanged.

## 0.1.0 (initial release candidate)
- Four instruction-only skills with on-demand references and explicit trigger boundaries.
- Correct dimensional capacity estimates, bounded budgets, source/approval handling, scoped tool selection, read-only verification and backup/rollback.
- ChatCut montage and deterministic overlays; RTL/code isolation and silent-media acceptance.
- Independent Codex/Claude textual review; separate behavioral and installation checks. Consult the validation report for actual status.

- Behavioral test follow-up: make the ADR output slots explicit after the initial test omitted rollback and explicit ADR structure.
