# Six-layer memory architecture

| Layer | Stored information | Implementation |
|---|---|---|
| Working | Creative brief, phase | Graph state and scoped store |
| Episodic | Revision route and evaluation history | SQLite or optional PostgreSQL |
| Semantic | World bible, characters and continuity | Scoped lexical retrieval; optional pgvector module |
| Procedural | Workflow registry version, route, repair rules | Versioned Python contracts + store |
| Personalisation | Explicitly selected mode, era and style | Project scope inside trusted workspace |
| Reflective | Evaluation issues and repair outcomes | Evaluation records |

`memory/store.py` implements bounded reads, scoped context, upserts, provenance and deletion. `memory/semantic.py` provides optional PostgreSQL vector + lexical scoring for caller-supplied embeddings. CLIP encoding and ingestion into the active graph are not wired. For public multi-user use, derive scope from authenticated user and tenant, add consent and cross-project opt-in, and delete derived embeddings, checkpoints and source data. Local deletion only removes the selected memory layer, not checkpoint or source data. The unified workspace uses memory.sqlite. Existing database table names are retained for schema compatibility. Existing checkpoint files and threads are not migrated automatically.
