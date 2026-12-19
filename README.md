# Phantom Blade Zero

### by: Ghozt910

**v1.0.0**

A controller-operated PS5 mod menu with 42 controls across Player, Combat, Inventory, Movement and three Materials subpages. Settings includes a single Unload menu action.

![Phantom Blade Zero main menu in live gameplay](main-menu.png)

*Actual v1.0.0 gameplay capture on firmware 13.60. The image shows the interface. Individual feature evidence is listed below.*

## Menu showcase

Watch the 41-second portrait UI tour of every page and all 42 controls. This is a menu preview; see the feature-status table for gameplay verification and experimental limits.

https://github.com/user-attachments/assets/79641895-4af7-4c1c-8678-884e695c4c48

## New in v1.0.0

- A 330 × 380 main menu with all five categories visible. Longer pages expand to show every option without scrolling.
- Padded highlights, bold selected text, right-aligned values and descriptions below the controls.
- Files organized under `/data/PhantomBladeZero`, with separate assets, logs and runtime folders.
- A right-side native notification on successful load and unload, with Ghozt910’s circular portrait, game name and version status.
- Touchpad surface double-tap opening and closing, plus Settings → Unload menu for replacement without restarting the console.

## Working and experimental features

✅ means observed or user-confirmed. 🟡 means implemented with remaining gameplay checks.

| Status | Feature | Current evidence |
| --- | --- | --- |
| ✅ | Menu and controls | Artwork, tray, moving highlight, double-tap opener, all five categories and complete subpage visibility checked live. |
| ✅ | Load notification | Circular creator icon and correct title/credit confirmed on screen. The native unload notification and complete cleanup path also passed live checks. |
| ✅ | Movement Speed | User confirmed 1.5× and 2×. |
| ✅ | No Clip | User confirmed smooth flight and manual R2 stop, including stopping in midair. |
| ✅ | Freeze Position | User confirmed the hold and OFF behavior. |
| ✅ | Add Selected Material | User confirmed grants. Includes 32 material choices and quantity controls. |
| ✅ | Save / Return to Saved Position | Live returns passed within the same-session, same-level 50 metre range. Wider terrain coverage remains pending. |
| ✅ | Teleport Forward | Two-metre movement and reverse return passed live. The unswept handler allows crossing obstacles. Broader wall and terrain tests remain pending. |
| ✅ | Refill Sha-Chi Essence | Usable resource refill and notification confirmed. Power Surge activation still needs a gameplay check. |
| 🟡 | Auto Parry / Perfect Deflect Window | Normal enemy deflects observed. Perfect-grade logic is implemented and offline-tested, but an actual enemy perfect parry is still unverified. |
| 🟡 | Health, Sha-Chi, damage, defense and cooldown controls | Handlers are connected. Gameplay coverage varies by control. |
| 🟡 | Jump Height / Air-Jump Assist | Jump Height was corrected after the earlier mapping failed. The corrected visible jump-height test is pending. |
| 🟡 | Unlock Weapons | All 60 native catalog IDs were confirmed owned after a sample grant. Equipping every variant and fresh-New-Game behavior need testing. |
| 🟡 | Progression / Quest items | Sample inventory grants and counts passed. All item uses, quest effects and later save persistence need testing. |
| 🟡 | Free upgrades, no fall damage, undetected and other assists | Targeted live checks passed. Wider gameplay validation remains pending. |

Read [all 42 feature statuses](FEATURE-STATUS.md) for the scope and limitations of each control.

## Compatibility

Game build **PPSA34579 / 01.304.642**. Firmware **13.60** was development-tested. Other game builds, console models and firmware combinations remain unverified.

Use an existing compatible homebrew environment, ELF loader and ps5debug-NG service.

## Quick start

1. Start the debug service and open the supported game in normal gameplay.
2. Load **PhantomBladeZero-v1.0.0.elf** using your existing ELF loader.
3. Lightly double-tap the touchpad surface to open or close the menu.
4. Use the D-pad to select or change values, X to apply, Circle to return or close, and L1/R1 to change pages.
5. Before replacing a running build, choose **Settings → Unload menu** and wait for the unloaded notification.

Gameplay assists start OFF. See [HOW-TO-LOAD.md](HOW-TO-LOAD.md) for loading, file locations and No Clip controls.

## Menu sections

- **Player** has health, Sha-Chi, Essence, Remnant Spark, status and detection controls.
- **Combat** has Attack Power Boost (OHK), multipliers, Physical Defense, cooldown, Essence refill and experimental parry controls.
- **Inventory** has Remnant Dust, medicine consumption, equipment upgrades, weapon grants and material browsing.
- **Movement** has speed, jump, No Clip, Freeze Position and position actions.
- **Materials** contains Upgrade Materials, Progression Items and Quest Items, with named selectors and quantities.
- **Settings** contains Unload menu.

## Limits

Several controls remain experimental. A successful memory readback does not establish a successful combat or quest effect. Inventory and progression grants can persist in the game save. Keep a backup before using grants. Auto Parry does not guarantee survival. Return to Saved Position is limited to the current character/session and a 50 metre same-level range.

## Credits and license

Project direction, menu design, branding and gameplay testing by **Ghozt910**. Development assistance by **OpenAI Codex**.

See [CREDITS.md](CREDITS.md), [BUILDING.md](BUILDING.md), [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) and [LICENSE](LICENSE). Code is GPL-3.0-or-later. Third-party assets retain their own terms. Independent project, unaffiliated with the game developer or platform owner.

## Report a bug

[Open a bug report](https://github.com/Ghozt910/Phantom-Blade-Zero/issues/new?template=bug_report.yml) with your console model, firmware, game build, option used, reproduction steps and expected/actual result. Screenshots or short clips help.

## Support

Enjoy my mod menus? ☕ Support my work and help keep the updates coming. Thanks for your support! 👻

[![Support on Ko-fi](assets/ko-fi-support.svg)](https://ko-fi.com/ghozt910)

<a href="https://ko-fi.com/ghozt910"><img src="assets/ko-fi-qr.png" alt="Support Ghozt910 on Ko-fi" width="220" height="220"></a>

## Download ELF

Download **PhantomBladeZero-v1.0.0.elf**, the corresponding source ZIP and **SHA256SUMS.txt** from the [v1.0.0 release](https://github.com/Ghozt910/Phantom-Blade-Zero/releases/tag/v1.0.0).
