# API reference

All endpoints use the same trusted workspace. JSON requests use `Content-Type: application/json`; upload uses raw media bytes. If configured, Basic auth uses `cineverse` and the workspace password. No per-user authorization. Use HTTPS via a reverse proxy for any remote trusted network access.

| Method / path | Body or parameters | Result |
|---|---|---|
| GET `/api/state` | none | projects, assets, rooms, sources, capabilities and recent audit |
| POST `/api/upload?name=...` | raw JPEG/PNG/WebP/MP4/WebM, <=30 MB | public asset metadata |
| GET `/media/{id}` | Range supported | original asset |
| POST `/api/project` | title, story, mode, cast, era, style, language, format, scenes, rights, likeness, consent, assets, selfRole, creativeNotes | asynchronous planning project |
| POST `/api/asset/edit` | id, role, note, name | asset with note |
| POST `/api/cast` | id, revision, asset, role, identity | updated cast map |
| POST `/api/timeline` | id, revision, items [{asset,start,duration,caption}] | saved shared timeline |
| POST `/api/review` | id, revision, name, decision, note | recorded review |
| POST `/api/revise` | id, revision, story | new planning revision; unpublishes |
| POST `/api/montage` | id, confirmCost=true | local FFmpeg editing job |
| POST `/api/render` | id, confirmCost=true | paid provider render if configured |
| GET `/render/{id}/movie.mp4` | Range supported | rendered movie |
| POST `/api/comment` | id, name, text | project note |
| POST `/api/vote` | id | increment workspace demand |
| POST `/api/publish` | id, confirmDistribution=true | publish to local discovery |
| POST `/api/unpublish` | id | hide from discovery |
| POST `/api/room` | id (project ID) | watch room |
| POST `/api/room/sync` | room, playing, position | shared playback update |
| POST `/api/room/chat` | room, name, text | append chat |

Responses: 200 success, 201 create, 400 invalid or rights hold, 401 shared auth required, 403 cross-origin write, 404 missing asset, 409 stale revision, 416 invalid range, 500 unexpected error. Errors contain `error`. Job states: planning, planned, rendering, rendered, failed, interrupted. Poll `/api/state` for current state. Do not retry paid render requests without reconciling provider task IDs. `confirmCost` is also used for explicit local montage approval; no external charge for local montage.

## 2.0 memory endpoints

- `GET /api/memory?project=<id>`: returns records grouped by all six layers. Existing shared workspace authentication applies.
- `POST /api/memory/forget`: JSON `{"id":"<project id>","layer":"personalization"}`. Removes layer records while idle; source and checkpoints are unaffected.
- `/api/state` now returns `nativeGraph` and `memoryLayers`; asset records include collection/provenance for imported references.


## Agent and social routes

- `GET /api/agents`: registry of 23 specialists and their criteria.
- `POST /api/social/prepare`: `{id, platform, room?, caption, approve}`. Requires published project, valid room (if supplied), rights and explicit approval. Records composer preparation only.
- `/#room=<id>`: open an existing watch party in the same workspace.


## Checkpoint approval
`POST /api/project` accepts `requireApproval: true`. `POST /api/approval` accepts `{id, revision, approved}` and checks the exact pending revision, rights and quality. Stale revision returns 409. Native mode resumes a persisted checkpoint; local mode records a local approval. Rendering and distribution still require their separate confirmations.
