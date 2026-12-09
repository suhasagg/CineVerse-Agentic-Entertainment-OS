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

## Android app

CineVerse now includes an installable hybrid Android client for the original workspace: native media selection, fullscreen video, workspace connection and the existing responsive creator studio.

[Android setup and build](android/README.md) · [Android screenshot gallery](docs/android/GALLERY.md) · [APK build and emulator gallery CI](https://github.com/suhasagg/CineVerse-Agentic-Entertainment-OS/actions/workflows/android.yml)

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

## Meta / Facebook engineering — repository-specific visual gallery

**Social cinematic creation, collaboration and approved sharing.** Reuse app.py, agents.supervisor.run_graph, agents/domains/production.py, collaboration.py, social.py, rendering.py and deterministic rights/approval controls. Current trusted single workspace is not multi-tenant authorization. Proposed Meta-related sharing is manual or limited to approved owned business accounts.

Independent proposed adaptations; no live Meta integration, official affiliation, internal architecture or measured outcomes claimed. Validate API version, app review, permissions and platform terms before implementing.

### 01. Social creative production graph

![CineVerse-Agentic-Entertainment-OS: Social creative production graph](docs/graphics/meta-facebook/01-social-creative-production-graph.svg)

**Concept and step-by-step workflow:** Direct story and characters with authorized references, then writer produces shot contracts; specialist branches propose cinematography and audio and join at continuity review.

**Diagram reading guide:** Story brief → Character and world graph; Character and world graph → Writer; Writer → Cinematography; Writer → Voice and music; Cinematography → Continuity review; Voice and music → Continuity review. Arrows indicate proposed processing or dependency relationships, not proof of causality.

**How to adapt the current repository:** Reuse native production domain Send fan-out, disjoint output keys and barrier join; add a social export target to output metadata, not a new rendering provider.

**Expected outputs, failure handling and validation:** Missing branch or rights violation holds export; no fabricated celebrity likeness permission.

### 02. Reels and Stories format adaptation

![CineVerse-Agentic-Entertainment-OS: Reels and Stories format adaptation](docs/graphics/meta-facebook/02-reels-and-stories-format-adaptation.svg)

**Concept and step-by-step workflow:** Adapt reviewed story plan to vertical framing and caption concept, preserving continuity and explicit rights. Do not claim video rendering or publishing occurs.

**Diagram reading guide:** Reviewed master story → Vertical shot framing; Reviewed master story → Short caption draft; Vertical shot framing → Rights and continuity check; Short caption draft → Rights and continuity check. Arrows indicate proposed processing or dependency relationships, not proof of causality.

**How to adapt the current repository:** Reuse agents/domains/social.py spatial format and captions; add explicit export profiles verified against current platform specs before real use.

**Expected outputs, failure handling and validation:** Check crop boundaries, text and licensed audio; fail closed when permissions unclear.

### 03. Collaboration feedback lifecycle

![CineVerse-Agentic-Entertainment-OS: Collaboration feedback lifecycle](docs/graphics/meta-facebook/03-collaboration-feedback-lifecycle.svg)

**Concept and step-by-step workflow:** Only invited collaborators see shared project; feedback is recorded by revision, changes trigger bounded repair and review before export.

**Diagram reading guide:** Private draft → Invite by explicit link → Collect authorized feedback → Revise story → Review ready. Arrows indicate proposed processing or dependency relationships, not proof of causality.

**How to adapt the current repository:** Reuse collaboration domain feedback and changes-requested branch; implement real multi-user identity, roles and link expiry before deploying shared sessions.

**Expected outputs, failure handling and validation:** Current workspace is trusted single-user; test revoked invite and unauthorized revision access.

### 04. Likeness and reference provenance graph

![CineVerse-Agentic-Entertainment-OS: Likeness and reference provenance graph](docs/graphics/meta-facebook/04-likeness-and-reference-provenance-graph.svg)

**Concept and step-by-step workflow:** Evaluate supplied reference consent and permitted use, choose authorized likeness or original alternative, preserve source restrictions before export.

**Diagram reading guide:** Project character → Authorized reference; Authorized reference → Consent record; Project character → Original character; Consent record → Usage restriction; Usage restriction → Export decision. Arrows indicate proposed processing or dependency relationships, not proof of causality.

**How to adapt the current repository:** Reuse avatar, retrieval, nostalgia and creative rights functions; add channel-specific review evidence. No default right to celebrity/third-party likeness.

**Expected outputs, failure handling and validation:** Missing or expired authorization switches to safe original/text-only treatment or holds export.

### 05. Shared premiere experience concept

![CineVerse-Agentic-Entertainment-OS: Shared premiere experience concept](docs/graphics/meta-facebook/05-shared-premiere-experience-concept.svg)

**Concept and step-by-step workflow:** Prepare a session with user-selected invitees, separate viewing and comments from publication, and record consented reactions only.

**Diagram reading guide:** Reviewed private project → Select invitees → Create scoped session → Watch and react → Private feedback. Arrows indicate proposed processing or dependency relationships, not proof of causality.

**How to adapt the current repository:** Reuse collaboration and premiere UI concepts; implement access-controlled session service and synchronized playback if actually needed.

**Expected outputs, failure handling and validation:** No scraping Facebook friends or automatic invitation; test session expiry and removal.

### 06. Manual social composer handoff

![CineVerse-Agentic-Entertainment-OS: Manual social composer handoff](docs/graphics/meta-facebook/06-manual-social-composer-handoff.svg)

**Concept and step-by-step workflow:** Prepare approved asset references and caption, show exact destination/content and let user manually share or use separately approved owned-account adapter.

**Diagram reading guide:** Export-ready contract → Rights check → Preview caption and media → User confirms destination → Manual composer. Arrows indicate proposed processing or dependency relationships, not proof of causality.

**How to adapt the current repository:** Reuse social.py private draft/composer preparation and rendering.py hold/prepare behavior; no autonomous provider submission.

**Expected outputs, failure handling and validation:** No automatic Facebook/Instagram posts or impersonation; changed media requires new review.

### 07. Media evidence and repair loop

![CineVerse-Agentic-Entertainment-OS: Media evidence and repair loop](docs/graphics/meta-facebook/07-media-evidence-and-repair-loop.svg)

**Concept and step-by-step workflow:** Validate required shot fields and continuity, apply at most documented repair attempts, recheck rights and hold failures.

**Diagram reading guide:** Generated story plan → Check shot structure; Generated story plan → Check continuity and rights; Check shot structure → Bounded repair or fail; Check continuity and rights → Bounded repair or fail. Arrows indicate proposed processing or dependency relationships, not proof of causality.

**How to adapt the current repository:** Reuse agents/specialist.py validation and evaluation domain; introduce social export checks without overriding deterministic restrictions.

**Expected outputs, failure handling and validation:** Test malformed output, continuity mismatch and missing consent; no claimed rendered video success.

### 08. Social export verification

![CineVerse-Agentic-Entertainment-OS: Social export verification](docs/graphics/meta-facebook/08-social-export-verification.svg)

**Concept and step-by-step workflow:** Use synthetic stories and authorized reference fixtures, test graph scheduling, bounded repairs and no unauthorized publish.

**Diagram reading guide:** Independent dimensions: Rights evidence; Original character fallback; Continuity join; Caption consistency; Private session access; Manual approval. No measured values are implied.

**How to adapt the current repository:** Extend current domain tests and add proposed collaboration access/export validation before live deployment.

**Expected outputs, failure handling and validation:** No internal Meta APIs, actual social integration or official entertainment product claim.

Official references: [Meta developer docs](https://developers.facebook.com/docs/) · [Graph API](https://developers.facebook.com/docs/graph-api/overview/) · [WhatsApp Business Platform](https://developers.facebook.com/documentation/business-messaging/whatsapp/overview).

## Netflix engineering — repository-specific visual gallery

**Studio production orchestration and media continuity.** Reuse supervisor, production domain Send fan-out, specialist validation, rights/approval and six memory layers. Current trusted workspace is not a public streaming platform.

These are independent proposed adaptations informed by public engineering writing, not internal Netflix architectures, private data access, deployed integrations or measured results. All examples use fictional or appropriately licensed data.

### 01. Studio preproduction task graph

![CineVerse-Agentic-Entertainment-OS: Studio preproduction task graph](docs/graphics/netflix/01-studio-preproduction-task-graph.svg)

**Concept and step-by-step architecture:** Translate approved story into structured scene and shot contracts; dispatch visual and audio planning independently, join required results and verify continuity before production.

**Diagram reading guide:** Story brief → Script and world; Script and world → Shot planning; Script and world → Audio and design; Shot planning → Continuity review; Audio and design → Continuity review; Continuity review → Approved production plan. Arrows show proposed processing dependencies; the workflow explains conditions and joins.

**How to adapt the current repository:** Reuse agents.supervisor.run_graph and production domain specialists, disjoint state keys and barrier join. Add versioned scene/shot IDs and explicit production deliverable schema.

**Expected outputs, failure handling and validation:** Missing required role or rights evidence holds output; no claim of rendered footage.

### 02. Camera asset ingest and integrity

![CineVerse-Agentic-Entertainment-OS: Camera asset ingest and integrity](docs/graphics/netflix/02-camera-asset-ingest-and-integrity.svg)

**Concept and step-by-step architecture:** Validate source permission, checksum and media metadata before accepting asset. Preserve originals and derive metadata without changing original bytes.

**Diagram reading guide:** Authorized media → Manifest and hash; Manifest and hash → Technical metadata; Technical metadata → Private vault; Private vault → Versioned asset record. Arrows show proposed processing dependencies; the workflow explains conditions and joins.

**How to adapt the current repository:** Reuse existing media vault and ingestion controls; add media manifest, checksum verification and optional probe adapter for supported camera formats. Keep local fixtures.

**Expected outputs, failure handling and validation:** Reject altered bytes, partial upload and unsupported format; verify staged ingest before publication.

### 03. VFX shot review lifecycle

![CineVerse-Agentic-Entertainment-OS: VFX shot review lifecycle](docs/graphics/netflix/03-vfx-shot-review-lifecycle.svg)

**Concept and step-by-step architecture:** Track shot revision, reviewer notes and explicit acceptance. Revision branch produces new version and returns to review; approval applies only to exact master digest.

**Diagram reading guide:** Shot version → Render proposal; Render proposal → Editorial review; Editorial review → Requested revision; Editorial review → Approved master. Arrows show proposed processing dependencies; the workflow explains conditions and joins.

**How to adapt the current repository:** Reuse collaboration domain change-request branch and rendering hold/prepare behavior; introduce shot-level version and review records rather than mark model output final.

**Expected outputs, failure handling and validation:** Test stale feedback, changed media and unapproved export; actual render service requires implementation.

### 04. Media continuity evidence graph

![CineVerse-Agentic-Entertainment-OS: Media continuity evidence graph](docs/graphics/netflix/04-media-continuity-evidence-graph.svg)

**Concept and step-by-step architecture:** Map scene and shot evidence to character/prop/location constraints, compare with preceding shots and flag discontinuities for human review.

**Diagram reading guide:** Scene → Character wardrobe; Scene → Prop and location; Scene → Prior shot; Character wardrobe → Continuity verdict; Prop and location → Continuity verdict; Prior shot → Continuity verdict. Arrows show proposed processing dependencies; the workflow explains conditions and joins.

**How to adapt the current repository:** Reuse specialist evaluator and story memory; add explicit continuity graph and evidence references to structured shot contracts.

**Expected outputs, failure handling and validation:** Test contradicting wardrobe, missing reference and bounded repairs; no generated visual quality guaranteed.

### 05. Localization and accessibility planning

![CineVerse-Agentic-Entertainment-OS: Localization and accessibility planning](docs/graphics/netflix/05-localization-and-accessibility-planning.svg)

**Concept and step-by-step architecture:** Derive localization drafts only from approved dialogue and shot descriptions. Align timing, language, rights and human review before export.

**Diagram reading guide:** Approved scene master → Subtitle draft; Approved scene master → Audio description draft; Subtitle draft → Language and timing review; Audio description draft → Language and timing review; Language and timing review → Delivery manifest. Arrows show proposed processing dependencies; the workflow explains conditions and joins.

**How to adapt the current repository:** Extend production and audio specialists with timecoded localization output schema; actual subtitle alignment and dubbing providers are separate adapters.

**Expected outputs, failure handling and validation:** Reject unsupported translations, timing overlaps and unauthorized voice use.

### 06. Studio export release controls

![CineVerse-Agentic-Entertainment-OS: Studio export release controls](docs/graphics/netflix/06-studio-export-release-controls.svg)

**Concept and step-by-step architecture:** Require approved rights, technical completeness and exact asset version before private export. Use original or licensed characters when consent missing.

**Diagram reading guide:** Reviewed project → Likeness and rights evidence; Reviewed project → Continuity and technical check; Likeness and rights evidence → Exact export approval; Continuity and technical check → Exact export approval; Exact export approval → Private deliverable. Arrows show proposed processing dependencies; the workflow explains conditions and joins.

**How to adapt the current repository:** Reuse deterministic rights controls, evaluation and manual composer preparation; add delivery manifest with version hashes and reviewer identity.

**Expected outputs, failure handling and validation:** No unauthorized celebrity likeness, automatic Netflix delivery or claim of studio integration.

Public inspiration: [Netflix Technology Blog](https://netflixtechblog.com/production-media-management-transforming-media-workflows-by-leveraging-the-cloud-1174699e4a08). The reference describes Netflix's published work; the diagrams above are original application proposals for this repository.

## Commercial, studio and celebrity video intelligence — system design

**Focus:** Independent AI creator economy and YouTube celebrity cinema.

The existing thirteen domain graphs, creative supervisor, casting and asset vault, revision approvals, Runway adapter, local FFmpeg assembly, watch parties and manual social sharing remain the creative foundation. Use an exact rendered export from the trusted workspace; the commercial and analytics CLIs are separate operator tools, not automatically invoked by the existing UI. The original private YouTube upload adapter remains distinct from the public commercial upload route.

![Repository-specific rights and production workflow](docs/graphics/readme-rights-workflow.svg)

### Rights-cleared actor and creator commerce

See [Commercial Creator Studio](docs/COMMERCIAL_STUDIO.md) and [implementation](commerce.py).

| Component | Implemented workflow |
|---|---|
| Digital actor catalogue | Operator records fictional actors or licensed performers. Fictional actors must not imitate a real person. |
| Celebrity likeness and consent | Independent operator-reviewed contract evidence hash, creator/performer scope, commercial AI video and advertising terms, allowed platforms, dates and revocation. |
| Licensing marketplace | Private catalogue of available active grants; no licence sale, signature verification or payment transaction. |
| Rights and originality gate | Review all cast and media, exact rendered file hash, destination/channel, title, description, rights and eligibility evidence. Token overlap and duplicate video hashes are screening proxies, not copyright proof. |
| Synthetic content disclosure | Explicit synthetic-media declaration, descriptive notice, YouTube containsSyntheticMedia and made-for-kids choices. Native Meta labels require separate verification. |
| Publishing | Authorized public YouTube OAuth upload with channel check, explicit confirmation, fresh licence check and ambiguous-attempt hold. Facebook/Instagram handoff is manual in the commercial module. |
| Advertising eligibility | Operator-reviewed evidence of channel/content eligibility; monetization approval remains a platform decision. |
| Creator revenue | Import verified final net receipts for the correct publication and channel; reject overlapping periods; keep estimates separate. |
| Royalty accounting | Integer minor-unit allocations by contractual basis points; creator receives rounding residual. No money transfer. |
| Settlement | Verify external payment and reconcile exact allocations; no automated payout. |
| Rights knowledge graph | Actor, grant, release, publication, receipt, revocation and settlement relationships. |
| Revenue dashboard | Private HTML ledger by currency, role, payee and settlement state. |

The local database is trusted-operator storage. A signed document hash is not proof of authenticity or legal rights. Use only original or properly licensed assets; no deceptive endorsements. Revocation blocks subsequent release actions, but existing external posts require separate removal. Platform approval, regulatory compliance, tax, refund, dispute and payment infrastructure are external requirements.

### Video intelligence and celebrity creative analytics

![Video intelligence feedback architecture](docs/graphics/video-intelligence.svg)

See [baseline implementation](video_intelligence.py), [video intelligence architecture](docs/VIDEO_INTELLIGENCE.md), [advanced implementation](video_intelligence_advanced.py) and [advanced runbook](docs/ADVANCED_VIDEO_INTELLIGENCE.md).

![Revision-bound video intelligence workflow](docs/graphics/readme-intelligence-workflow.svg)

The modules operate on an explicitly authorized performer/creator/project/revision and exact local video hash. They use a private SQLite evidence ledger. Imported reports are tied to platform, channel, remote video ID, date window and evidence hash. Report periods cannot overlap for the same remote video; a remote ID cannot be attached to a different video revision. The operator must validate report semantics, permissions and source authenticity.

#### Video, scene and audience intelligence

| Capability | Implementation and interpretation |
|---|---|
| Video understanding | FFprobe stream, duration and resolution metadata; FFmpeg sampled grayscale frames; optional configured vision model analyzes up to ten scenes, three sampled frames per scene. This is not continuous video/audio understanding. |
| Scene segmentation | Operator-provided contiguous timestamp manifest plus sampled hard-cut candidates. Not exact automated shot boundary detection. |
| Cinematic quality | Dark/bright frame fractions, frame differences, sampled audio levels and missing-audio checks. Annotated continuity, visual artifact and sound findings are reviewed by a human. |
| Audience retention | Timestamp samples mapped to scene starts/ends with bounded tolerance. Large observed drop-offs produce draft recommendations; not causal attribution or unique-viewer survival. Repeated viewing can exceed 100%. |
| Engagement and watch duration | Actions per view and average watch seconds; completion rate only if supplied with compatible definition. No invented or cross-platform-equivalent metrics. |
| Audience sentiment | Aggregate English lexical positive/negative/unknown proxy; raw feedback is not persisted. No validated multilingual or emotion model. |
| Celebrity brand intelligence | Authorized performer ID, genre and scene tags plus reviewed brand safety annotations. No biometric recognition, sensitive inference or automatic reputation scoring. |
| Narrative intelligence | Scene-tagged outcomes, dialogue/action/hook/ending comparisons and evidence-backed edit suggestions. |
| Trailer, product placement and sport | Tagged scene and review evidence for editorial assessment; no automatic sports action recognition, ad conversion attribution or endorsement verification. |
| Multilingual and digital-actor quality | Reviewed subtitle, dubbing and consistency notes. No automatic translation, likeness matching or audio semantic quality model. |
| Safety and copyright | Reviewed human/model annotations; a hold blocks draft refinement. No automatic copyright matching or safety certification. |
| Commercial performance | Imported revenue, per-thousand-view rate and creator dashboard. Use the separate commercial ledger for finalized payable receipts where installed. |
| Historical trends | Descriptive completion baselines across at least five distinct videos. Not an expected future revenue estimate. |

#### Semantic creative memory and retrieval

The lexical graph links performer, franchise, genre, scenes and metric IDs. The advanced layer sends explicitly approved sampled frames to a configured vision endpoint; structured observations remain unreviewed until operator approval. Reviewed scene descriptions are embedded using a configured embedding API. Normalized cosine search retrieves up to ten distinct scene hits with their report IDs and contextual evidence. This is actual dense-vector retrieval plus evidence links, not a distributed GraphRAG database, automatic LLM legal reasoning or fully autonomous creative learning.

#### Predictive intelligence

The training path estimates the probability of reaching a specified views threshold within a fixed 1–90 day horizon, using only pre-release metadata features (duration, scene count, exposure, cut candidates and audio presence). It requires at least 100 distinct videos with authorized reports covering a consistent horizon; the chronological 60/20/20 train, calibration and test split must contain both target classes. A regularized logistic model is calibrated on the middle split and evaluated on held-out Brier score and reliability bins against a training-prevalence baseline. Inference is held when the candidate does not beat that baseline. No trained celebrity model, demonstrated commercial accuracy, prospective validation, causal predictor or revenue forecast is supplied.

#### Creative refinement and experimentation

1. Register a rights-cleared rendered version and import authorized metrics.
2. Examine scene-level retention, aggregate feedback, quality checks and reviewed safety annotations.
3. Approve a draft direction and preserve a hash of the evidence report.
4. Explicitly authorize a new FFmpeg clip variant; recheck the input hash and rights, block unresolved holds, write a new private MP4 without overwriting the source.
5. Register the revised video as a distinct revision. New generated scenes can be produced separately using existing authorized creative workflows; the intelligence module does not automatically invoke generation providers.
6. Run a private controlled experiment with consented participants, stable pseudonymous randomized assignment, participant cap and one verified binary completion outcome per assignment. Delivery of the assigned video is manual.
7. Compare completion differences and an approximate unadjusted 95% interval only when sample/completeness checks pass. No automatic rollout or claims of causal improvement from observational data.
8. Review and approve the next brief, then repeat with new measured outcomes.

The refinement path edits actual video bytes for a trimmed variant. It does not generate replacement scenes, rewrite models, autonomously optimize the runtime or publish externally.

#### Platform reporting and portal

- YouTube Analytics adapter: desktop OAuth read-only scope, raw aggregate and retention reports for an authorized video. Operator maps response columns and converts units; live channel access required.
- Meta Graph adapter: configured Graph API version, authorized token, verified media ID and metric field list; raw response requires explicit normalization. No native Meta A/B traffic control.
- Studio reporting: authorized aggregate import only; no Netflix private audience data or streaming telemetry connection.
- Read-only authenticated local portal: loopback-bound HTTP, token-to-creator mapping, HTML dashboard and JSON report endpoints; ownership checks and no state-changing routes. No public multi-tenant celebrity SaaS, browser login or production identity service.

### System design and data boundaries

| Layer | Responsibility |
|---|---|
| Existing creative studio | Planning, specialist agents, media generation adapters, assembly, existing approvals and manual handoff. |
| Rights/consent boundary | Verify permission and provenance outside the app; scope actor, asset, project, revision and external processing. |
| Evidence storage | SQLite transactions and immutable IDs for registered videos, reports, annotations, semantic observations, embeddings, models, edits, trials, assignments and outcomes. |
| Media inspection | Bounded local FFprobe/FFmpeg operations, optional external vision/embedding calls with explicit consent. Untrusted media requires sandboxing. |
| Analysis | Deterministic statistics, reviewed annotation holds, graph retrieval and descriptive/predictive evaluation. |
| Human-controlled actions | Review model observations, explicitly authorize private edits and experiments, independently approve distribution. |
| Presentation | JSON reports, private HTML summaries, read-only local portal and linked architecture gallery. |

### Run and validate

From the repository root, use Python 3.10+ for these independent modules (the existing creative runtime may require a newer Python version), FFmpeg and FFprobe for local media analysis. Keep the ledger, tokens, client secrets, real videos and private data outside the checkout.

```sh
python video_intelligence.py --help
python video_intelligence_advanced.py --help
python video_intelligence.py --db /private/creative.db report --video VIDEO_ID --metric REPORT_ID
python video_intelligence.py --db /private/creative.db dashboard-html --creator CREATOR_ID > /private/dashboard.html
python video_intelligence_advanced.py --db /private/creative.db serve --port 8787
python -m unittest discover -s tests -p 'test_video_intelligence*.py'
```

For the portal configure VIDEO_PORTAL_TOKENS as a map of strong tokens to creator IDs. Configure VIDEO_OPENAI_API_KEY, VIDEO_VISION_MODEL and VIDEO_EMBED_MODEL only after confirming external processing permission and provider access; configure VIDEO_META_TOKEN and VIDEO_META_GRAPH_VERSION for authorized Meta reporting. Complete JSON fixture schemas, example commands, scope, limitations and review steps are in the linked runbooks and tests.

### Verification and production readiness

The committed baseline and advanced modules include regression tests for retention, feedback, duplicate periods, rights holds, experiment comparison, ownership scope, private trial assignment, model fitting and semantic evidence search. These use synthetic data and mocked media/provider paths where applicable. A committed test is not proof of a passing test run. Check GitHub Actions and run local tests before relying on the implementation.

**Still required:** full video/audio semantic models, automatic rights-reviewed replacement-scene generation, native platform A/B traffic allocation, validated production forecasting, live provider acceptance tests, signed rights verification and revocation/deletion workflows, secure production identity and tenant isolation, media sandboxing, scaling and privacy controls. No independent production certification, actual celebrity agreement, direct Netflix integration, guaranteed monetization or automated payment is claimed.

For the rights and revenue workflow run `python commerce.py --help`; test with `python -m unittest discover -s tests -p test_commerce.py`.


## Copyright and Monetization Compliance Engine

![Copyright and monetization compliance control plane](docs/graphics/compliance-workflow.svg)

[Compliance runbook and authoritative policy references](docs/COMPLIANCE.md) · [Implementation](compliance.py) · [Regression fixtures](tests/test_compliance.py)

A separate trusted-operator compliance ledger binds a current, independently reviewed policy snapshot and asset permissions to an exact final video and release manifest. All applicable checks must pass; missing evidence, expired or superseded snapshots, revoked rights, unresolved claims, wrong scope or changed media hold release. This is a conservative internal workflow, not a legal determination or platform approval.

| Policy / control | Current implementation |
|---|---|
| YouTube Partner Program | Review current account eligibility and monetization access using official evidence; no threshold-only approval. |
| Reused and inauthentic content | Evidence-backed originality and channel review distinct from copyright; local reference candidate screening. |
| Meta Partner and Content Monetization | Account/program standing, originality, IP, brand and native labeling review. |
| Runway commercial usage and terms | Review generation/provider terms, usage restrictions and applicable branding; third-party rights remain separate. |
| Copyright infringement detection | Local SHA-256 and sampled visual average-hash matching against authorized references; candidates, not infringement determinations. |
| Celebrity digital replica and voice | Separate scoped likeness and voice grants with reviewer, expiry, territory and evidence. |
| Music and soundtrack | Composition/synchronization and master-recording grants both required when music is declared. |
| Trademark and publicity | Explicit brand-use grant when declared; no deceptive endorsement; territorial legal review. |
| Advertising suitability and eligibility | Independent review of final content and platform suitability, not guaranteed ad revenue. |
| AI disclosure and sponsorship | Explicit declarations; native label/readiness required when applicable; public YouTube adapter sends supported fields. |
| C2PA and provenance | Exact video hash, reviewed external verifier report and manifest digest; failed verification blocks release. Not native C2PA cryptographic validation. |
| DMCA notice, takedown and counter-notice | Local case state machine and verified legal closure; unresolved copyright, voice, trademark or other claims hold affected assets. No automated legal notices or statutory deadline calculation. |
| Revenue disputes | Claim and resolution ledger with verified evidence; no payment escrow or automatic reversal. |
| Policy version tracking | Immutable operator-reviewed sources, version/retrieval date, expiry and evidence hash; newer applicable snapshot requires fresh review. No web crawler. |
| Jurisdiction and territorial compliance | Explicit reviewed jurisdiction checks and scope; worldwide rights required for public social publishing without geofencing. |
| Invalid advertising traffic | Authorized daily aggregate view and click-ratio anomaly triage; review required, not verified bot detection. |

### Repository integration

The public commercial YouTube uploader in commerce.py requires CINEVERSE_COMPLIANCE_DB before OAuth and rechecks it before the upload attempt. It sends the reviewed synthetic, made-for-kids and paid-product-placement declarations. Private creative previews remain separate. Manual social publishing must run the gate and verify native disclosures independently.

Set `CINEVERSE_COMPLIANCE_DB` for the integrated release paths. Use a separate private database from the commercial ledger. Run `python compliance.py --help` and `python -m unittest discover -s tests -p test_compliance.py`. Real policy reviews, signed licences, permissioned references, channel evidence, provider credentials and external legal/technical validation are required. No automatic Content ID, legal service, platform-approved monetization, C2PA signing, real royalty payment, or production certification is claimed. All existing README graphics and detailed creative intelligence documentation remain intact.


## Native Android task screens

Explore 30 dedicated Android task-preparation screens with searchable navigation, local drafts, and explicit handoff to the original workspace. [Screen inventory and build instructions](android/SCREENS.md) · [Android emulator gallery](docs/android/GALLERY.md) · [Android builds](https://github.com/suhasagg/CineVerse-Agentic-Entertainment-OS/actions/workflows/android.yml).
