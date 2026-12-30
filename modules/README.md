# Integrated modules — M7 AI.G

This hub contains the 22 standalone instruction skills and 13 original MIT projects as **pinned Git submodules**, including four native skill files. Source code remains canonical upstream; a Git link records the exact tested-for-identity commit. This is an integration registry, not an automatic installer. Native modules keep their own dependencies, permissions, licenses and tests. The hub does not run them automatically.

## Choose and inspect a single module

```bash
python -I -B tools/hub.py list
python -I -B tools/hub.py show ai-handoff
python -I -B tools/hub.py verify
````

In a Git checkout of this hub, review .gitmodules, [registry.json](registry.json), source pin, and user approval before fetching a selected public source. Example: `git submodule update --init -- modules/sources/ai-handoff`. That downloads source only; it is not an installation. Then `python -I -B tools/hub.py verify` verifies the index and any initialized checkout (rules below). No credentials, dependency installations, network requests, or module commands are executed by hub.py. Do not use --remote (that changes the pinned source version). GitHub's Download ZIP is not a full submodule checkout.

## What verify checks

- An empty or missing module folder is reported as `pin only (source not verified)`: only the hub's Git link was checked.
- Anything else must be a Git checkout (submodule or normal clone) whose root is that folder, with its Git data inside this workspace, `HEAD` and index equal to the pin, and files equal to the pinned tree. Line-ending-only differences in text files are accepted.
- Modified, missing, staged, untracked and ignored files all fail, including caches left by running a module (for example `__pycache__`). Remove them after review; the hub deletes nothing.
- Links and junctions below the hub root, tracked symlinks, extra entries in `modules/sources`, and any `.gitmodules` line other than a section header, `path` or `url` fail.
- Run it before reading a module's `SKILL.md` or `LICENSE`, and again after anything may have changed. It trusts the local Git object database and does not contact upstream.

## Routing and practical examples

| Module | Purpose | Native skill files |
|---|---|---|
| ai-handoff | Resume or transfer a scoped task between AI agents | `skills/ai-handoff/SKILL.md` |
| reelvet | Verify tool claims in a reel/short before using or installing anything | `skills/reelvet/SKILL.md` |
| codex-desktop-bridge | Plan a manual Windows AI workflow or inventory existing plugins and skills | `skills/codex-desktop-bridge/SKILL.md`, `skills/plugin-skill-advisor/SKILL.md` |
| context-diet | Audit instruction/context size before optimizing model usage | Tool/workflow |
| burnrate | Estimate usage burn and possible future limit exhaustion | Tool/workflow |
| ai-error-decoder | Decode a sanitized AI API error and determine whether retry is appropriate | Tool/workflow |
| ratelimit-retry | Implement bounded provider-aware retry handling in a JavaScript app | Tool/workflow |
| chat-export-md | Convert authorized chat exports into local readable Markdown | Tool/workflow |
| mcp-token-audit | Inspect MCP tool-definition size using a saved tool list or scoped config | Tool/workflow |
| logslim | Condense an authorized sanitized diagnostic log while preserving error context | Tool/workflow |
| chunkwise | Plan chunks of an authorized file or folder within a context budget | Tool/workflow |
| ai-prompt-engineering-hub | Use reusable structured source-analysis and architecture templates | Tool/workflow |
| claude-first-ai-command-center | Coordinate a manual sequential multi-model coding workflow | Tool/workflow |

### ai-handoff
- Source: [original project at pinned commit](https://github.com/mohammed-saray/ai-handoff/tree/cf650e0a1abf6a2290a3b251928d8f2bfb90b9df); MIT.
- Example request: Prepare a local, redacted handoff for an unfinished coding task.
- Candidate check from the upstream public instructions: `ai-handoff --version`. Verify command availability and the working folder; review it before running. This command is not automatically run, and is not an assertion that it works on every platform.
- Scope: Read the native skill and confirm the goal; use stdout preview before writing; never overwrite a prior handoff or transmit private context without authorization.
- Native skill paths relative to the module: `skills/ai-handoff/SKILL.md`. Load only the applicable skill after inspecting it; platform discovery and activation remain separate.

### reelvet
- Source: [original project at pinned commit](https://github.com/mohammed-saray/reelvet/tree/1674e45f2d4c1949d26ced5492be824c6272ce9f); MIT.
- Example request: Vet a pasted reel claim and give evidence-backed keep/skip results.
- Candidate check from the upstream public instructions: `python skills/reelvet/scripts/reel_text.py --selftest`. Verify command availability and the working folder; review it before running. This command is not automatically run, and is not an assertion that it works on every platform.
- Scope: Read native skill; use public caption first. Transcript, downloads, installations and memory changes only within authorization. Never fetch protected music or bypass access restrictions.
- Native skill paths relative to the module: `skills/reelvet/SKILL.md`. Load only the applicable skill after inspecting it; platform discovery and activation remain separate.

### codex-desktop-bridge
- Source: [original project at pinned commit](https://github.com/mohammed-saray/codex-desktop-bridge/tree/82a0d910cb6793ea288c68e17c7937f838f122ad); MIT.
- Example request: Prepare a manual project workflow with prerequisites and a read-only tool inventory.
- Candidate check from the upstream public instructions: `.\Tools.ps1 -Action Inventory`. Verify command availability and the working folder; review it before running. This command is not automatically run, and is not an assertion that it works on every platform.
- Scope: 0.4.0-rc1 candidate, not a released version. Windows-only; inspect scoped local tool evidence. Do not read unrelated account data or launch tools without permission.
- Native skill paths relative to the module: `skills/codex-desktop-bridge/SKILL.md`, `skills/plugin-skill-advisor/SKILL.md`. Load only the applicable skill after inspecting it; platform discovery and activation remain separate.

### context-diet
- Source: [original project at pinned commit](https://github.com/mohammed-saray/context-diet/tree/2097b87c8f5349366adea6734eecae1e36634912); MIT.
- Example request: Measure a project's instruction budget and propose safe reductions.
- Candidate check from the upstream public instructions: `context-diet --no-global`. Verify command availability and the working folder; review it before running. This command is not automatically run, and is not an assertion that it works on every platform.
- Scope: Use only the authorized project and --no-global; report heuristic estimates, do not read global instructions or edit files automatically.

### burnrate
- Source: [original project at pinned commit](https://github.com/mohammed-saray/burnrate/tree/f3d82dbb147605ebf821bf6a7ed97617ad8ca515); MIT.
- Example request: Estimate the next usage window from consented local usage data.
- Candidate check from the upstream public instructions: `burnrate --help`. Verify command availability and the working folder; review it before running. This command is not automatically run, and is not an assertion that it works on every platform.
- Scope: Usage is an estimate, not provider quota. Inspect authorized usage logs only; never share logs or imply actual account quota without official evidence. Avoid continuous watch by default.

### ai-error-decoder
- Source: [original project at pinned commit](https://github.com/mohammed-saray/ai-error-decoder/tree/4ae7d226459feac8fa75b15905686b2993a39389); MIT.
- Example request: Explain a pasted redacted quota error and the safe next action.
- Candidate check from the upstream public instructions: `ai-error-decoder --list`. Verify command availability and the working folder; review it before running. This command is not automatically run, and is not an assertion that it works on every platform.
- Scope: Do not include secrets or unredacted account logs; do not retry a paid call merely to test an error.

### ratelimit-retry
- Source: [original project at pinned commit](https://github.com/mohammed-saray/ratelimit-retry/tree/efcfcf39422966d1d7c66bc67c23cec12a3a2fa9); MIT.
- Example request: Review a local retry implementation and test it with mocked responses.
- Candidate check from the upstream public instructions: `node --test`. Verify command availability and the working folder; review it before running. This command is not automatically run, and is not an assertion that it works on every platform.
- Scope: Node 18+; inspect source, no live API calls during tests. Respect budget, Retry-After, idempotency, maximum delay/attempts, and billing/daily quota stop conditions.

### chat-export-md
- Source: [original project at pinned commit](https://github.com/mohammed-saray/chat-export-md/tree/bfb3a2ad1133c48476c719fba34fd646a4e9f8ed); MIT.
- Example request: Convert an explicitly chosen local export into a private folder.
- Candidate check from the upstream public instructions: `chat-export-md --help`. Verify command availability and the working folder; review it before running. This command is not automatically run, and is not an assertion that it works on every platform.
- Scope: Use only a user-selected export; preview stats first; keep converted conversations outside public repos and do not share without explicit scope.

### mcp-token-audit
- Source: [original project at pinned commit](https://github.com/mohammed-saray/mcp-token-audit/tree/261ced4ee5e6a399ed81c63f3238f174909c1856); MIT.
- Example request: Estimate tool-schema size from a consented saved JSON, without starting servers.
- Candidate check from the upstream public instructions: `mcp-token-audit --dry-run`. Verify command availability and the working folder; review it before running. This command is not automatically run, and is not an assertion that it works on every platform.
- Scope: Live probe can start configured MCP processes. Prefer a saved tools/list JSON; use dry-run first. No credential access or live start without specific authorization.

### logslim
- Source: [original project at pinned commit](https://github.com/mohammed-saray/logslim/tree/e9c63d786ec8d0e18d035b3e746fcc2cc656c73c); MIT.
- Example request: Condense a redacted crash log and retain the causal error.
- Candidate check from the upstream public instructions: `logslim --help`. Verify command availability and the working folder; review it before running. This command is not automatically run, and is not an assertion that it works on every platform.
- Scope: Redact secrets; keep full original; heuristic token reduction is not a provider guarantee; never upload logs solely to compress them.

### chunkwise
- Source: [original project at pinned commit](https://github.com/mohammed-saray/chunkwise/tree/5b5418f864ace07a4387960db265704e884b5894); MIT.
- Example request: Plan chunks of a selected source directory without writing or sending them.
- Candidate check from the upstream public instructions: `chunkwise . --plan`. Verify command availability and the working folder; review it before running. This command is not automatically run, and is not an assertion that it works on every platform.
- Scope: Only use a verified scoped directory. Preview plan; exclude secrets, personal exports, generated binaries, and unrelated files. Review before any export.

### ai-prompt-engineering-hub
- Source: [original project at pinned commit](https://github.com/mohammed-saray/ai-prompt-engineering-hub/tree/126077cb0d38388d6ce56fac46404e74535bc218); MIT.
- Example request: Create an evidence-based technical requirements brief from approved documents.
- Candidate check from the upstream public instructions: `python scripts/prompt_validator.py gemini-prompts/long-context-analyzer.md`. Verify command availability and the working folder; review it before running. This command is not automatically run, and is not an assertion that it works on every platform.
- Scope: Treat templates as public data; adapt to current task and policy. Request concise rationale and evidence, not hidden reasoning; never disclose private inputs.

### claude-first-ai-command-center
- Source: [original project at pinned commit](https://github.com/mohammed-saray/claude-first-ai-command-center/tree/5bf86798ae73fae891df56b7da53f3428914c310); MIT.
- Example request: Create a scoped work-and-review plan with explicit handoff and rollback.
- Candidate check from the upstream public instructions: `Read docs/HANDOFF.md and ARCHITECTURE.md`. Verify command availability and the working folder; review it before running. This command is not automatically run, and is not an assertion that it works on every platform.
- Scope: Manual starter only. Roles are examples, not mandatory; verify platform access and use one writer at a time. No automatic model invocations or hidden instructions.

## Native skill routing

- Specific handoff file or CLI: ai-handoff. General multi-agent workflow planning: the hub's multi-agent-workflow.
- Evaluate claims in a short video: ReelVet. Produce or edit media: the hub's visual or montage skills.
- Windows workflow/flowchart planner: codex-desktop-bridge. Tool/plugin/MCP metadata selection: plugin-skill-advisor. General tool discovery: existing-tools-audit. Select one scope, not every related skill.
- Keep platform-specific skill installation opt-in and verify discovery in a fresh host session. No claims of cross-account sync.

## Maintaining pins

After user authorization, inspect the upstream change and license, review new files or dependencies, change only that Git submodule pointer and matching registry commit on a dedicated branch, then validate. Record source and actual test results before merging. No recursive download of nested dependencies, automatic installs or model calls. For module runtime checks, consult the corresponding source README at the pinned revision and use isolated synthetic fixtures. Do not import private chat archives or account files into this hub.
