# Firmware 9.60 diagnostic build — r23

**Experimental issue #4 test only. Not a stable release and not confirmed working on 9.60.** A freeze/restart remains possible. The public v1.1.0 release, its downloads and main branch are unchanged.

Download `PhantomBladeZero-v1.1.0-fw960-test.elf` from this directory using GitHub's Download raw file button. Check its SHA256 before testing:

`f14106f402a7be1f4aed47337d0bf28bfcbd20d5479bb8cb7c8d3826403fbf6e`

Game build: PPSA34579 / 01.304.642. The notification/internal version still says 1.1.0-test; renderer revision 23 and the checksum identify this diagnostic candidate.

Changes: memory-only worker gate until detach; full native filesystem API entry points instead of syscall-tail reuse; actual faulting-LWP register diagnostics; guarded rollback of a proven-completed pinned frame; full-length ptrace IO checks. An unrelated fault never becomes successful startup. Unproven/incomplete frames still quarantine. The prior private data/FD layout is retained; the PR #5 `/system_tmp` relocation is not included in this test. Eight bootstrap and 15 menu/session regression groups and the combined-artifact checks passed locally; these do not emulate firmware 9.60.

Please load once after a clean restart following the earlier hang. Keep your save and settings. If it works, check menu appearance, touchpad surface double-tap close/reopen, normal game controls after closing, Settings → Unload menu, and reload without restarting. If it fails, do not stack another load in the same failed session; recover the console and then copy the logs.

Report the exact firmware, loader/payload versions, game title/version, verified ELF checksum, load outcome and approximate timing. Attach complete `/data/PhantomBladeZero/logs/menu.log`; if present, also `renderer.log` and `startup.stage` from that logs folder. Say explicitly if either is absent. The `PBZ native file APIs`, `PBZ stager`, `PBZ stop diagnostics`, runtime grant/abort/after_detach and quarantine lines are particularly useful, but keep the full log. No savegame or account details are needed; redact unrelated private information.

Corresponding source is supplied as `PhantomBladeZero-v1.1.0-fw960-test-source-update.zip` plus the original v1.1.0 source archive. See SOURCE-UPDATE.md for extraction/build instructions. SHA256SUMS.txt covers the test ELF and source update. Thanks to Higgs2023 for the reports and reference patch in PR #5; that PR has not been merged wholesale.
