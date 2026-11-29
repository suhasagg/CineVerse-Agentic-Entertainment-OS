# System architecture

![CineVerse agent architecture](architecture.svg)

## One source tree
The workspace API (`app.py`) directly invokes `agents.supervisor.run_graph`. Native LangGraph is the deployment runtime; an explicitly labeled local runner executes the same domain operations without LangGraph or model credentials. The obsolete custom planner and version-specific supervisors are removed. `agents/creative.py` contains only provider and rights functions, `agents/specialist.py` contains model-contract validation and retry, and `agents/domains/` defines explicit child graph topologies. The project uses a trusted single workspace, not multi-tenant authorization.

## Parent and child graph behavior
| Domain module | Graph decision |
|---|---|
| `cinema.py` | Direct, check pacing, lock or deterministic rewrite |
| `wrestling.py` | Book, validate match card, choreograph or rebook |
| `animation.py` | World design; hand-drawn vs dimensional treatment |
| `gaming.py` | Level design; POV vs third-person camera |
| `nostalgia.py` | Era design; attested vs restricted treatment |
| `avatar.py` | Role assignment; authorized vs original likeness |
| `memory_worlds.py` | Reconstruct supplied story; reference vs text-only |
| `retrieval.py` | Attached reference cast vs original cast |
| `production.py` | Writer then Send fan-out; cinematography, voice, music; barrier join and continuity/editing |
| `collaboration.py` | Latest feedback; changes requested vs ready, then audience summary |
| `evaluation.py` | Pass, bounded repair and recheck, or fail |
| `social.py` | Spatial format and captions; private draft vs composer preparation |
| `rendering.py` | Hold or prepare contract; no autonomous submission |

The supervisor uses mode-scoped eligible domains, optionally reordered by a configured model with exact-set validation. `Command(goto=...)` selects the next incomplete domain. Child graphs compile independently and are attached directly to the parent. Shared typed state uses `Annotated` map reducers; parallel branches write disjoint output keys. Quality checks validate shot structure and continuity; at most two repair attempts. Rights and approval are deterministic policy decisions. A requested review pauses via `interrupt()` and resumes using `Command(resume=...)` for the exact thread and revision; held/rejected projects cannot be rendered or distributed. Native calls are source-level implementations, not locally runtime-verified.

## Infrastructure and persistence
| Layer | Current implementation |
|---|---|
| UI | Responsive HTML, CSS and JS; themed media boards; orchestration explorer |
| API | Python HTTP server, shared workspace authentication, origin guard, optimistic revisions |
| Agents | LangGraph state graphs, conditional edges, Send/Command and checkpoint adapter |
| Model | OpenAI-compatible JSON or Anthropic provider, permission-scoped requests, validation, bounded retry/fallback |
| Memory | Project-scoped SQLite/optional PostgreSQL, six layers, bounded retrieval and provenance |
| Semantic | Optional pgvector hybrid scoring for caller-supplied embeddings; not wired to CLIP ingestion |
| Media | Local files, SHA-256 manifests, media-range streaming, FFmpeg montage |
| Generation | Optional Runway adapter; paid render requires explicit confirmation |
| Collaboration | Atomic JSON state under in-process lock, notes, review and polling-based watch rooms |
| Distribution | Approved composer links, manual platform workflow, optional separate YouTube uploader |
| Deployment | Docker and optional PostgreSQL Compose; CI native dependency tests |

## Data & policy boundaries
Project IDs scope memory; revision checks protect stale edits and approvals. No inferred rights or likeness consent. Model outputs are validated against nested contracts and asset allowlists; model does not control spend, publication or permissions. Native approval checkpoints are persisted in `checkpoints.sqlite` or configured PostgreSQL. Workspace files and memory are separate stores. Layer deletion does not erase checkpoints or original source media. Atomic JSON and local workers are single-process only; interrupted jobs are marked, not automatically re-submitted. Use private storage and backup state/media/checkpoints together.

## Deployment boundary
For a public service, add authenticated per-tenant roles, transactional project and job stores, private object storage, moderation, rights evidence, idempotency/outbox, durable queues, quotas, Redis/WebSocket collaboration, telemetry and load/security testing. FastAPI, Temporal, CLIP ingestion, additional video providers and Kubernetes remain planned, not claimed as active services. See [Deployment](DEPLOYMENT.md), [Memory](MEMORY_ARCHITECTURE.md), [Agent workflows](AGENT_WORKFLOWS.md) and [exact source map](GRAPH_SOURCE_MAP.md).
