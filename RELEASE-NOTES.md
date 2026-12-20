# Phantom Blade Zero v1.1.0 — Compatibility Update

### by: Ghozt910

This bug-fix update replaces the first release's startup, renderer and controller handling. It keeps the combined menu in one ELF.

![Phantom Blade Zero menu](https://raw.githubusercontent.com/Ghozt910/Phantom-Blade-Zero/main/main-menu.png)

*The screenshot and existing showcase are from v1.0.0; they are not new footage of this update.*

## Fixes and improvements

- Revised renderer startup and file I/O; the injected renderer contains no raw syscall instructions.
- Stronger startup checks, bootstrap state restoration and handling of incompatible or stale menu instances.
- Touchpad **surface double-tap** opening/closing, with verified switching between game and menu controls in the tested sessions. Physically pressing the touchpad remains a separate game input.
- Menu navigation can respond while game features are still preparing. Unavailable features stay disabled until their checks finish.
- Reduced repeated metadata reads and added a verified startup read path with fallback to the existing debug service.
- Startup menu replies are processed without blocking discovery; stale or mismatched replies cannot keep game controls blocked.
- Fixed the remote unload helper's partial-file publication problem. **Settings → Unload menu** remains the normal way to replace a running menu.
- **Graphics is hidden completely**, as it is not being offered as a supported option in this update.

## Tested compatibility and validation

**Game build: PPSA34579 / 01.304.642.** These results do not establish support for every firmware or game update.

| Firmware / console | Validation performed |
| --- | --- |
| **7.01 / PS5 FAT** | Current startup code observed live; game features prepared, surface taps received and user reported the menu working. Menu ready in **3.0s**, features in **13.7s**. |
| **10.01 / PS5** | Earlier compatibility candidates in this fix cycle passed menu/game controls, double-tap close/reopen, action readback and unload/reload. Preparation was approximately **20–26s** in the measured optimized runs. The final async candidate was not independently remeasured here. |
| **13.60 / PS5 30th Anniversary** | Earlier startup-reader candidate passed navigation, double-tap close/reopen and normal character controls. Menu ready in **2.2s**, features in **14.0s**; the compatible renderer was reused. |
| **13.60 / PS5 Pro** | Current async startup observed live, with all prior binding groups detected and zero startup read failures. User confirmed double-tap close, movement, reopen and D-pad navigation. Menu ready in **2.6s**, features in **13.7s**. |

These are individual live sessions, not guaranteed startup times. The last manual sessions were identified through their new startup markers; the user-selected launch files were not independently hashed on the consoles. The downloadable file's exact SHA-256 is provided below. Fifteen local regression groups and combined-ELF checks passed. Startup and control tests do not mean that every gameplay mod has been retested.

**4.50, 9.60, 11.40 and 13.20 remain unverified for this update.** Reports on those firmwares stay open for reporter retesting. A contributor's separately patched v1.0.0 on 9.60 is not validation of this ELF.

## Known bug: slow game-feature initialization

The menu can appear before all game features are ready. Entries may temporarily show **Unavailable** with **Preparing game features**.

- Latest 7.01 and PS5 Pro 13.60 sessions took about **14 seconds** for full readiness.
- Earlier 10.01 preparation took longer; allow roughly **14–20 seconds or more**, depending on the session.
- Wait for preparation to finish before judging a gameplay option. Repeatedly loading the ELF will not speed it up.
- The requested eight-second startup target has **not** been reached. A crash, system error or permanently blocked controls is a separate failure and should be reported.

## Loading and upgrading

1. Open the supported game in normal gameplay and start your existing ps5debug-NG service and ELF loader.
2. If a menu is running, choose **Settings → Unload menu** and wait for cleanup before loading the replacement. Circle only closes the panel.
3. Load **PhantomBladeZero-v1.1.0.elf** once, then wait for preparation.
4. Lightly double-tap the touchpad surface to open/close. Use the D-pad to navigate, X to apply and Circle to go back.
5. After a previous system/ShellUI crash, start from a clean console session before retesting.

Files remain under `/data/PhantomBladeZero`. [Loading guide](https://github.com/Ghozt910/Phantom-Blade-Zero/blob/main/HOW-TO-LOAD.md).

## Remaining feature limits

Auto Parry's perfect-grade combat behavior, broad terrain coverage, all item/weapon uses and save persistence still need wider gameplay checks. This update does not claim every mod is fully verified. See [feature-status notes](https://github.com/Ghozt910/Phantom-Blade-Zero/blob/main/FEATURE-STATUS.md). Back up saves before inventory or progression grants.

The public patch version is **v1.1.0**. The unchanged tested ELF can still identify itself internally as `1.1.0-test`; this release renames the download without recompiling it.

**ELF SHA-256:** `2edff9a3986d37730dbeedae3a97a3e0f9c864b02536b5aa720815bb9201b62f`

[Report a bug](https://github.com/Ghozt910/Phantom-Blade-Zero/issues/new?template=bug_report.yml). Include the download version/hash, console model, firmware, game build, debug/loader versions, reproduction steps and any available `menu.log`, `renderer.log` and `startup.stage`. Redact private information before attaching logs.

[Credits](https://github.com/Ghozt910/Phantom-Blade-Zero/blob/main/CREDITS.md) · [Build instructions](https://github.com/Ghozt910/Phantom-Blade-Zero/blob/main/BUILDING.md) · [License](https://github.com/Ghozt910/Phantom-Blade-Zero/blob/main/LICENSE)

## Support

Enjoy my mod menus? ☕ Support my work and help keep the updates coming. Thanks for your support! 👻

[![Support on Ko-fi](https://raw.githubusercontent.com/Ghozt910/Phantom-Blade-Zero/main/assets/ko-fi-support.svg)](https://ko-fi.com/ghozt910)

<a href="https://ko-fi.com/ghozt910"><img src="https://raw.githubusercontent.com/Ghozt910/Phantom-Blade-Zero/main/assets/ko-fi-qr.png" alt="Support Ghozt910 on Ko-fi" width="220" height="220"></a>

## Download

Download the combined ELF, matching source ZIP and `SHA256SUMS.txt` from **Assets** below.
