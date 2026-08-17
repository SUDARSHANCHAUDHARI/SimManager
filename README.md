<h1 align="center">SimManager</h1>

<p align="center">Runs one iOS Simulator action via `xcrun simctl`. Erase asks for confirmation first (it wipes the simulator's…</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white" alt="Python 3">
  <img src="https://img.shields.io/badge/platform-macOS-000000?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/version-1.0-6f42c1" alt="Version 1.0">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license">
</p>

Runs one iOS Simulator action via `xcrun simctl`. Erase asks for confirmation first (it wipes the simulator's data). Stdlib only.

## Screenshot

<!-- Add a screenshot at docs/screenshot.png, then uncomment:
<p align="center"><img src="docs/screenshot.png" alt="SimManager screenshot" width="640"></p>
-->
_Screenshot coming soon._

## Installation

Requires [SwiftBar](https://github.com/swiftbar/SwiftBar) (or xbar). Clone the repo, symlink the plugin into your SwiftBar plugins folder, then refresh SwiftBar.

```bash
git clone https://github.com/SUDARSHANCHAUDHARI/SimManager.git
# use your SwiftBar plugins folder (set in SwiftBar → Preferences)
ln -sf "$PWD/SimManager/simmanager.py" "$HOME/Library/Application Support/SwiftBar/Plugins/simmanager.py"
```

## Usage

```bash
python3 simaction.py boot|shutdown|open|erase <UDID>
python3 simaction.py --about
```

## Requirements

- Xcode command-line tools (`xcrun simctl`)
- Xcode command-line tools (`xcrun`)

## Tools catalog

Part of the private [SudarshanTechLabs Tools Catalog](https://github.com/SUDARSHANCHAUDHARI/ToolsCatalog), which tracks related utilities and portfolio readiness.

## About

**SimManager** v1.0 — part of the SudarshanTechLabs Tools collection.

Author: Sudarshan Chaudhari · Company: SudarshanTechLabs  
© 2026 SudarshanTechLabs. All rights reserved.  
[sunny.sudarshan@gmail.com](mailto:sunny.sudarshan@gmail.com)

Licensed under the [MIT License](LICENSE).
