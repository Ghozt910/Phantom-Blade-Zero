# Loading Phantom Blade Zero v1.0.0

1. Open game build PPSA34579 / 01.304.642 in normal gameplay.
2. Start your existing ps5debug-NG service and compatible ELF loader.
3. Copy PhantomBladeZero-v1.0.0.elf to your loader’s payload folder, or send it through your existing loader.
4. Start the ELF once. Wait for the right-side “Phantom Blade Zero” loaded notification with Ghozt910’s circular icon.
5. Double-tap the touchpad surface lightly. Pressing the touchpad down is a separate game input.

## Menu controls

| Input | Action |
| --- | --- |
| Touchpad surface double-tap | Open / close |
| D-pad Up / Down | Select an option |
| D-pad Left / Right | Change a choice or value |
| X | Apply or toggle |
| Circle | Return, or close from the main page |
| L1 / R1 | Change pages |

## No Clip

While No Clip is enabled, use the left stick to move and the right stick to look. R1 rises and L1 descends. Press R2 to stop, including while airborne. Landing in inaccessible terrain can leave the character stuck.

## Replacing a running menu

Choose Settings → Unload menu, press X and wait for the unloaded notification. Load the replacement ELF after cleanup completes. Circle closes the panel and keeps enabled effects running. A build older than the unload lifecycle may require a console restart once before upgrading.

## Files on the PS5

The ELF creates `/data/PhantomBladeZero/assets`, `/data/PhantomBladeZero/logs` and `/data/PhantomBladeZero/runtime`. The circular icon is embedded in the ELF and published to its assets folder. Runtime files belong to the active instance. Logs are `menu.log`, `renderer.log` and `startup.stage`.

Firmware 13.60 was development-tested. Matching the supported game title and version is required.
