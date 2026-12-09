# CineVerse Android — 30 native task screens

These are native Android task-preparation forms, not fabricated live provider results. Each screen has its own title, purpose, three domain-specific editable fields, explicit local draft save and clear, and a handoff to the relevant existing responsive web workspace. Drafts are not automatically submitted, synchronized, or transferred. Search the screen directory, navigate backward/forward, or open the connected workspace. Use only non-sensitive draft text; drafts are stored in app-private preferences, not encrypted independently. Uninstall or clear app storage to remove all local drafts. The existing server remains authoritative for authentication, access, live data, media, generation and approvals.

| # | Native screen | Workspace section |
|---|---|---|
| 1 | Discover cinema | `home` |
| 2 | Community premieres | `home` |
| 3 | Adventure lab | `experiences` |
| 4 | Hollywood adventure | `experiences` |
| 5 | Dream wrestling | `experiences` |
| 6 | Animation world | `experiences` |
| 7 | Nostalgia cinema | `experiences` |
| 8 | Game-inspired cinema | `experiences` |
| 9 | Alternate endings | `experiences` |
| 10 | Memory stories | `experiences` |
| 11 | Create studio | `create` |
| 12 | Cast and self-insert | `create` |
| 13 | World building | `create` |
| 14 | Screenplay | `create` |
| 15 | Shot planning | `create` |
| 16 | Visual direction | `create` |
| 17 | Media vault | `library` |
| 18 | Reference boards | `library` |
| 19 | Media timeline | `projects` |
| 20 | Production review | `projects` |
| 21 | Story revisions | `projects` |
| 22 | Render planning | `projects` |
| 23 | Publishing review | `projects` |
| 24 | Watch parties | `rooms` |
| 25 | Room chat | `rooms` |
| 26 | Immersive cinema | `immersive` |
| 27 | Agent graph explorer | `orchestration` |
| 28 | Human checkpoint review | `orchestration` |
| 29 | Rights and consent | `governance` |
| 30 | Trust and operations | `governance` |

## Build
JDK 17, Gradle 8.9, Android SDK 35: `gradle -p android :app:assembleDebug`. Install using `adb install -r android/app/build/outputs/apk/debug/app-debug.apk`. Open **Screens** in the toolbar. Connect to your own trusted HTTPS workspace. Debug emulators may use `http://10.0.2.2:8000`. The existing CineVerse server setup is in [Android README](README.md). If a section is not visible because sign-in or rendering is pending, navigate manually after login.

## Emulator gallery
The instrumented test asserts unique titles and opens all 30 native screens before capturing actual Android screenshots. CI uploads captures and the debug APK; files in the screenshot directory only represent actual emulator output if the workflow succeeds. Native form screenshots demonstrate the preparation UI, not end-to-end server functionality. No live device validation or release signing is implied.
