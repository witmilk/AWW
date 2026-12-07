# Plan for "Jawol" (remove Disney+, Rakuten TV, Prime Video and TV Vlaanderen)

When the user says **"Jawol"**, the user is at the PC. Claude does these steps.
Claude asks the user before each change on the PC or the TV.

## Status
- Remote Control folder on PC: NOT YET (user was on phone).
- TV Developer Mode: UNKNOWN.

## Steps for Claude
1. `list_computer_folders`. If empty: tell the user to open the Claude desktop app,
   go to Settings → Claude Code → Remote Control, and add an empty folder (not home).
2. `request_computer_folder` for that folder.
3. On the PC: find the OS and the IPv4 address.
4. Ask the user to do Developer Mode on the TV, if not done:
   Apps → `1 2 3 4 5` → Developer mode **On** → PC IP → OK → restart TV (hold power).
   Ask the user for the TV IP: Instellingen → Algemeen → Netwerk → Netwerkstatus
   (Settings → General → Network → Network Status).
5. Ask approval, then install Tizen Studio CLI (only `sdb` is needed):
   https://developer.samsung.com/smarttv/develop/getting-started/setting-up-sdk/installing-tv-sdk.html
6. Copy `tools/tv_apps.py` to the folder. Run `python tv_apps.py <TV-IP>` (no change).
7. Show the matching app IDs. Ask approval. Run
   `python tv_apps.py <TV-IP> --remove <app-id> ...`
8. If blocked: tell the user honestly. Offer option B (hide or lock the apps).
9. Update the Status above, commit, push to `claude/samsung-tv-debloat-x5yrq7`.

## Risks to tell the user
- Removal may not work on a 2016 TV (Samsung blocks it).
- A software update or Smart Hub reset can put the apps back.
- These apps do not make the TV slow when they are closed.
