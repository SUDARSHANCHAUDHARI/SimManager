#!/usr/bin/env python3
# <xbar.title>SimManager</xbar.title>
# <xbar.version>1.0</xbar.version>
# <xbar.author>Sudarshan</xbar.author>
# <xbar.desc>Menu-bar iOS Simulator control: boot / shutdown / erase / open.</xbar.desc>
# <xbar.dependencies>python3,xcode</xbar.dependencies>
"""SimManager — SwiftBar/xbar plugin. Lists iOS simulators; actions call simaction.py."""
import os
import sys
import json
import subprocess

HELPER = os.path.join(os.path.dirname(os.path.realpath(__file__)), "simaction.py")
PY = sys.executable or "/usr/bin/python3"


def runtime_label(key: str) -> str:
    # com.apple.CoreSimulator.SimRuntime.iOS-26-5 -> iOS 26.5
    tail = key.split(".")[-1]
    parts = tail.split("-")
    if len(parts) >= 2:
        return parts[0] + " " + ".".join(parts[1:])
    return tail


def menu_text(s) -> str:
    # SwiftBar reads "|" as the start of params (shell=, param1=...) and a newline as a new
    # item, so a simulator named "x | shell=..." would add its own menu action.
    return str(s).replace("|", "¦").replace("\r", " ").replace("\n", " ")


def devices():
    try:
        out = subprocess.run(["xcrun", "simctl", "list", "devices", "available", "--json"],
                             capture_output=True, text=True, timeout=20).stdout
        return json.loads(out).get("devices", {})
    except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError):
        return {}


def action(label, act, udid):
    print(f"-- {label} | shell={PY} param1={HELPER} param2={act} param3={udid} terminal=false refresh=true")


def main():
    devs = devices()
    booted = sum(1 for lst in devs.values() for d in lst if d.get("state") == "Booted")
    print(f"📱{(' ' + str(booted)) if booted else ''}")
    print("---")
    if not devs:
        print("No simulators / Xcode not found")
    for rt_key, lst in sorted(devs.items()):
        if not lst:
            continue
        print(runtime_label(rt_key))
        for d in lst:
            state = d.get("state", "?")
            icon = "🟢" if state == "Booted" else "⚪️"
            udid = d.get("udid", "")
            name = menu_text(d.get("name", "?"))
            print(f"{icon} {name}  ({menu_text(state)})")
            if udid.replace("-", "").isalnum():
                action("Boot", "boot", udid)
                action("Shutdown", "shutdown", udid)
                action("Erase…", "erase", udid)
            print(f"-- {name} · {menu_text(udid[:8])} | color=#8a8fa8")
    print("---")
    print(f"Open Simulator | shell={PY} param1={HELPER} param2=open param3=- terminal=false")
    print("About SimManager")
    print("-- Version: 1.0")
    print("-- Author: Sudarshan Chaudhari")
    print("-- Company: SudarshanTechLabs")
    print("-- © 2026 SudarshanTechLabs. All rights reserved.")
    print("-- sunny.sudarshan@gmail.com | href=mailto:sunny.sudarshan@gmail.com")
    print("Refresh | refresh=true")


if __name__ == "__main__":
    main()
