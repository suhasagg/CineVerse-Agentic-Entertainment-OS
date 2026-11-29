# Hierarchical agent workflows

The default runtime is `agents/supervisor.py` with 13 compiled child graphs in `agents/domains/`. The 24 roles below retain their provider permission and evaluation contracts. See [Architecture](ARCHITECTURE.md) and [Graph source map](GRAPH_SOURCE_MAP.md) for graph topologies, conditional edges, Send and native checkpoint approval. Model permission labels are scoped planning contracts, not an external tool sandbox.

| Specialist | Allowed operations | Evaluation criterion |
|---|---|---|
| Hollywood Director | brief.read, reference.read | coherent cinematic arc |
| Wrestling Booker | brief.read, reference.read | fictional match structure |
| Wrestling Choreographer | brief.read, reference.read | clear sequence and safety |
| Animation Director | brief.read, reference.read | consistent visual language |
| Game Cinematics Agent | brief.read, reference.read | readable game objective |
| Screenwriter | brief.read, memory.read | title, logline and arc |
| Character Retrieval Agent | reference.read, memory.read | only authorized scope references |
| Casting Agent | reference.read, brief.read | cast and rights constraints |
| Personal Avatar Agent | brief.read, reference.read | explicit consent needed for likeness |
| Nostalgia Agent | brief.read, reference.read | era consistency |
| Memory Reconstruction Agent | brief.read, memory.read | fictionalized and user scoped |
| Cinematography Agent | brief.read, plan.read | valid shot schema and length |
| Voice Agent | plan.read, brief.read | authorized voice direction |
| Music Agent | plan.read | original soundtrack cues |
| Continuity Agent | plan.read, memory.read | consistent sequence |
| Media Editing Agent | reference.read, plan.read | valid asset IDs |
| Collaboration Agent | review.read, plan.read | feedback grounded in reviews |
| Social Media Agent | plan.read | no unauthorized distribution |
| Audience Intelligence Agent | review.read | grounded local engagement |
| Spatial Cinema Agent | plan.read | valid viewing format |
| Rights Agent | brief.read | fail closed on missing attestation |
| Evaluation Agent | plan.read | structural checks and review |
| Rendering Supervisor | plan.read | approval and provider availability |

## Mode routes

- **Hollywood Studio:** retrieval → casting → hollywood → writer → cinematography → voice → music → continuity → editing → collaboration → audience → spatial → social → evaluation → rights → rendering
- **Dream Wrestling:** retrieval → casting → booker → choreographer → writer → cinematography → voice → music → continuity → editing → collaboration → audience → spatial → social → evaluation → rights → rendering
- **Animation Universe:** retrieval → casting → animation → writer → cinematography → voice → music → continuity → editing → collaboration → audience → spatial → social → evaluation → rights → rendering
- **Nostalgia Cinema:** retrieval → casting → nostalgia → hollywood → writer → cinematography → voice → music → continuity → editing → collaboration → audience → spatial → social → evaluation → rights → rendering
- **GameVerse:** retrieval → casting → game → writer → cinematography → voice → music → continuity → editing → collaboration → audience → spatial → social → evaluation → rights → rendering
- **Star in Your Movie:** retrieval → casting → avatar → hollywood → writer → cinematography → voice → music → continuity → editing → collaboration → audience → spatial → social → evaluation → rights → rendering
- **Memory Worlds:** retrieval → casting → memories → nostalgia → writer → cinematography → voice → music → continuity → editing → collaboration → audience → spatial → social → evaluation → rights → rendering
- **Crossover Worlds:** retrieval → casting → game → hollywood → writer → cinematography → voice → music → continuity → editing → collaboration → audience → spatial → social → evaluation → rights → rendering
- **Alternate Endings:** retrieval → casting → hollywood → writer → cinematography → voice → music → continuity → editing → collaboration → audience → spatial → social → evaluation → rights → rendering
- **Fantasy Sports:** retrieval → casting → booker → choreographer → writer → cinematography → voice → music → continuity → editing → collaboration → audience → spatial → social → evaluation → rights → rendering
- **Custom Video Studio:** retrieval → casting → hollywood → writer → cinematography → voice → music → continuity → editing → collaboration → audience → spatial → social → evaluation → rights → rendering
- **Fan-to-Film:** retrieval → casting → hollywood → writer → cinematography → voice → music → continuity → editing → collaboration → audience → spatial → social → evaluation → rights → rendering

## Approval

HTTP server approval gates protect rendering, discovery publication and social composer preparation. Native `interrupt`/`Command` resume is implemented; live native execution remains unverified here. Temporal durable queues remain future work. Existing job recovery marks interrupted jobs, not automatic paid retry.

