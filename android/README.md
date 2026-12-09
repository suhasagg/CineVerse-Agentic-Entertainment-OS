# CineVerse for Android

Installable Android client for the original CineVerse workspace. The app deliberately reuses the complete responsive web studio inside an Android WebView instead of duplicating its API and UI. All planning, LangGraph, media processing, persistent memory and governance remain on the existing Python server.

## Build and install

Requires JDK 17, Gradle 8.11.1, Android SDK 36 and Android build tools. Open this directory in Android Studio, or from the repository root:

```bash
gradle -p android :app:assembleDebug
adb install -r android/app/build/outputs/apk/debug/app-debug.apk
```

For emulator development, run the server from the repo root (host loopback only):

```bash
pip install -r requirements.txt
CINEVERSE_REQUIRE_LANGGRAPH=0 HOST=127.0.0.1 PORT=8000 python app.py
```

Choose Connect and enter `http://10.0.2.2:8000` on an Android emulator. On a physical device, deploy a trusted HTTPS workspace behind a private network/VPN with the workspace password configured; enter its HTTPS origin. Release builds reject cleartext. No public server, model credentials, private media or APK signing key is bundled.

## Capabilities

- Existing Discover, Adventure Lab, Create Studio, Media Vault, production review, agent graph explorer, rooms, cinema and governance screens.
- Native document picker for selected images and video, fullscreen video, back navigation, workspace connection persistence, reload/error handling and app launcher icon.
- Same-origin in-app navigation, explicit external browser handoff, TLS certificate enforcement, no JavaScript bridge, no blanket storage/camera/microphone permission.
- Basic authentication prompt for a trusted HTTPS workspace. Server-side rights and consent, approvals, cost confirmation and audit controls remain authoritative.

## Validation and limits

This is a hybrid Android client, not a native rewrite or offline Python runtime. The server must be reachable. Google Photos OAuth and external publishing need browser/provider-specific validation; WebXR availability depends on the device/browser and is not promised in WebView. Public multi-tenant deployment requires the launch gates in the existing deployment guide. The CI workflow builds a debug APK and captures nine real workspace screens and 30 native task screens against a disposable local workspace; screenshots are committed only if the test succeeds and the branch has not advanced. Existing mobile web previews are separately labeled in the gallery. No release signing or Play Store submission is included.

[Android screenshot gallery](../docs/android/GALLERY.md) · [API](../docs/API.md) · [Deployment](../docs/DEPLOYMENT.md)

## Native mobile tasks

[30 native screens](SCREENS.md): searchable task directory, local drafts, and explicit workspace handoff.

## Release candidate

See [Google Play release preparation](PLAY_RELEASE.md) for API 36, upload-key signing and launch gates. Public deployment and store submission remain unverified.
