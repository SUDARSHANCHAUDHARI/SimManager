#!/usr/bin/env python3
"""
simaction.py — SimManager action helper (SudarshanTechLabs)

Runs one iOS Simulator action via `xcrun simctl`. Erase asks for confirmation first
(it wipes the simulator's data). Stdlib only.

Usage:
  python3 simaction.py boot|shutdown|open|erase <UDID>
  python3 simaction.py --about
"""
import sys
import subprocess

ABOUT = ("\n  SimManager v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


def notify(msg: str):
    subprocess.run(["osascript", "-e",
                    f'display notification "{msg}" with title "SimManager"'], check=False)


def confirm(question: str) -> bool:
    script = (f'button returned of (display dialog "{question}" with title "SimManager" '
              'buttons {"Cancel","Erase"} default button "Cancel" with icon caution)')
    r = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    return r.returncode == 0 and r.stdout.strip() == "Erase"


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

    if action == "boot":
        simctl("boot", udid)  # harmless if already booted
        subprocess.run(["open", "-a", "Simulator"], check=False)
        notify("Booting simulator…")
    elif action == "shutdown":
        simctl("shutdown", udid)
        notify("Simulator shut down")
    elif action == "open":
        subprocess.run(["open", "-a", "Simulator"], check=False)
    elif action == "erase":
        if not confirm("Erase this simulator? All its data will be wiped."):
            return
        simctl("shutdown", udid)  # must be shut down to erase
        rc = simctl("erase", udid)
        notify("Simulator erased" if rc == 0 else "Erase failed")
    else:
        print(f"unknown action: {action}")
        sys.exit(2)


if __name__ == "__main__":
    main()
