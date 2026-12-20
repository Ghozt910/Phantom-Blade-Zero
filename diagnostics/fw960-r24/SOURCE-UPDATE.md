# 9.60 diagnostic source update (r24)

This archive contains the changed and added source files for the issue-specific test ELF, not a stable release. Download and extract the published v1.1.0 source first:
https://github.com/Ghozt910/Phantom-Blade-Zero/releases/download/v1.1.0/PhantomBladeZero-v1.1.0-source.zip
Base archive SHA256: 02d1e3339ca43574df8d69a0c35602d18b815ebc16c7b357919599052ae8dfeb

Extract this update into the same directory, allowing its listed source files to replace the base copies. No source deletions are required. Keep the included base dependencies, licenses and build instructions; set PS5_PAYLOAD_SDK to the installed SDK v0.50. In PhantomBladeZero/priority run bash test-bootstrap.sh, bash test-session.sh and bash build-checked.sh. The actual combined output keeps the existing name out/PhantomBladeZero-v1.1.0-test-candidate.elf; the shared copy is named PhantomBladeZero-v1.1.0-fw960-r24-test.elf.

See FW960-COMPARISON.md for permission preflight, cleanup diagnostics and remaining limitations. A denied preflight stops before creating a worker. Permission may still change after detach; later failure retains resources and requires a restart. Tested locally only; 9.60 hardware confirmation is pending. GPL-3.0-or-later and the base package's notices still apply. Thanks to Higgs2023 for the 9.60 reports and PR #5 reference patch; that PR is not merged wholesale.
