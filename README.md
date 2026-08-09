# SimManager

Menu-bar iOS Simulator control (SwiftBar/xbar plugin + helper). Boot / shutdown / erase / open,
grouped by runtime. Erase asks for confirmation. Stdlib + `xcrun simctl`.

## Install (SwiftBar)
```bash
ln -sf "$PWD/simmanager.py" \
  "$HOME/SUDARSHAN_CODE/sudarshan_repos/Config/AILaunchers/cockpit/plugins/simmanager.py"
```
Only `simmanager.py` goes in the plugin dir; it calls `simaction.py`.

## Menu
- 📱 (+ count of booted). Each simulator → Boot / Shutdown / Erase… (confirmed).
- Open Simulator.

CLI: `python3 simaction.py boot|shutdown|open|erase <UDID>` · `--about`
