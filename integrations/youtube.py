"""Opt-in YouTube OAuth uploader. Run locally by a rights-authorized operator.
No credentials are stored by CineVerse and no upload occurs without explicit approval.
"""
import argparse,json
from pathlib import Path

def upload(client_secrets,video,title,description,*,approve=False,rights_attested=False):
    if not (approve is True and rights_attested is True):raise PermissionError('Explicit upload approval and rights attestation required')
    if not Path(video).is_file() or Path(video).suffix.lower() not in ('.mp4','.mov','.webm'):raise ValueError('Select an existing video file')
    if not title or len(title)>100 or len(description)>5000:raise ValueError('Invalid YouTube metadata')
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload
    flow=InstalledAppFlow.from_client_secrets_file(client_secrets,['https://www.googleapis.com/auth/youtube.upload'])
    credentials=flow.run_local_server(port=0)
    service=build('youtube','v3',credentials=credentials,cache_discovery=False)
    req=service.videos().insert(part='snippet,status',body={'snippet':{'title':title,'description':description},'status':{'privacyStatus':'private'}},media_body=MediaFileUpload(video,chunksize=8*1024*1024,resumable=True))
    response=None
    while response is None:_,response=req.next_chunk(num_retries=2)
    return {'video_id':response['id'],'privacy':'private'}

def main():
    p=argparse.ArgumentParser(description='Explicitly authorized private YouTube upload');p.add_argument('--client-secrets',required=True);p.add_argument('--video',required=True);p.add_argument('--title',required=True);p.add_argument('--description',default='');p.add_argument('--rights-attested',action='store_true');a=p.parse_args();approved=input('Upload this video privately to your authorized YouTube account? Type UPLOAD: ')=='UPLOAD';print(json.dumps(upload(a.client_secrets,a.video,a.title,a.description,approve=approved,rights_attested=a.rights_attested)))
if __name__=='__main__':main()
