#!/usr/bin/env python3
"""List and remove apps on a Samsung Tizen TV with sdb (Tizen Studio).

Usage:
  python tv_apps.py <TV-IP>                 # connect and list matching apps (no change)
  python tv_apps.py <TV-IP> --remove        # ask, then remove matching apps

The TV must have Developer Mode on, with the IP of this computer.
Removal can fail on 2016 TVs if Samsung blocks it. The TV stays safe.
"""
import os
import shutil
import subprocess
import sys

TARGETS = ["disney", "rakuten", "prime", "amazon", "vlaanderen"]  # names to search for (lower case)

# Tizen 2.4 TV commands. If one does not work, the script tries the next.
LIST_CMDS = [["shell", "0", "vd_applist"], ["shell", "0", "applist"]]
REMOVE_CMDS = [["shell", "0", "vd_appuninstall"], ["uninstall"]]


def find_sdb():
    found = shutil.which("sdb")
    if found:
        return found
    home = os.path.expanduser("~")
    for p in [
        os.path.join(home, "tizen-studio", "tools", "sdb"),
        os.path.join(home, "tizen-studio", "tools", "sdb.exe"),
        r"C:\tizen-studio\tools\sdb.exe",
    ]:
        if os.path.isfile(p):
            return p
    sys.exit("sdb not found. Install Tizen Studio first.")


def run(sdb, args):
    r = subprocess.run([sdb] + args, capture_output=True, text=True, timeout=60)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    ip, remove = sys.argv[1], "--remove" in sys.argv
    sdb = find_sdb()

    code, out = run(sdb, ["connect", ip])
    print(out.strip())
    if "connected" not in out.lower():
        sys.exit("Cannot connect. Check Developer Mode and the IP address.")

    listing = ""
    for cmd in LIST_CMDS:
        code, out = run(sdb, cmd)
        if code == 0 and out.strip() and "not found" not in out.lower():
            listing = out
            break
    if not listing:
        sys.exit("Cannot list apps. Samsung probably blocks this on this TV.")

    with open("tv_applist.txt", "w", encoding="utf-8") as f:
        f.write(listing)
    print("Full app list saved to tv_applist.txt")

    hits = [l.strip() for l in listing.splitlines()
            if any(t in l.lower() for t in TARGETS)]
    if not hits:
        sys.exit("No matching apps found. Read tv_applist.txt for the app IDs.")
    print("\nMatching apps:")
    for h in hits:
        print("  " + h)

    if not remove:
        print("\nNo change made. Run again with --remove and the app ID.")
        return

    for app_id in sys.argv[2:]:
        if app_id == "--remove":
            continue
        if input(f"Remove {app_id}? Type yes: ").strip().lower() != "yes":
            print("Skipped.")
            continue
        for cmd in REMOVE_CMDS:
            code, out = run(sdb, cmd + [app_id])
            print(out.strip())
            if code == 0 and "fail" not in out.lower() and "error" not in out.lower():
                print(f"{app_id}: removed (check on the TV).")
                break
        else:
            print(f"{app_id}: removal blocked by the TV.")


if __name__ == "__main__":
    main()
