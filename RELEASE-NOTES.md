## Phantom Blade Zero

### by: Ghozt910

**v1.0.0** brings the 42-control menu, the all-visible page layout and branded native notifications into one ELF.

![Live Phantom Blade Zero menu](https://raw.githubusercontent.com/Ghozt910/Phantom-Blade-Zero/main/main-menu.png)

### Included and improved

- Main menu sized 330 × 380 with all five categories visible.
- Longer pages show all options without scrolling, with bold selected text, padded highlights and aligned values.
- Player, Combat, Inventory, Movement, three Materials subpages and Settings → Unload menu.
- Touchpad surface double-tap opener and right-side load/unload notifications with Ghozt910’s circular portrait.
- Organized files under `/data/PhantomBladeZero`.

### Working status

- User-confirmed Movement Speed at 1.5× and 2×, smooth No Clip with R2 stop, Freeze Position and Add Selected Material.
- Live Save/Return and two-metre Teleport Forward checks passed within their documented scope.
- Essence refill and sample material, progression-item, quest-item and weapon grants passed targeted inventory checks.
- Full cleanup and reload without a console restart passed on firmware 13.60.

### Experimental limits

Auto Parry has real normal-deflect evidence. Its Perfect-grade implementation remains experimental until an actual enemy perfect parry is observed. Jump Height’s corrected visible effect, all weapon/item uses, broad terrain coverage, combat modifiers and later save persistence need more gameplay testing. A backend connection or successful readback does not establish every gameplay effect.

[All 42 feature statuses](https://github.com/Ghozt910/Phantom-Blade-Zero/blob/main/FEATURE-STATUS.md)

### Compatibility and loading

Game build **PPSA34579 / 01.304.642**. Firmware **13.60** was development-tested. Other combinations remain unverified.

Use your existing homebrew environment, debug service and ELF loader. Start the supported game, load **PhantomBladeZero-v1.0.0.elf**, then lightly double-tap the touchpad surface. D-pad selects and changes values, X applies, Circle returns/closes, and L1/R1 changes pages. Use **Settings → Unload menu** before replacing the running instance.

[How to load](https://github.com/Ghozt910/Phantom-Blade-Zero/blob/main/HOW-TO-LOAD.md) · [Credits](https://github.com/Ghozt910/Phantom-Blade-Zero/blob/main/CREDITS.md) · [Build instructions](https://github.com/Ghozt910/Phantom-Blade-Zero/blob/main/BUILDING.md)

### Report a bug

[Open a GitHub bug report](https://github.com/Ghozt910/Phantom-Blade-Zero/issues/new?template=bug_report.yml) and include your console model, firmware, game build, reproduction steps and expected/actual result.

Download the combined ELF, corresponding source ZIP and SHA256SUMS from Assets below. Inventory grants can persist, so keep a save backup before applying them. Code is GPL-3.0-or-later with retained third-party notices.

## Support

Enjoy my mod menus? ☕ Support my work and help keep the updates coming. Thanks for your support! 👻

[![Support on Ko-fi](https://raw.githubusercontent.com/Ghozt910/Phantom-Blade-Zero/main/assets/ko-fi-support.svg)](https://ko-fi.com/ghozt910)

<a href="https://ko-fi.com/ghozt910"><img src="https://raw.githubusercontent.com/Ghozt910/Phantom-Blade-Zero/main/assets/ko-fi-qr.png" alt="Support Ghozt910 on Ko-fi" width="220" height="220"></a>
