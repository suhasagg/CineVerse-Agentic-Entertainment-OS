from agents.creative import rights

def defaults(k, p, o):
    n = p['scenes']
    story = p['story']
    mode = p['mode']
    era = p.get('era', 'Contemporary')
    cast = p.get('cast', 'Original cast')
    beats = ['Opening', 'Inciting event', 'Rising tension', 'Climax', 'Resolution', 'Epilogue']
    cams = ['Wide establishing', 'Tracking', 'Close-up', 'Dynamic wide', 'Dolly', 'Pullback']
    if k == 'retrieval':
        return {'asset_ids': p.get('assets', []), 'policy': 'Selected project references only'}
    if k == 'casting':
        return {'world': mode, 'characters': cast, 'continuity_rules': 'Maintain era, wardrobe and visual identity.'}
    if k == 'writer':
        return {'title': p['title'], 'logline': story, 'arc': 'Setup → challenge → resolution'}
    if k == 'cinematography':
        return {'shots': [{'title': beats[i] if i < n - 1 else 'Resolution', 'visual': f'{story[:350]} | {cast} | {era} | {beats[i]}', 'camera': cams[i], 'dialogue': '', 'sound': 'Original ambient score'} for i in range(n)]}
    if k == 'booker':
        return {'card': ['Opening rivalry', 'Main event', 'Resolution'], 'stakes': story[:300], 'format': 'Fictional sports entertainment'}
    if k == 'choreographer':
        return {'beats': ['Entrance', 'Dramatic reversal', 'Final reveal'], 'direction': 'Theatrical narrative and cuts only'}
    if k == 'animation':
        return {'world': story[:300], 'style': p.get('style'), 'palette': 'Original coherent colors'}
    if k == 'game':
        return {'objective': story[:300], 'sequence': ['Establish level', 'Challenge', 'Reward']}
    if k == 'hollywood':
        return {'direction': story[:300], 'beats': ['Establish', 'Escalate', 'Resolve']}
    if k == 'nostalgia':
        return {'era': era, 'wardrobe': 'Period-appropriate design', 'setting': story[:300]}
    if k == 'memories':
        return {'source': story[:300], 'treatment': 'Fictionalized memory; no additional personal facts'}
    if k == 'avatar':
        return {'role': p.get('selfRole', ''), 'consent_attested': bool(p.get('consent'))}
    if k == 'voice':
        return {'direction': 'Original voice performance; consent required for real likeness', 'language': p.get('language', 'English')}
    if k == 'music':
        return {'cues': ['Opening motif', 'Tension build', 'Resolution'], 'rights': 'Original score plan'}
    if k == 'continuity':
        return {'issues': [], 'checks': ['era', 'wardrobe', 'character', 'narrative']}
    if k == 'editing':
        return {'sequence': p.get('assets', []), 'transition': 'Dissolve or match cut'}
    if k == 'collaboration':
        return {'reviews': p.get('reviews', [])[-10:], 'comments': p.get('comments', [])[-10:]}
    if k == 'audience':
        return {'votes': p.get('votes', 0), 'comment_count': len(p.get('comments', [])), 'source': 'local workspace only'}
    if k == 'spatial':
        return {'format': p.get('format', 'Cinema 16:9'), 'delivery': 'Flat-screen or supported WebXR theatre'}
    if k == 'social':
        return {'captions': {x: f"{p['title']} — discover the story." for x in ['Facebook', 'WhatsApp', 'X', 'YouTube', 'Instagram', 'Discord', 'Reddit', 'Telegram']}, 'approval': 'Required'}
    if k == 'rights':
        return {'hold': rights(p), 'attestation_only': True}
    if k == 'rendering':
        return {'status': 'awaiting explicit render approval', 'paid_provider': 'Runway', 'local_provider': 'FFmpeg'}
    return {}
