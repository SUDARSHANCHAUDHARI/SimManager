#!/usr/bin/env python3
"""
simaction.py — SimManager action helper (SudarshanTechLabs)

Runs one iOS Simulator action via `xcrun simctl`. Erase asks for confirmation first
(it wipes the simulator's data). Stdlib only.

Usage:
  python3 simaction.py boot|shutdown|open|erase <UDID>
  python3 simaction.py --about
"""
import re
import sys
import json
import subprocess

ABOUT = ("\n  SimManager v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


# A real device UDID only. simctl also takes "booted" and "all", which would hit
# whichever simulator is booted, or every simulator, instead of the chosen one.
UDID_RE = re.compile(r"^[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12}$")


def notify(msg: str):
    # Text goes in as an argument, never into the AppleScript source.
    subprocess.run(["osascript", "-e", "on run argv",
                    "-e", 'display notification (item 1 of argv) with title "SimManager"',
                    "-e", "end run", msg], check=False)


def confirm(question: str) -> bool:
    r = subprocess.run(["osascript", "-e", "on run argv",
                        "-e", 'button returned of (display dialog (item 1 of argv) with title "SimManager" '
                              'buttons {"Cancel","Erase"} default button "Cancel" with icon caution)',
                        "-e", "end run", question], capture_output=True, text=True)
    return r.returncode == 0 and r.stdout.strip() == "Erase"


def device_label(udid: str) -> str:
    """'iPhone 17 (iOS 26.5, Booted)' for a UDID, or '' if simctl does not list it."""
    try:
        out = subprocess.run(["xcrun", "simctl", "list", "devices", "--json"],
                             capture_output=True, text=True, timeout=20).stdout
        for rt_key, lst in json.loads(out).get("devices", {}).items():
            for d in lst:
                if d.get("udid", "").upper() == udid.upper():
                    rt = rt_key.split(".")[-1].replace("-", " ", 1).replace("-", ".")
                    return f"{d.get('name', '?')} ({rt}, {d.get('state', '?')})"
    except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError, AttributeError):
        pass
    return ""


def simctl(*args) -> int:
    return subprocess.run(["xcrun", "simctl", *args], capture_output=True, text=True).returncode


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--about":
        print(ABOUT)
        return
    if len(sys.argv) < 3:
        print("usage: simaction.py boot|shutdown|open|erase <UDID>")
        sys.exit(2)
    action, udid = sys.argv[1], sys.argv[2]
    if action in ("boot", "shutdown", "erase") and not UDID_RE.match(udid):
        print(f"not a simulator UDID: {udid!r}")
        sys.exit(2)

    if action == "boot":
        rc = simctl("boot", udid)  # non-zero if already booted, still fine to open
        subprocess.run(["open", "-a", "Simulator"], check=False)
        notify("Booting simulator…" if rc == 0 else "Simulator already booted or boot failed")
    elif action == "shutdown":
        rc = simctl("shutdown", udid)
        notify("Simulator shut down" if rc == 0 else "Shutdown failed (already shut down?)")
    elif action == "open":
        subprocess.run(["open", "-a", "Simulator"], check=False)
    elif action == "erase":
        label = device_label(udid)
        if not label:
            notify("Erase cancelled: simulator not found")
            sys.exit(1)
        if not confirm(f"Erase {label}?\nUDID {udid}\nAll its data will be wiped."):
            return
        simctl("shutdown", udid)  # must be shut down to erase
        rc = simctl("erase", udid)
        notify("Simulator erased" if rc == 0 else "Erase failed")
    else:
        print(f"unknown action: {action}")
        sys.exit(2)


if __name__ == "__main__":
    main()
