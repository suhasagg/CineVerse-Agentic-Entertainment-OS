"""Local, deterministic editing of user-supplied media, not generative video."""
import subprocess
from pathlib import Path
from agents.creative import rights

def render_montage(p, assets, outdir, log):
    if rights(p): raise ValueError(rights(p))
    lookup={a['id']:a for a in assets}; clips=[]
    for i,row in enumerate(p['timeline']):
        a=lookup[row['asset']]; duration=str(float(row['duration'])); dest=outdir/f'edit-{i:02d}.mp4'
        log('Media editor','running',f'Normalizing clip {i+1} of {len(p["timeline"])}')
        cmd=['ffmpeg','-nostdin','-y','-v','error','-threads','2']
        if a['mime'].startswith('image/'): cmd+=['-loop','1','-i',a['path']]
        else: cmd+=['-ss',str(float(row['start'])),'-i',a['path']]
        # Uniform silent soundtrack; source audio is intentionally excluded.
        cmd+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-map','0:v:0','-map','1:a:0','-t',duration,'-vf','scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,fps=24,setsar=1','-c:v','libx264','-preset','veryfast','-threads','2','-pix_fmt','yuv420p','-c:a','aac','-shortest',str(dest)]
        subprocess.run(cmd,check=True,timeout=120); clips.append(dest)
    manifest=outdir/'edit-concat.txt'; manifest.write_text('\n'.join("file '"+x.name+"'" for x in clips))
    tmp=outdir/'movie.tmp.mp4'; subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-f','concat','-safe','1','-i',str(manifest),'-c','copy','-movflags','+faststart',str(tmp)],check=True,timeout=120); tmp.replace(outdir/'movie.mp4')
    log('Media editor','done','Local silent montage assembled from approved project assets')
