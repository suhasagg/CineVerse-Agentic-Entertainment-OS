# CineVerse

### Your imagination. Your story. Your cinema.

A creative entertainment workspace for building cinematic adventures, casting characters, collaborating with friends and hosting shared premieres. Choose a world, direct a story, and bring together specialist AI agents, your own media, and a human-controlled production workflow.

![Discover CineVerse](docs/screenshots/01-discover-b.jpg)

**13 domain graphs · 24 agent roles · six persistent memory layers · 111 application screens · 94 private reference images**

[Product guide](docs/PRODUCT.md) · [Architecture](docs/ARCHITECTURE.md) · [Interactive gallery](docs/GALLERY.html) · [Quick start](#quick-start) · [API](docs/API.md)

## 🌟 Beyond Watching Movies — Become Part of the Story

CineVerse reimagines entertainment as a personalised, participatory
and agent-driven creative experience. Don't just watch your favourite
cinematic worlds — imagine new adventures within them.

### 🎬 Star in Your Own Movie

Imagine exploring ancient temples alongside Dwayne Johnson, embarking
on a Tom Cruise-inspired action adventure, or entering a futuristic
world inspired by Keanu Reeves.

- Cast yourself and your friends into personalised cinematic stories.
- Define character roles, relationships, missions and storylines.
- Use personal photographs and authorised character references.
- Direct your own Hollywood-inspired adventures through specialist AI agents.

### 🏆 Create Your Dream WWE Matches

What if Seth Rollins challenged The Undertaker at WrestleMania?
What if legendary wrestlers from different generations competed
in the same championship?

- Design custom dream matches and championship tournaments.
- Bring together wrestling legends across different eras.
- Create fictional rivalries, dramatic entrances and comeback stories.
- Use dedicated Wrestling Booker and Choreographer agents to plan
  match progression, storytelling and cinematic presentation.

### 🕰️ Nostalgia Cinema — Relive Precious Hollywood Moments

Rediscover the magic of your favourite Hollywood eras through entirely
new creative possibilities.

- Reimagine iconic cinematic moments with alternative storylines.
- Create imaginary sequels to stories you wish had continued.
- Revisit beloved cinematic worlds through new adventures.
- Explore what-if scenarios, alternate endings and cross-era stories.

### 🌍 Your Favourite Worlds, Your Own Adventures

Imagine the magic of animated kingdoms, Pokémon-inspired creature
adventures, Sonic-style speed journeys and Hollywood multiverse crossovers.

- Explore enchanted kingdoms and futuristic gaming worlds.
- Create original adventures inspired by beloved entertainment genres.
- Combine characters and worlds through continuity-aware storytelling.
- Transform personal memories into imaginative cinematic experiences.

### 🍿 Create Together. Premiere Together.

Entertainment becomes a shared creative experience through collaborative
storytelling, personal casting, media editing, community discovery,
social sharing and synchronised watch parties.

Powered by **24 AI agent roles, 13 hierarchical LangGraph subgraphs
and six persistent memory layers**, CineVerse connects creative imagination
with intelligent, human-controlled production workflows.


## Product demo

[![Watch the CineVerse product demo](https://img.shields.io/badge/Watch%20Product%20Demo-Loom-625DF5?logo=loom&logoColor=white)](https://www.loom.com/share/cb0d0ffa0c624294868b7ffa71b4fb19)

[Watch the 10-minute CineVerse walkthrough on Loom](https://www.loom.com/share/cb0d0ffa0c624294868b7ffa71b4fb19) — explore creative universes, specialist agent workflows, persistent memory, personal casting, collaborative editing, local rendering, social sharing and watch parties.

## Explore the CineVerse worlds

| Experience | What you can create |
|---|---|
| Hollywood Studio | Cinematic stories, adventure settings, screenplay and shot direction |
| Dream Wrestling | Fictional cards, tournament storylines, championship rivalries |
| Animation Universe | Original or licensed animated worlds and fairytale adventures |
| GameVerse | Arcade, speedster, arena and first-person cinematic concepts |
| Nostalgia Cinema | Era-specific visual design and authorized likeness references |
| Star in Your Movie | Personal roles, consenting friends and reference casting |
| Memory Worlds | Reimagined personal moments and original cinematic journeys |
| Crossover Worlds | Combine fictional universes with coherent story direction |
| Alternate Endings | Explore a different story outcome |
| Fantasy Sports | Fictional sporting events and arena narratives |
| Custom Video Studio | Import, annotate, order and trim footage or images |
| Fan-to-Film | Pitch stories and collect local audience votes |

![Entertainment universes](docs/screenshots/02-universes.jpg)

### Adventure Lab
Eight guided experiences take you from a concept to a creative brief: creature companions, enchanted kingdoms, arcade quests, dream tournaments, alternate endings, episodes and sequels, trailer remix and time capsules. Each experience includes theme-aware visual references, story choices and a relevant agent route. These are cinematic planning experiences, not standalone playable games.

![Adventure Lab](docs/screenshots/59-adventure-lab.jpg)

### Reference collections
Browse story worlds in the media vault, select reference artwork, then carry the selection into the creation studio. Curated collections balance environments, animation, game scenes, cinematic portraits and arena imagery. Uploaded personal images and videos remain available in the vault for annotation and editing.

![Reference collections](docs/screenshots/91-reference-collections.jpg)

### Direct your production
Create a brief, specify era and style, cast a personal role, choose reference assets and review a generated shot plan. Annotate media, assemble an ordered timeline, request changes or approve a revision. Local FFmpeg montage renders selected media; optional configured generation providers can produce short shots. Rights, likeness permissions and paid render confirmation are separate controls.

![Production studio](docs/screenshots/19-production-01.jpg)

### Share and premiere together
Publish cleared projects to your local discovery feed, invite friends to the same reachable trusted workspace, synchronize playback, chat and prepare approved messages for Facebook, WhatsApp, X, YouTube, Instagram, Discord, Reddit, Telegram and LinkedIn. Share composers do not automatically post. Fullscreen cinema and compatible WebXR flat-screen theatre are available.

![Watch party](docs/screenshots/57-watch-party-sharing.jpg)

## Agent architecture

![Native LangGraph orchestration](docs/architecture.svg)

The application imports one supervisor, `agents/supervisor.py`, which attaches 13 independently compiled domain graphs. The intake stage selects eligible domains from the creative brief; an optional LLM can reorder eligible routes. The parent dispatches through `Command(goto=...)`, and the production craft graph fans out with `Send()` to cinematography, voice and music before joining at continuity and editing. Each child has its own graph construction and conditional routing; the quality graph loops through targeted repair at most twice. Native `interrupt()` pauses a requested approval and `Command(resume=...)` continues the matching checkpoint. The shared model boundary validates nested JSON, limits retries and rejects unauthorized media references. Native deployment requires LangGraph; local rules are explicitly labeled in the UI.

| Code | Responsibility |
|---|---|
| [`agents/supervisor.py`](agents/supervisor.py) | Parent graph, routing and persisted approval continuation |
| [`agents/domains/`](agents/domains/) | Explicit cinema, wrestling, animation, game, nostalgia, avatar, memory, retrieval, production, collaboration, quality, social and render graph modules |
| [`agents/domains/production.py`](agents/domains/production.py) | Send fan-out and fan-in barrier |
| [`agents/domains/evaluation.py`](agents/domains/evaluation.py) | Conditional repair loop |
| [`agents/domains/approval.py`](agents/domains/approval.py) | Native review interrupt and deterministic hold |
| [`agents/state.py`](agents/state.py) | Typed shared state and reducers |
| [`agents/runtime.py`](agents/runtime.py) | Scoped agent operations and model contracts |
| [`agents/specialist.py`](agents/specialist.py) | Output validation and bounded provider retries |
| [`agents/registry.py`](agents/registry.py) | 23 specialist roles plus supervisor |

[Exact code lines for StateGraph, conditional edges, Send, Command and interrupt](docs/GRAPH_SOURCE_MAP.md)

![Agent graph explorer](docs/screenshots/72-agent-studio.jpg)

![Parallel production graph](docs/screenshots/81-graph-production.jpg)

### Persistent memory
| Layer | Purpose |
|---|---|
| Working | Active brief and production phase |
| Episodic | Previous revision routes and outcomes |
| Semantic | World bible, character and continuity knowledge |
| Procedural | Workflow contracts, route and repair policy |
| Personalisation | Explicit project preferences |
| Reflective | Evaluation failures and repair outcomes |

Project scope, provenance, bounded retrieval and layer deletion are implemented in SQLite/optional PostgreSQL. Checkpoints are separate from memory; user/tenant authorization and full cross-project deletion require additional deployment work.

## Quick start

```bash
python -m venv .venv
# Activate the environment (Linux/macOS: source .venv/bin/activate)
pip install -r requirements.txt
CINEVERSE_REQUIRE_LANGGRAPH=1 python app.py
```

Open `http://127.0.0.1:8000`. Install FFmpeg for montage and set model/provider credentials using the variables in `.env.example`. For Windows PowerShell set `$env:CINEVERSE_REQUIRE_LANGGRAPH="1"` before running Python. For a local credential-free preview, use `CINEVERSE_REQUIRE_LANGGRAPH=0` and leave API keys unset. The Dockerfile requires native orchestration; optional PostgreSQL Compose is documented separately.

```bash
python -m unittest discover -s tests -v
pip install -r requirements-dev.txt
python tools/capture_gallery.py
```

The screenshot script requires Chromium and FFmpeg. It runs a disposable local API workspace, then captures the actual UI using a snapshot of API data. See [verification](docs/VERIFICATION.md) for the scope of tested behavior.

## Repository layout

```text
CineVerse/
├── app.py                  # Workspace API and job lifecycle
├── agents/                 # Single agent package, no legacy versions
│   ├── supervisor.py
│   ├── state.py
│   ├── runtime.py
│   ├── registry.py
│   ├── specialist.py
│   ├── creative.py
│   └── domains/            # Domain-specific graph definitions
├── memory/                 # Six-layer store and optional semantic retrieval
├── integrations/           # Authorized YouTube upload adapter
├── static/                 # Responsive creator UI
├── bundled_media/          # Private reference art and samples
├── infrastructure/         # Docker/PostgreSQL deployment
├── tests/                  # Unit, API and native graph tests
├── tools/                  # Reproducible capture tool
└── docs/                   # Architecture, product, API, gallery and provenance
```

## Implementation and Deployment Status

CineVerse is a production-oriented agentic entertainment platform designed for a single trusted workspace. Native LangGraph execution, optional PostgreSQL/pgvector integration, commercial media generation and external OAuth publishing require validation in a configured environment. The local execution path and application APIs have been tested. Voice, music, avatar, de-aging and spatial cinema specialists provide creative planning and orchestration capabilities. No public streaming service or licensed character marketplace is currently deployed.

## Copyright, Character Likeness and AI Training Disclaimer

CineVerse is an independent AI engineering and creative entertainment project developed to demonstrate hierarchical multi-agent orchestration, generative storytelling, personalised entertainment and immersive cinematic experiences.

**No copyrighted images, proprietary character datasets, celebrity likenesses or franchise-specific media have been used to train or fine-tune any AI model as part of the CineVerse project. No custom celebrity or copyrighted character models have been trained.** Reference artwork is used solely for visual demonstration, contextual retrieval, creative planning and application feature illustration, not model-weight training.

All third-party characters, celebrity likenesses, trademarks, franchise names and intellectual property remain subject to the rights of their respective owners. CineVerse is not affiliated with, endorsed by, sponsored by or officially associated with any depicted celebrity, entertainment studio, gaming company or media franchise.

The inclusion of reference artwork does not imply ownership, licensing or permission for commercial exploitation. Users must obtain appropriate intellectual property permissions and applicable consent before generating, publishing, distributing or monetising content involving protected characters or individual likenesses. Bundled reference artwork must not be redistributed without the necessary rights.

External AI models and generation providers remain subject to their respective licensing terms, training practices, usage restrictions and content policies.

See [Deployment Guide](docs/DEPLOYMENT.md), [Media Provenance](docs/MEDIA_DATASETS.md) and [Implementation Verification](docs/VERIFICATION.md) for additional details.


### Discovery & community

**Discover landing and workspace metrics** | **Twelve entertainment universes** |
--- | --- |
[![Discover landing and workspace metrics](docs/screenshots/01-discover.jpg)](docs/screenshots/01-discover.jpg) | [![Twelve entertainment universes](docs/screenshots/02-universes.jpg)](docs/screenshots/02-universes.jpg) |

**Published sample productions** |
--- |
[![Published sample productions](docs/screenshots/03-community.jpg)](docs/screenshots/03-community.jpg) |


### Creation briefs

**Creation brief: Hollywood Studio** | **Creation brief: Dream Wrestling** |
--- | --- |
[![Creation brief: Hollywood Studio](docs/screenshots/04-brief-01.jpg)](docs/screenshots/04-brief-01.jpg) | [![Creation brief: Dream Wrestling](docs/screenshots/05-brief-02.jpg)](docs/screenshots/05-brief-02.jpg) |

**Creation brief: Animation Universe** | **Creation brief: Nostalgia Cinema** |
--- | --- |
[![Creation brief: Animation Universe](docs/screenshots/06-brief-03.jpg)](docs/screenshots/06-brief-03.jpg) | [![Creation brief: Nostalgia Cinema](docs/screenshots/07-brief-04.jpg)](docs/screenshots/07-brief-04.jpg) |

**Creation brief: GameVerse** | **Creation brief: Star in Your Movie** |
--- | --- |
[![Creation brief: GameVerse](docs/screenshots/08-brief-05.jpg)](docs/screenshots/08-brief-05.jpg) | [![Creation brief: Star in Your Movie](docs/screenshots/09-brief-06.jpg)](docs/screenshots/09-brief-06.jpg) |

**Creation brief: Memory Worlds** | **Creation brief: Crossover Worlds** |
--- | --- |
[![Creation brief: Memory Worlds](docs/screenshots/10-brief-07.jpg)](docs/screenshots/10-brief-07.jpg) | [![Creation brief: Crossover Worlds](docs/screenshots/11-brief-08.jpg)](docs/screenshots/11-brief-08.jpg) |

**Creation brief: Alternate Endings** | **Creation brief: Fantasy Sports** |
--- | --- |
[![Creation brief: Alternate Endings](docs/screenshots/12-brief-09.jpg)](docs/screenshots/12-brief-09.jpg) | [![Creation brief: Fantasy Sports](docs/screenshots/13-brief-10.jpg)](docs/screenshots/13-brief-10.jpg) |

**Creation brief: Custom Video Studio** | **Creation brief: Fan-to-Film** |
--- | --- |
[![Creation brief: Custom Video Studio](docs/screenshots/14-brief-11.jpg)](docs/screenshots/14-brief-11.jpg) | [![Creation brief: Fan-to-Film](docs/screenshots/15-brief-12.jpg)](docs/screenshots/15-brief-12.jpg) |


### Media vault & production library

**Google Photos sources and media import** | **Custom assets and collaborative annotations** |
--- | --- |
[![Google Photos sources and media import](docs/screenshots/16-media-import.jpg)](docs/screenshots/16-media-import.jpg) | [![Custom assets and collaborative annotations](docs/screenshots/17-media-annotations.jpg)](docs/screenshots/17-media-annotations.jpg) |

**Production library with sample projects** |
--- |
[![Production library with sample projects](docs/screenshots/18-production-library.jpg)](docs/screenshots/18-production-library.jpg) |


### Production workspaces

**Production control and agent trace: The Atlas Protocol** | **Production control and agent trace: Clash of Titans** |
--- | --- |
[![Production control and agent trace: The Atlas Protocol](docs/screenshots/19-production-01.jpg)](docs/screenshots/19-production-01.jpg) | [![Production control and agent trace: Clash of Titans](docs/screenshots/20-production-02.jpg)](docs/screenshots/20-production-02.jpg) |

**Production control and agent trace: Lantern Kingdom** | **Production control and agent trace: Midnight on Sunset** |
--- | --- |
[![Production control and agent trace: Lantern Kingdom](docs/screenshots/21-production-03.jpg)](docs/screenshots/21-production-03.jpg) | [![Production control and agent trace: Midnight on Sunset](docs/screenshots/22-production-04.jpg)](docs/screenshots/22-production-04.jpg) |

**Production control and agent trace: Velocity Rift** | **Production control and agent trace: Beyond the Horizon** |
--- | --- |
[![Production control and agent trace: Velocity Rift](docs/screenshots/23-production-05.jpg)](docs/screenshots/23-production-05.jpg) | [![Production control and agent trace: Beyond the Horizon](docs/screenshots/24-production-06.jpg)](docs/screenshots/24-production-06.jpg) |

**Production control and agent trace: Summer of Tomorrow** | **Production control and agent trace: Seven Gates** |
--- | --- |
[![Production control and agent trace: Summer of Tomorrow](docs/screenshots/25-production-07.jpg)](docs/screenshots/25-production-07.jpg) | [![Production control and agent trace: Seven Gates](docs/screenshots/26-production-08.jpg)](docs/screenshots/26-production-08.jpg) |

**Production control and agent trace: Second Choice** | **Production control and agent trace: Final at Aurora** |
--- | --- |
[![Production control and agent trace: Second Choice](docs/screenshots/27-production-09.jpg)](docs/screenshots/27-production-09.jpg) | [![Production control and agent trace: Final at Aurora](docs/screenshots/28-production-10.jpg)](docs/screenshots/28-production-10.jpg) |

**Production control and agent trace: Postcards from Aurora** | **Production control and agent trace: City Above Clouds** |
--- | --- |
[![Production control and agent trace: Postcards from Aurora](docs/screenshots/29-production-11.jpg)](docs/screenshots/29-production-11.jpg) | [![Production control and agent trace: City Above Clouds](docs/screenshots/30-production-12.jpg)](docs/screenshots/30-production-12.jpg) |


### Casting, timeline, collaboration & distribution

**Casting workspace: The Atlas Protocol** | **Casting workspace: Clash of Titans** |
--- | --- |
[![Casting workspace: The Atlas Protocol](docs/screenshots/31-casting-01.jpg)](docs/screenshots/31-casting-01.jpg) | [![Casting workspace: Clash of Titans](docs/screenshots/32-casting-02.jpg)](docs/screenshots/32-casting-02.jpg) |

**Casting workspace: Lantern Kingdom** | **Casting workspace: Midnight on Sunset** |
--- | --- |
[![Casting workspace: Lantern Kingdom](docs/screenshots/33-casting-03.jpg)](docs/screenshots/33-casting-03.jpg) | [![Casting workspace: Midnight on Sunset](docs/screenshots/34-casting-04.jpg)](docs/screenshots/34-casting-04.jpg) |

**Casting workspace: Velocity Rift** | **Timeline workspace: The Atlas Protocol** |
--- | --- |
[![Casting workspace: Velocity Rift](docs/screenshots/35-casting-05.jpg)](docs/screenshots/35-casting-05.jpg) | [![Timeline workspace: The Atlas Protocol](docs/screenshots/36-timeline-01.jpg)](docs/screenshots/36-timeline-01.jpg) |

**Timeline workspace: Velocity Rift** | **Timeline workspace: Postcards from Aurora** |
--- | --- |
[![Timeline workspace: Velocity Rift](docs/screenshots/37-timeline-05.jpg)](docs/screenshots/37-timeline-05.jpg) | [![Timeline workspace: Postcards from Aurora](docs/screenshots/38-timeline-11.jpg)](docs/screenshots/38-timeline-11.jpg) |

**Review workspace: The Atlas Protocol** | **Review workspace: Clash of Titans** |
--- | --- |
[![Review workspace: The Atlas Protocol](docs/screenshots/39-review-01.jpg)](docs/screenshots/39-review-01.jpg) | [![Review workspace: Clash of Titans](docs/screenshots/40-review-02.jpg)](docs/screenshots/40-review-02.jpg) |

**Review workspace: Lantern Kingdom** | **Distribution workspace: The Atlas Protocol** |
--- | --- |
[![Review workspace: Lantern Kingdom](docs/screenshots/41-review-03.jpg)](docs/screenshots/41-review-03.jpg) | [![Distribution workspace: The Atlas Protocol](docs/screenshots/42-distribution-01.jpg)](docs/screenshots/42-distribution-01.jpg) |

**Distribution workspace: Clash of Titans** |
--- |
[![Distribution workspace: Clash of Titans](docs/screenshots/43-distribution-02.jpg)](docs/screenshots/43-distribution-02.jpg) |


### Cinema, governance, memory & sharing

**Watch-party directory** | **Shared local montage and party chat** |
--- | --- |
[![Watch-party directory](docs/screenshots/44-rooms.jpg)](docs/screenshots/44-rooms.jpg) | [![Shared local montage and party chat](docs/screenshots/45-watch-montage.jpg)](docs/screenshots/45-watch-montage.jpg) |

**Shared storyboard and group review** | **Fullscreen and WebXR theatre settings** |
--- | --- |
[![Shared storyboard and group review](docs/screenshots/46-watch-storyboard.jpg)](docs/screenshots/46-watch-storyboard.jpg) | [![Fullscreen and WebXR theatre settings](docs/screenshots/47-immersive.jpg)](docs/screenshots/47-immersive.jpg) |

**Rendered local montage in cinema player** | **Integration status and audit trail** |
--- | --- |
[![Rendered local montage in cinema player](docs/screenshots/48-cinema-player.jpg)](docs/screenshots/48-cinema-player.jpg) | [![Integration status and audit trail](docs/screenshots/49-governance.jpg)](docs/screenshots/49-governance.jpg) |

**Private production held by rights gate** | **Responsive mobile discovery** |
--- | --- |
[![Private production held by rights gate](docs/screenshots/50-rights-hold.jpg)](docs/screenshots/50-rights-hold.jpg) | [![Responsive mobile discovery](docs/screenshots/51-mobile-discover.jpg)](docs/screenshots/51-mobile-discover.jpg) |

**Responsive mobile creation** | **Six-layer persistent memory controls** |
--- | --- |
[![Responsive mobile creation](docs/screenshots/52-mobile-create.jpg)](docs/screenshots/52-mobile-create.jpg) | [![Six-layer persistent memory controls](docs/screenshots/53-agent-memory.jpg)](docs/screenshots/53-agent-memory.jpg) |

**Platform-specific social sharing and approval** | **Facebook composer preparation with explicit approval** |
--- | --- |
[![Platform-specific social sharing and approval](docs/screenshots/54-social-integrations.jpg)](docs/screenshots/54-social-integrations.jpg) | [![Facebook composer preparation with explicit approval](docs/screenshots/55-share-facebook.jpg)](docs/screenshots/55-share-facebook.jpg) |

**YouTube Studio publication preparation** | **Media-rich watch party with invitation, chat and social destinations** |
--- | --- |
[![YouTube Studio publication preparation](docs/screenshots/56-share-youtube.jpg)](docs/screenshots/56-share-youtube.jpg) | [![Media-rich watch party with invitation, chat and social destinations](docs/screenshots/57-watch-party-sharing.jpg)](docs/screenshots/57-watch-party-sharing.jpg) |

**WhatsApp watch-party invitation ready for approval** |
--- |
[![WhatsApp watch-party invitation ready for approval](docs/screenshots/58-watch-party-whatsapp.jpg)](docs/screenshots/58-watch-party-whatsapp.jpg) |


### Adventure Lab

**Adventure Lab: eight creative experiences** | **Additional experience cards** |
--- | --- |
[![Adventure Lab: eight creative experiences](docs/screenshots/59-adventure-lab.jpg)](docs/screenshots/59-adventure-lab.jpg) | [![Additional experience cards](docs/screenshots/60-adventure-catalog.jpg)](docs/screenshots/60-adventure-catalog.jpg) |

**Adventure Lab: creatures with curated media and selectable storyline** | **Adventure Lab: fantasy with curated media and selectable storyline** |
--- | --- |
[![Adventure Lab: creatures with curated media and selectable storyline](docs/screenshots/61-lab-creatures.jpg)](docs/screenshots/61-lab-creatures.jpg) | [![Adventure Lab: fantasy with curated media and selectable storyline](docs/screenshots/62-lab-fantasy.jpg)](docs/screenshots/62-lab-fantasy.jpg) |

**Adventure Lab: arcade with curated media and selectable storyline** | **Adventure Lab: tournament with curated media and selectable storyline** |
--- | --- |
[![Adventure Lab: arcade with curated media and selectable storyline](docs/screenshots/63-lab-arcade.jpg)](docs/screenshots/63-lab-arcade.jpg) | [![Adventure Lab: tournament with curated media and selectable storyline](docs/screenshots/64-lab-tournament.jpg)](docs/screenshots/64-lab-tournament.jpg) |

**Adventure Lab: branches with curated media and selectable storyline** | **Adventure Lab: episodes with curated media and selectable storyline** |
--- | --- |
[![Adventure Lab: branches with curated media and selectable storyline](docs/screenshots/65-lab-branches.jpg)](docs/screenshots/65-lab-branches.jpg) | [![Adventure Lab: episodes with curated media and selectable storyline](docs/screenshots/66-lab-episodes.jpg)](docs/screenshots/66-lab-episodes.jpg) |

**Adventure Lab: trailers with curated media and selectable storyline** | **Adventure Lab: memory with curated media and selectable storyline** |
--- | --- |
[![Adventure Lab: trailers with curated media and selectable storyline](docs/screenshots/67-lab-trailers.jpg)](docs/screenshots/67-lab-trailers.jpg) | [![Adventure Lab: memory with curated media and selectable storyline](docs/screenshots/68-lab-memory.jpg)](docs/screenshots/68-lab-memory.jpg) |

**Arcade quest alternate storyline and selected references** | **Adventure brief transferred to the production creation studio** |
--- | --- |
[![Arcade quest alternate storyline and selected references](docs/screenshots/69-arcade-selected.jpg)](docs/screenshots/69-arcade-selected.jpg) | [![Adventure brief transferred to the production creation studio](docs/screenshots/70-lab-to-create.jpg)](docs/screenshots/70-lab-to-create.jpg) |

**Responsive Adventure Lab on mobile** |
--- |
[![Responsive Adventure Lab on mobile](docs/screenshots/71-mobile-adventures.jpg)](docs/screenshots/71-mobile-adventures.jpg) |


### Native graph explorer, approvals & watch-party invitations

**Domain graph explorer and artwork** | **Domain conditional graph: cinema** |
--- | --- |
[![Domain graph explorer and artwork](docs/screenshots/72-agent-studio.jpg)](docs/screenshots/72-agent-studio.jpg) | [![Domain conditional graph: cinema](docs/screenshots/73-graph-cinema.jpg)](docs/screenshots/73-graph-cinema.jpg) |

**Domain conditional graph: wrestling** | **Domain conditional graph: animation** |
--- | --- |
[![Domain conditional graph: wrestling](docs/screenshots/74-graph-wrestling.jpg)](docs/screenshots/74-graph-wrestling.jpg) | [![Domain conditional graph: animation](docs/screenshots/75-graph-animation.jpg)](docs/screenshots/75-graph-animation.jpg) |

**Domain conditional graph: gaming** | **Domain conditional graph: nostalgia** |
--- | --- |
[![Domain conditional graph: gaming](docs/screenshots/76-graph-gaming.jpg)](docs/screenshots/76-graph-gaming.jpg) | [![Domain conditional graph: nostalgia](docs/screenshots/77-graph-nostalgia.jpg)](docs/screenshots/77-graph-nostalgia.jpg) |

**Domain conditional graph: avatar** | **Domain conditional graph: memory_worlds** |
--- | --- |
[![Domain conditional graph: avatar](docs/screenshots/78-graph-avatar.jpg)](docs/screenshots/78-graph-avatar.jpg) | [![Domain conditional graph: memory_worlds](docs/screenshots/79-graph-memory_worlds.jpg)](docs/screenshots/79-graph-memory_worlds.jpg) |

**Domain conditional graph: retrieval** | **Domain conditional graph: production** |
--- | --- |
[![Domain conditional graph: retrieval](docs/screenshots/80-graph-retrieval.jpg)](docs/screenshots/80-graph-retrieval.jpg) | [![Domain conditional graph: production](docs/screenshots/81-graph-production.jpg)](docs/screenshots/81-graph-production.jpg) |

**Domain conditional graph: collaboration** | **Domain conditional graph: evaluation** |
--- | --- |
[![Domain conditional graph: collaboration](docs/screenshots/82-graph-collaboration.jpg)](docs/screenshots/82-graph-collaboration.jpg) | [![Domain conditional graph: evaluation](docs/screenshots/83-graph-evaluation.jpg)](docs/screenshots/83-graph-evaluation.jpg) |

**Domain conditional graph: social** | **Domain conditional graph: rendering** |
--- | --- |
[![Domain conditional graph: social](docs/screenshots/84-graph-social.jpg)](docs/screenshots/84-graph-social.jpg) | [![Domain conditional graph: rendering](docs/screenshots/85-graph-rendering.jpg)](docs/screenshots/85-graph-rendering.jpg) |

**Checkpoint approval: pending** | **Checkpoint approval: approved** |
--- | --- |
[![Checkpoint approval: pending](docs/screenshots/86-approval-pending.jpg)](docs/screenshots/86-approval-pending.jpg) | [![Checkpoint approval: approved](docs/screenshots/87-approval-approved.jpg)](docs/screenshots/87-approval-approved.jpg) |

**Checkpoint approval: rejected** | **Telegram watch-party invitation preview** |
--- | --- |
[![Checkpoint approval: rejected](docs/screenshots/88-approval-rejected.jpg)](docs/screenshots/88-approval-rejected.jpg) | [![Telegram watch-party invitation preview](docs/screenshots/89-watch-party-telegram.jpg)](docs/screenshots/89-watch-party-telegram.jpg) |

**Responsive orchestration explorer** |
--- |
[![Responsive orchestration explorer](docs/screenshots/90-mobile-agent-studio.jpg)](docs/screenshots/90-mobile-agent-studio.jpg) |


### Themed reference boards & social composers

**Curated theme boards and selectable reference artwork** | **Curated reference board: Hollywood Studio** |
--- | --- |
[![Curated theme boards and selectable reference artwork](docs/screenshots/91-reference-collections.jpg)](docs/screenshots/91-reference-collections.jpg) | [![Curated reference board: Hollywood Studio](docs/screenshots/92-reference-hollywood-studio.jpg)](docs/screenshots/92-reference-hollywood-studio.jpg) |

**Curated reference board: Nostalgia Cinema** | **Curated reference board: GameVerse** |
--- | --- |
[![Curated reference board: Nostalgia Cinema](docs/screenshots/93-reference-nostalgia-cinema.jpg)](docs/screenshots/93-reference-nostalgia-cinema.jpg) | [![Curated reference board: GameVerse](docs/screenshots/94-reference-gameverse.jpg)](docs/screenshots/94-reference-gameverse.jpg) |

**Curated reference board: Fantasy Worlds** | **Curated reference board: Creature Adventures** |
--- | --- |
[![Curated reference board: Fantasy Worlds](docs/screenshots/95-reference-fantasy-worlds.jpg)](docs/screenshots/95-reference-fantasy-worlds.jpg) | [![Curated reference board: Creature Adventures](docs/screenshots/96-reference-creature-adventures.jpg)](docs/screenshots/96-reference-creature-adventures.jpg) |

**Curated reference board: Dream Wrestling** | **Curated reference board: Star in Your Movie** |
--- | --- |
[![Curated reference board: Dream Wrestling](docs/screenshots/97-reference-dream-wrestling.jpg)](docs/screenshots/97-reference-dream-wrestling.jpg) | [![Curated reference board: Star in Your Movie](docs/screenshots/98-reference-star-in-your-movie.jpg)](docs/screenshots/98-reference-star-in-your-movie.jpg) |

**Curated reference board: Memory Worlds** | **Curated reference board: Arcade Quest** |
--- | --- |
[![Curated reference board: Memory Worlds](docs/screenshots/99-reference-memory-worlds.jpg)](docs/screenshots/99-reference-memory-worlds.jpg) | [![Curated reference board: Arcade Quest](docs/screenshots/100-reference-arcade-quest.jpg)](docs/screenshots/100-reference-arcade-quest.jpg) |

**Curated reference board: Crossover Worlds** | **Curated reference board: Fantasy Sports** |
--- | --- |
[![Curated reference board: Crossover Worlds](docs/screenshots/101-reference-crossover-worlds.jpg)](docs/screenshots/101-reference-crossover-worlds.jpg) | [![Curated reference board: Fantasy Sports](docs/screenshots/102-reference-fantasy-sports.jpg)](docs/screenshots/102-reference-fantasy-sports.jpg) |

**Curated reference board: Custom Video Studio** | **Selected adventure reference ready for creative brief** |
--- | --- |
[![Curated reference board: Custom Video Studio](docs/screenshots/103-reference-custom-video-studio.jpg)](docs/screenshots/103-reference-custom-video-studio.jpg) | [![Selected adventure reference ready for creative brief](docs/screenshots/104-reference-selected.jpg)](docs/screenshots/104-reference-selected.jpg) |

**Theme and chosen reference carried into creation studio** | **X distribution composer preparation** |
--- | --- |
[![Theme and chosen reference carried into creation studio](docs/screenshots/105-reference-to-brief.jpg)](docs/screenshots/105-reference-to-brief.jpg) | [![X distribution composer preparation](docs/screenshots/106-share-x.jpg)](docs/screenshots/106-share-x.jpg) |

**Instagram distribution composer preparation** | **Discord distribution composer preparation** |
--- | --- |
[![Instagram distribution composer preparation](docs/screenshots/107-share-instagram.jpg)](docs/screenshots/107-share-instagram.jpg) | [![Discord distribution composer preparation](docs/screenshots/108-share-discord.jpg)](docs/screenshots/108-share-discord.jpg) |

**Reddit distribution composer preparation** | **LinkedIn distribution composer preparation** |
--- | --- |
[![Reddit distribution composer preparation](docs/screenshots/109-share-reddit.jpg)](docs/screenshots/109-share-reddit.jpg) | [![LinkedIn distribution composer preparation](docs/screenshots/110-share-linkedin.jpg)](docs/screenshots/110-share-linkedin.jpg) |

**Responsive themed reference board** |
--- |
[![Responsive themed reference board](docs/screenshots/111-mobile-reference-boards.jpg)](docs/screenshots/111-mobile-reference-boards.jpg) |


### Bundled Media

The two custom media sources are configured in the CineVerse media vault:

- [Hollywood dataset 01](https://photos.app.goo.gl/GY9AzU1WNC2EwTWQ6)
- [WWE dataset 02](https://photos.app.goo.gl/NdNDfB9NjzSBgWAo9)
- [Game Worlds 03](https://photos.app.goo.gl/zX578hu6vGg63nkQ7)
  
#### Copyright and Media Usage Disclaimer

The referenced media assets are intended solely for technical demonstration, creative prototyping, contextual retrieval and illustration of CineVerse's agentic entertainment workflows.

**No copyrighted images, videos, celebrity likenesses or proprietary character datasets have been used to train or fine-tune any AI model as part of the CineVerse project.** Media references are used for creative planning and application demonstration, not model-weight training.

All third-party images, videos, characters, celebrity likenesses, trademarks and franchise-related intellectual property remain subject to the rights of their respective owners. CineVerse does not claim ownership of these assets and is not affiliated with, endorsed by or sponsored by Hollywood studios, WWE, individual performers or other rights holders.

The inclusion of reference media does not constitute a copyright licence or grant permission for reproduction, redistribution, commercial exploitation or derivative content creation. Users must obtain all necessary licences, permissions and likeness consent before using protected media in generated or publicly distributed content.

For commercial deployment, only original, appropriately licensed or explicitly authorised media assets should be used.

