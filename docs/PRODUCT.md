# Product specification — Generative Cinema on Demand

## Vision
CineVerse turns creative intent into a personal cinema workspace. Rather than selecting a fixed movie from a catalogue, users design stories, characters, personal roles and cinematic worlds, collaborate with friends, assemble media and watch their production together. Licensed studios and performers could eventually participate in a fan-to-film marketplace.

## Audience and jobs to be done
- Movie fans: explore alternate endings, fictional sequels and genre crossovers.
- Wrestling fans: design imaginary WWE-inspired events, rivalries, entrances, championship brackets and commentary using original or licensed talent.
- Animation fans and families: turn personal memories into animated adventures; use original or properly licensed Disney characters.
- Gamers: design Sonic-inspired speed adventures, Mortal Kombat-inspired fictional combat, arcade worlds and cinematic first-person perspectives using authorized assets. These are videos, not playable games.
- Creators and friends: import clips and images, assign roles, edit timelines, review revisions, publish cleared concepts and host watch parties.
- Rights holders: evaluate demand for official adaptations and licensed interactive experiences (future marketplace).

## End-to-end experience
1. Discover a universe or a published production. Choose a genre, era, animation style, viewing format, language and 2–6 planned shots.
2. Write a brief including the storyline, desired cast, personal role and creative notes. Select references from the vault. Import personal images, videos or authorised media. Google Photos Picker requires an OAuth client and user selection.
3. Explicitly attest rights and real-likeness consent where applicable. Private planning is allowed without rights; rendering and publishing are not.
4. Start the supervisor; view the world bible, screenplay/shot plan, agent traces and evaluator result. The local engine performs deterministic planning when no LLM is configured.
5. Assign a portrait or other reference to a role in the Cast & self-insert workspace. Choose identity type: original character, own likeness, consenting person or licensed performer. Real likeness requires rights and consent flags. Mapping is metadata and reference prioritization, not proof of photorealistic replacement.
6. In Media timeline, choose and reorder approved assets, specify trim in-point and clip duration, save a shared revision, then render a local silent MP4 montage. For paid generated shots, use the provider option after planning and explicit confirmation.
7. Add notes on individual media; review the production, request changes or approve a revision; submit a revised story to regenerate planning. Stale revisions receive a conflict and must be refreshed.
8. Publish to the local workspace discovery feed only after distribution attestation; vote, copy a link or use supported OS sharing. No public social network upload or automated outreach occurs.
9. Create a watch room, invite friends on the same reachable trusted server, sync play/pause and seek and exchange chat messages. Play an assembled movie, selected reference clip or shared storyboard.
10. Use fullscreen playback or compatible WebXR flat-screen theatre; native stereoscopic and interactive spatial content are future extensions.

## Feature matrix
| Experience | Current behavior | Target expansion |
|---|---|---|
| Hollywood | Original/authorized cast brief and references | Licensed character packs, consistent multi-character performance |
| Dream wrestling | Match brief, era, rules, storyboards | Choreography, match simulation, licensed performer voices |
| Animation | Style controls and original/authorized cast | Long-form consistent animation |
| Nostalgia | Era and younger-likeness brief, consent gate | Licensed age-specific models and visual continuity QA |
| GameVerse | Game-inspired shot planning | Spatial scene rendering, playable scenes, licensed character packs |
| Self-insert | Own role, reference asset assignment, consent | Multi-person reference-conditioned generation and identity consistency checks |
| Memory Worlds | Personal media and local montage | Private semantic memory retrieval and narrative reconstruction |
| Custom video | Upload, annotation, trim/order, montage | Audio tracks, transitions, captions, video-to-video generation |
| Collaboration | Shared workspace notes, optimistic edits, review history | Authenticated project invites, roles, realtime co-editing, version branches |
| Discovery | Local published projects and votes | Moderated global catalogue, search, recommendations, abuse prevention |
| Share | Local project links, native share if supported | Rights-aware public links, short trailers and authorized social publishing |
| Watch parties | Shared playback state and text chat | Host controls, WebSocket sync, voice, reactions, polls |
| VR | Fullscreen / optional flat-screen WebXR | Apple Vision Pro native spatial, Quest, Android XR, 180/360 and VR multiplayer |
| Fan-to-film | Fan votes | Rights-holder pitching, real performer negotiation, royalty and contract workflows |

## Prepared dataset strategy
The two provided Google Photos links are configured sources, not imported datasets. Prepare an authorized manifest with source, owner, rights agreement, allowed use, identity consent, era, asset role, expiry, territories, content rating, checksum, deletion/revocation policy and evidence. Only approved assets should enter production. Do not scrape protected movies or assume ownership of a photograph implies ownership of characters. Build character packs from licensed images/video and original assets; evaluate pose/lighting/identity coverage, source provenance and deduplicate. Keep private personal media out of public training or sharing without permission. Google Picker accesses only chosen items; OAuth and provider account credentials are required.

## Monetization and product metrics (proposed)
Creator subscription, metered render credits, licensed character packs, private family cinema, studio licensing and opted-in official adaptation marketplace. Measure activation from brief to first preview, first successful render, revision count, watch completion, watch-party conversion, sharing, fan votes, retention, render costs and rights incidents. No payment, billing, studio contracts or creator payouts are implemented.

## Acceptance and limitations
The current release should run without paid APIs, clearly distinguish storyboard and real assembled video, reject rights-ineligible render/publication, preserve collaborative changes, provide playable local MP4, show provider and workspace state, and be reproducible in Chromium. It is a production-oriented trusted-workspace implementation, not a public production service or a verified Hollywood-generation system. The two Google Photos album links remain configured sources, not imported albums. Selected private files from the separate Drive folders are bundled. Real likeness generation, de-aging, provider video quality, headset support and public sharing require further testing and agreements.


## Curated reference collections
Theme boards provide visually balanced selections, selectable artwork and direct handoff into the creation studio. The Adventure Lab offers creature adventures, fairytale kingdoms, arcade quests, tournaments, alternate endings, episodes, trailers and memory stories.
