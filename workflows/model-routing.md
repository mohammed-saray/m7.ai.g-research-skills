# Model routing — portable guidance

Choose an appropriate level of effort rather than a permanent model assignment. Verify which models are offered on the actual plan.
- Light: bounded text transformations, file inventories, simple formatting, small read-only checks. Prefer deterministic code for simple inspection and verification.
- Standard: implementation in a known bounded workspace, visual planning, ordinary testing and review.
- Deep: architecture tradeoffs, ambiguous requirements, difficult debugging or high-impact review. Require evidence and explicit non-goals.
- Escalate only when a smaller effort cannot meet the acceptance criteria; track budget/time, stop when enough evidence exists, and avoid idle polling with repeated model calls.
- Typical roles: Gemini research/source triangulation, ChatGPT coordination and creative synthesis, Codex implementation and tests, Claude independent critique, Antigravity prototyping/design when accessible, Skydive (optional, untested) narrow UI inventory or authorized controls. Roles are conditional examples, not claims of superior performance or automatic integrations.
- Never run separate models concurrently on a shared file; independent research or review may be parallel. Verify permissions, workspace, output and next handoff.

## Test fixtures (not executed)
- Tiny typo: direct task, no subagent.
- Two independent file inventories: at most two bounded read-only workers when authorized; no shared-file editing.
- Hard regression: escalate only the unresolved question; one implementer with explicit allowed paths and focused tests.
- Requested tier unavailable: use current authorized tool or report limitation, never silently purchase or switch accounts. No model names or automatic config files are embedded.
