# Firmware 9.60 r24 cleanup diagnostic

This issue #4 candidate checks whether denied runtime access can stop before a renderer worker exists. A permission denial may intentionally produce no menu. Firmware 9.60 hardware confirmation is pending.

Download PhantomBladeZero-v1.1.0-fw960-r24-test.elf and verify SHA256 `7aa9c4c232463015ba816d5288881fffd93f4073fae12ccd5ac2eda6f6e947a8`. Game build PPSA34579 / 01.304.642. Internal version 1.1.0-test, renderer revision 24.

The launcher tests abort/waiting publication with its original auth identity before ELF loading or worker creation. A failed check releases the inactive transferred descriptors and boot mapping, then detaches and restores the original identity. Each write, readback, descriptor close and boot unmap reports its return code and errno. Failed cleanup retains its handles and reports incomplete cleanup.

The attached preflight cannot prove permissions after detach. A later grant failure still retains potentially live worker resources, with no claim that abort terminated the worker. In that case restart before another attempt. Existing unvalidated-stop quarantine and unverified 9.60 renderer file access remain.

Ten bootstrap groups, fifteen session groups and combined-artifact checks passed locally. These checks do not emulate PS5 firmware. Credits include Higgs2023 reports and PR #5 reference patch. Original licenses remain.

For a retest, start a fresh console session after the r23 failed worker, open the supported game and debug service, load r24 once and collect the complete /data/PhantomBladeZero/logs/menu.log. Include renderer.log and startup.stage if present, or state they are absent. Report firmware, debug and loader versions, checksum, timing, UI/menu outcome, game controls and ShellUI/game PIDs before and after if available. The runtime channel, runtime preflight, cleanup and detach lines are essential. Redact unrelated private information. No saves or account data are needed.

If the menu does appear, check surface double-tap open/close, game movement after closing, Settings unload and reload. If no menu appears, report whether the game and system UI stayed responsive. Avoid repeated loads after an uncertain failure.

Corresponding source is the included source-update ZIP applied over the published v1.1.0 source. See SOURCE-UPDATE.md. The stable release stays v1.1.0.
