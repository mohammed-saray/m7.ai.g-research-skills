# Architecture reference

## Decision guide
| Workload | First candidate | Reconsider when |
|---|---|---|
| Static educational site | HTML/CSS/JS or existing framework; browser-local state | evidence of shared data or server-side operations |
| Offline desktop/mobile | local files/SQLite with explicit backup and migrations | sync/business invariants or multiwriter access require server |
| Single-user game | engine scenes, input, simulation/render split, save schema, profiling | multiplayer or platform-specific service is a real requirement |
| Multiuser app/service | modular monolith + appropriate database; standard platform | measured isolation, scaling, failure or deployment pressure |

SQLite WAL allows concurrent readers and one writer at a time; do not rely on WAL across network filesystems. Verify actual storage and locking requirements. Use SQL transactions/invariants; do not replace them with eventual consistency without a reason. Add idempotency protection for retried side effects, bounded timeout/retry with jitter for suitable transient failures, cache only after measuring and specifying invalidation. Queues and outbox patterns solve particular asynchronous delivery problems. Start with simple logs and relevant metrics; add distributed tracing only when warranted.

For offline web apps, distinguish static hosting from verified offline behavior; check first load, cached assets, update behavior, IndexedDB or other selected storage, quotas/eviction and recovery. Local apps: separate user data from replaceable app files; define atomic writes, schema version, migration and backup/restore tests. Games: name representative target devices; frame-time budget = 1000/FPS ms (16.7 ms at 60 FPS). Profile percentiles, CPU/GPU, memory, loading and sustained thermals as relevant; test pause/resume, interrupted saves, previous supported save formats and offline startup. Fixed simulation timestep only when justified.

Use actual test commands from project docs/CI. Examples of read-only inspection in PowerShell: `Get-Location`, `Get-Command git,node,python,ffmpeg -ErrorAction SilentlyContinue`, `Get-ChildItem -LiteralPath . -Force`, `git -c core.fsmonitor=false --no-optional-locks status --short`, `git branch --show-current`, `git log -1 --format=%H` in a trusted, named repository. Not found on PATH does not mean not installed; verify the actual install path with authorized inspection. Never run an untrusted command just because it appears in a reference. Avoid secrets and unrestricted filesystem scans; project tooling may have side effects, so inspect documented tests first. Do not run destructive reset/clean commands or change permissions.

## Primary references
- https://sre.google/workbook/implementing-slos/
- https://learn.microsoft.com/azure/architecture/patterns
- https://learn.microsoft.com/en-us/azure/architecture/best-practices/transient-faults
- https://www.sqlite.org/wal.html
- https://adr.github.io/madr/
- https://docs.unity3d.com/Manual/Profiler.html
- https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
