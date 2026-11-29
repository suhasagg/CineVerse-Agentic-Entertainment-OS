# Deployment and operational readiness

## Local setup
Python 3.10+, optional FFmpeg/FFprobe for montage or generated video. Run `python app.py` from the project directory. Set `CINEVERSE_DATA` to a private persistent directory; backup regularly. Set `PORT` to change port. The server defaults to 127.0.0.1. No model credentials are needed for local planning. To use actual AI, configure an OpenAI-compatible JSON-capable LLM endpoint and model; keep credentials in environment variables. Paid Runway video rendering is optional, requires account credentials and confirmation, and is not covered by live testing. Google Photos Picker needs OAuth web client configuration and an allowed browser origin.

## Container deployment (trusted environment only)
`docker build -t cineverse:2 .` then `docker run --rm -p 127.0.0.1:8000:8000 -e CINEVERSE_WORKSPACE_PASSWORD='choose-a-strong-password' -v cineverse-data:/data cineverse:2`. Username `cineverse`. Do not expose the port publicly. For trusted remote access use a TLS reverse proxy and a private network/VPN. The volume must be writable by UID 10001. Backups must include state plus media and renders; restore to a stopped workspace and preserve absolute path layout.

## Public production launch gates
- OIDC, per-tenant authorization, authenticated users, owner/editor/viewer roles, project invites, MFA and per-object access.
- PostgreSQL transaction and migration strategy, private object storage with signed URLs, durable queues and idempotency, render budget and quotas.
- Media decoding sandbox, upload malware scan, moderation for prompt/output, license registry with revocation and takedown, user consent evidence and provenance metadata.
- Streaming CDN, adaptive bitrate and real-time room service; privacy, audit integrity, retention/deletion, payment and royalty workflows.
- Dependency review, security testing, load testing, disaster recovery exercise, provider integration test, browser/device and accessibility testing.

## Verification
`python -m unittest discover -s tests -v`. For reproducible screenshots and API/browser checks: install `pip install -r requirements-dev.txt`; install Chromium at `/usr/bin/chromium` or adjust the capture script; install FFmpeg. Run `python tools/capture_gallery.py`. It uses an isolated temporary workspace, original procedural images, actual local API calls and a rendered montage, then renders an offline Chromium document from captured API state (not live browser E2E). The capture uses bundled private reference artwork plus original procedural sample assets; no paid model requests are made. The gallery does not prove physical headset performance or provider generation quality.

## 2.0 native orchestration

Install `pip install -r requirements.txt`, then set `CINEVERSE_REQUIRE_LANGGRAPH=1`. The revised Dockerfile installs native graph/checkpoint dependencies and copies bundled private references. Persist `/data` for workspace state, media, SQLite memory and checkpoints. Do not publicly redistribute the private assets. See ARCHITECTURE.md for launch gates and verification limitations.


## Optional PostgreSQL

Install `requirements-production.txt`, configure `CINEVERSE_POSTGRES_DSN`, and use `docker compose -f infrastructure/compose.yml up --build` after setting passwords and DSN. The pgvector extension may require administrator privileges. Native Postgres and Compose deployment were not executed in the delivery environment.

