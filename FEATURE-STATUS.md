## v1.1.0 compatibility update

The feature evidence below is retained from v1.0.0. The new release fixes startup/controller handling, adds tested-session compatibility notes, and hides Graphics. It does not claim that every gameplay feature has been retested. The current async path was observed on 7.01 and PS5 Pro 13.60; earlier candidates were checked on 10.01 and a 13.60 PS5 30th Anniversary. Slow full feature initialization remains a known bug. See [RELEASE-NOTES.md](RELEASE-NOTES.md) for exact scope.

---

# Feature status for v1.0.0

All 42 controls are present. The table records implemented behavior and the remaining checks. Perfect parries remain experimental. The all-visible menu, circular load notification and full unload/reload path have passed live checks on firmware 13.60.

| Control | Evidence / limitation |
| --- | --- |
| God Mode (physical) | Custom handler connected; full gameplay/persistence validation incomplete |
| Infinite Sha-Chi | Custom handler connected; full gameplay/persistence validation incomplete |
| Restore Health | Custom handler connected; full gameplay/persistence validation incomplete |
| Refill Sha-Chi | Custom handler connected; full gameplay/persistence validation incomplete |
| Infinite Sha-Chi Essence | Experimental refill toggle connected; repeated gameplay consumption not verified |
| Infinite Remnant Spark | Native refill mapping verified; bounded live decrement/refill/restoration passed. Actual Phantom Edge consumption pending. |
| Clear Status Buildup | Experimental handler; current owned schema validated, gameplay not verified |
| No Fall Damage | Experimental distance-based fall protection: current landing graph and both thresholds validated; ON writes/readback and exact OFF restoration passed live. Actual fall/landing gameplay test pending. Scripted death zones excluded. |
| Undetected by Enemies | Experimental local-player-only filter of the game sensing predicate. Native before/ON/OFF results1→0→1 passed; original bytes and executable page protection independently verified restored; filter OFF. Host tests confirm NPC/null passthrough and stale serial/class/world/controller guards. Actual enemy encounters, already-alerted enemies and scripts remain untested. Does not hide the model or change faction. |
| Attack Power Boost (OHK) | Renamed as requested. Experimental high Attack Power; one-hit kills remain unverified, especially scripted encounters. Existing behavior preserved. |
| Attack Power Multiplier | Experimental handler; live write/readback/restoration passed, visible gameplay not verified |
| Physical Defense | Experimental handler; live write/readback/restoration passed, visible gameplay not verified |
| No Switch Cooldown | Experimental per-slot/per-weapon cooldown clearing handler connected; current owned map and native layout fingerprints validated. Actual switching gameplay test pending. |
| Refill Sha-Chi Essence | One-time action: native usable Essence 1/1 and user refill notification confirmed. Power Surge activation not yet verified. |
| Auto Parry | Experimental: actual enemy normal deflects confirmed on the exact combined ELF. Nine observed guard presses and releases; no held key afterward. Uses original Deflect input/timing and incoming-frame event, a 300ms hold and 0.16s preimpact query. Repeated paused-frame taps fixed and live-checked for 20 seconds. Perfect parries, all attacks/weapons and invulnerability are not confirmed. Left OFF. |
| Perfect Deflect Window | Experimental: current getter bytecode links validated; ten difficulty timing cells scaled/read back/restored. Combat timing unverified. |
| Sha-Chi Attack Multiplier | Experimental guarded Sha-Chi Attack scaling; apply/readback/restoration passed; enemy guard effect unverified |
| Set Remnant Dust to 1M | Custom handler connected; full gameplay/persistence validation incomplete |
| Remnant Dust Amount | Custom handler connected; full gameplay/persistence validation incomplete |
| Apply Remnant Dust Amount | Custom handler connected; full gameplay/persistence validation incomplete |
| No Medicine Consumption | Partial original scope: preserves owned MedicineInfo uses; empty medicines, crafting and quest items excluded. Live decrement/restore passed; actual use unverified. |
| Material Category | UI navigation for Upgrade Materials, Progression Items and Quest Items. All three grant actions are connected; individual evidence and limitations listed below. |
| Browse Materials | UI navigation for Upgrade Materials, Progression Items and Quest Items. All three grant actions are connected; individual evidence and limitations listed below. |
| Free Equipment Upgrades | Incremental zero-cost upgrade definitions connected. All 10,039 positive Dust/material cost fields passed live zero/readback and exact OFF restoration. Reopen the game upgrade page after completion. Actual equipment upgrade/resource-consumption test pending. Story/location requirements remain. |
| Unlock Weapons | One-click native catalog weapon grant. Live grant added11 entries; independent typed-map check confirmed33 main weapons and27 Phantom Edges, all60 catalog IDs owned. Already-unlocked check passed without another grant. Includes story-specific variants; equipping/use and fresh-New-Game behavior need testing. |
| Movement Speed | Gameplay-confirmed by user at 1.5x and 2x. Existing guarded speed handler preserved. |
| Jump Height | Old component JumpZVelocity mapping failed gameplay. Corrected to verified normal-jump LaunchCharacter upward literal; 2x launch-force write/readback/Default restoration passed live in v0.1.24b. Visible jump-height test pending. |
| Air-Jump Assist | Experimental handler; current owned schema validated, gameplay not verified |
| No Clip | User-confirmed working. Smooth frame-driven flight, manual R2 stop (also in midair), no timed OFF. Multiple physical-controller R2 reason=1 stops and restoration=1 recorded. Existing 30/60/120 FPS frame/helper/actor-tick regression passed. Broad terrain and wall traversal are not exhaustively tested. |
| Freeze Position | User-confirmed working. Ground movement hold; OFF restores normal walking. Freeze Position implementation unchanged in v32. |
| Save Position | Save coordinates for this character/session; Return to Saved Position added in v0.1.25b with a 50 metre same-level limit. |
| Return to Saved Position | Live short return and multi-metre saved-position return routes passed with original coordinates restored during forward tests. Same-session50m/collision checks remain; broad terrain/menu-button testing pending. |
| Teleport Forward | Updated to an unswept 2-metre actor-facing step through obstacles. Full production step and reverse return reached targets with original coordinates restored live. Original swept version user-confirmed. Broad terrain and wall-crossing gameplay tests pending. |
| Upgrade Material | 32 named choices mapped by stable localization keys to current native catalog FNames, including numbered FNames. Matched to actual upgrade recipe ingredient IDs. Choosing a material grants nothing. |
| Material Quantity | 10, 25, 50 or 99 per press of Add Selected Material. Quantity bounds and integer overflow checked. Host tests cover all four quantities; live grants tested 10 and diagnostic quantity 1. |
| Add Selected Material | User-confirmed working in v33. Thirty-two material choices and quantity 10/25/50/99 retained. Native sample grants and independent inventory counts passed; user also applied quantity99 successfully. |
| Progression Item | Nine original choices mapped to stable native keys and typed rows. Eight English names independently resolved; Complete Memory Flower still maps to native Item_Temp_Placeholder_1 without a resolved English entry. Native sample grants verified; intended use of that placeholder and all nine gameplay uses remain unverified. |
| Item Quantity | 10, 25, 50 or 99 per Apply press. Host tests cover all choices and overflow; the game performs normal shard integration. Item grants and normal permanent effects remain applied. |
| Add Selected Item | One-click typed native grant; verifies inventory/current/lifetime counters. Checks shard-to-whole-item conservation and refreshes only local expected maxima after completed native upgrades; no maximum writes. Live Weapon Reforge Talisman62→72, Phantom Reforge Talisman61→62, absent flower entry0→1, four shards→one whole item passed. Independent nine-choice comparison confirmed expected changes only. Actual use, all nine items, growth of maxima and later save persistence remain pending. |
| Quest Item | All 21 original choices mapped by stable keys to current typed native quest rows. Each English name independently verified from the game localization map; selection alone grants nothing. |
| Quest Item Quantity | 1 by default; 10, 25, 50 or 99 per Apply press. Five-choice wrap/default and bounds tested. Requires renderer wording revision12. |
| Add Selected Quest Item | One native inventory grant per X press. Live Colorful Pinwheel1 to2 passed; independent read-only comparison of all21 choices found only that item changed and maxima unchanged. Actual quest use, all21 grants, quest completion and later save persistence remain untested. No automatic retry after ambiguous results. |

