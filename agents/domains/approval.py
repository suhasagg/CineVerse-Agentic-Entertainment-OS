"""Checkpoint-safe approval. No I/O before interrupt: resumed node can replay."""
from agents.creative import rights

def route(s):
    if rights(s['brief']) or not s['review']['pass']:
        return 'hold'
    return 'human' if s['brief'].get('requireApproval') else 'preview'

def human(s):
    from langgraph.types import interrupt
    p = s['brief']
    response = interrupt({'kind': 'production_approval', 'project': p['id'], 'revision': p.get('revision', 1), 'title': p['title'], 'shots': p['scenes']})
    approved = isinstance(response, dict) and response.get('approved') is True
    return {'approval': {'status': 'approved' if approved else 'rejected', 'revision': p.get('revision', 1), 'engine': 'native interrupt'}}

def hold(s):
    return {'approval': {'status': 'held', 'revision': s['brief'].get('revision', 1)}}

def preview(s):
    return {'approval': {'status': 'not_requested', 'revision': s['brief'].get('revision', 1)}}
