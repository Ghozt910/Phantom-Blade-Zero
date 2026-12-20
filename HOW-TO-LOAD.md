# Loading Phantom Blade Zero v1.1.0

This is the startup/compatibility fix for v1.0.0. Supported game build: **PPSA34579 / 01.304.642**.

1. Open the game in normal gameplay and start your existing ps5debug-NG service and compatible ELF loader.
2. If a menu is already running, choose **Settings → Unload menu** and wait for the unloaded notification. Circle closes the panel but does not unload it.
3. Load **PhantomBladeZero-v1.1.0.elf** once.
4. The menu may appear while game features are still preparing. **Known bug:** preparation takes about 14 seconds in recent 7.01/PS5 Pro 13.60 sessions, and can take longer elsewhere. Wait for **Preparing game features** to disappear and entries to become available.
5. Lightly double-tap the touchpad surface to open or close the menu. Do not physically click the touchpad for this gesture; a physical click remains a separate game input.

## Controls

| Input | Action |
| --- | --- |
| Touchpad surface double-tap | Open / close |
| D-pad Up / Down | Select an option |
| D-pad Left / Right | Change a choice or value |
| X | Apply or toggle |
| Circle | Return, or close from the main page |
| L1 / R1 | Change pages |

No Clip uses the left stick to move, right stick to look, R1 to rise and L1 to descend. **R2 stops No Clip**, including in midair. Choose a safe landing place.

## Replacing an older build

Use **Settings → Unload menu** before loading this ELF. After a system/ShellUI crash, start from a clean console session before retesting. If an older menu cannot unload, restart the console, reopen the game and debug service, then load the new ELF once. Repeated payload loads during preparation do not make it faster.

## Files and version label

The menu creates `assets`, `logs` and `runtime` under `/data/PhantomBladeZero`. Diagnostic files include `logs/menu.log`, `logs/renderer.log` and `logs/startup.stage`; some may not exist after an early startup failure.

The public release is **v1.1.0**. Internal logs/notifications can still show `1.1.0-test`, because the tested binary was renamed without recompiling it. Check `SHA256SUMS.txt` to identify the download.

## Compatibility and bug reports

7.01, 10.01 and 13.60 have live tests during this fix cycle, with different candidate/session coverage. The current async path was observed on 7.01 and PS5 Pro 13.60. Read the [release notes](RELEASE-NOTES.md) for exact scope; other firmware and game builds are not automatically supported.

If loading still crashes or controls remain blocked, [report it](https://github.com/Ghozt910/Phantom-Blade-Zero/issues/new?template=bug_report.yml) with your console, firmware, game build, debug/loader versions and any available logs. Redact private information first.
