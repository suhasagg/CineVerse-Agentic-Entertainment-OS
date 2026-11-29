"""Specialist contracts: permissions describe allowed planning operations, never execute tools."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Spec:
    name:str
    instruction:str
    permissions:tuple[str,...]
    criteria:str
SPECS={k:Spec(n,p,tuple(t.split(',')),c) for k,n,p,t,c in [
('hollywood','Hollywood Director','Outline cinematic beats and production design.','brief.read,reference.read','coherent cinematic arc'),
('booker','Wrestling Booker','Design fictional match card, stakes, rivalry and outcome.','brief.read,reference.read','fictional match structure'),
('choreographer','Wrestling Choreographer','Describe theatrical story beats, camera cuts and non-instructional fictional action.','brief.read,reference.read','clear sequence and safety'),
('animation','Animation Director','Design original animated worlds, mood and stylized composition.','brief.read,reference.read','consistent visual language'),
('game','Game Cinematics Agent','Plan fictional game-inspired level, objective and cinematic beats.','brief.read,reference.read','readable game objective'),
('writer','Screenwriter','Develop original plot, dialogue and narrative arc.','brief.read,memory.read','title, logline and arc'),
('retrieval','Character Retrieval Agent','Retrieve only attached reference IDs and approved stored context; no identity inference.','reference.read,memory.read','only authorized scope references'),
('casting','Casting Agent','Assign original roles and continuity rules; real likeness only with consent.','reference.read,brief.read','cast and rights constraints'),
('avatar','Personal Avatar Agent','Plan self-insert role without inferring identity or permission.','brief.read,reference.read','explicit consent needed for likeness'),
('nostalgia','Nostalgia Agent','Plan era-specific wardrobe, setting and production design.','brief.read,reference.read','era consistency'),
('memories','Memory Reconstruction Agent','Reimagine supplied memories as fictional scenes, do not invent personal facts.','brief.read,memory.read','fictionalized and user scoped'),
('cinematography','Cinematography Agent','Plan exactly the requested number of shots with camera, visual, dialogue and sound.','brief.read,plan.read','valid shot schema and length'),
('voice','Voice Agent','Plan original dialogue and voice direction, no cloning without permission.','plan.read,brief.read','authorized voice direction'),
('music','Music Agent','Plan an original score, tempo and mood; no copyrighted song replication.','plan.read','original soundtrack cues'),
('continuity','Continuity Agent','Check character, costume, era and narrative continuity.','plan.read,memory.read','consistent sequence'),
('editing','Media Editing Agent','Propose clip order and transitions using only attached IDs.','reference.read,plan.read','valid asset IDs'),
('collaboration','Collaboration Agent','Summarize review feedback and propose revisions.','review.read,plan.read','feedback grounded in reviews'),
('social','Social Media Agent','Prepare platform-specific caption and invitation drafts, no publishing.','plan.read','no unauthorized distribution'),
('audience','Audience Intelligence Agent','Summarize observed local votes and comments, no invented analytics.','review.read','grounded local engagement'),
('spatial','Spatial Cinema Agent','Plan flat-screen or WebXR viewing layout; no unverified stereoscopic claim.','plan.read','valid viewing format'),
('rights','Rights Agent','Check explicit rights and likeness attestations; do not infer permission.','brief.read','fail closed on missing attestation'),
('evaluation','Evaluation Agent','Validate required shot fields and continuity, bounded repair.','plan.read','structural checks and review'),
('rendering','Rendering Supervisor','Prepare render job contract; external side effects require approval.','plan.read','approval and provider availability') ]}

def route_for(mode):
    domain={'Dream Wrestling':['booker','choreographer'],'Fantasy Sports':['booker','choreographer'],'Animation Universe':['animation'],'GameVerse':['game'],'Nostalgia Cinema':['nostalgia','hollywood'],'Star in Your Movie':['avatar','hollywood'],'Memory Worlds':['memories','nostalgia'],'Crossover Worlds':['game','hollywood'],'Alternate Endings':['hollywood'],'Custom Video Studio':['hollywood'],'Fan-to-Film':['hollywood'],'Creature Adventures':['animation','game'],'Fantasy Worlds':['animation','hollywood'],'Arcade Quest':['game'],'Tournament Lab':['booker','choreographer'],'Episode Studio':['nostalgia','hollywood'],'Trailer Studio':['hollywood']}.get(mode,['hollywood'])
    return ['retrieval','casting',*domain,'writer','cinematography','voice','music','continuity','editing','collaboration','audience','spatial','social','evaluation','rights','rendering']
