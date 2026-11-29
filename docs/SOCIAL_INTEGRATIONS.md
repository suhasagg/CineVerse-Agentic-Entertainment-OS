# Social and watch-party workflows

1. Select a production and open Share & premiere, or create a watch party and choose a destination.
2. Review the editable caption, workspace/room URL and private reference preview. The artwork is not attached or uploaded.
3. Select Facebook, WhatsApp, X, YouTube, Instagram, Discord, Reddit, Telegram or LinkedIn. Explicitly approve the chosen destination.
4. `POST /api/social/prepare` validates publication status, project rights attestation, approval flag, platform and room membership, records an audit event, and returns composer preparation. The browser provides an external link; no post is automatically sent.

Facebook, WhatsApp, X, Reddit, Telegram and LinkedIn open native link composers. Instagram and Discord prepare copy and open the platform for manual sharing; YouTube opens Studio. The room hash resolves on the same trusted server and requires access; example screenshot links are not active. Shared playback uses polling and room chat, not WebSocket scale-out.

## Optional YouTube OAuth upload

Install `requirements-production.txt`, create an OAuth desktop app with YouTube Data API access, and run:

```sh
python -m integrations.youtube --client-secrets /private/client.json --video /path/movie.mp4 --title 'Original film' --rights-attested
```

Type `UPLOAD` only after reviewing rights and metadata. OAuth consent occurs in a local browser. Uploads default to private and use resumable chunks. This CLI is separate from the UI and was not live-tested. Other native publishing APIs, thumbnails, trailer generation and platform-specific video transcoding are not yet connected. No external posts or paid calls occurred during tests.
