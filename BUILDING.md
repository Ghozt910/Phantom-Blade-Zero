# Building the v1.1.0 compatibility fix

The source ZIP contains the corresponding PBZ sources, patched generated renderer files and required Common FPS/shsrv source snapshot. The PS5 payload SDK is installed separately. This build used SDK v0.50, Clang 18 for assembly, Clang++/Clang 23 for host regression checks and Python 3.

1. Extract the source ZIP.
2. Set `PS5_PAYLOAD_SDK` to your installed SDK directory in Ubuntu/WSL.
3. Set `PBZ_OVERLAY_SOURCE` to the included `BuildDependencies/CommonFPS` directory, or use the archive's relative default.
4. Enter `PhantomBladeZero/priority` and run `mkdir -p build out`.
5. Run `bash test-session.sh` and `bash test-bootstrap.sh`.
6. Run `bash build.sh`, then `python3 tests/startup-artifact.py`.

Use the supplied generated sources as-is. The older `prepare.py` renderer generator is not the build entry point for this patched snapshot.

The build output is `out/PhantomBladeZero-v1.1.0-test-candidate.elf`. The v1.1.0 download is a byte-identical copy of the tested candidate, publicly named `PhantomBladeZero-v1.1.0.elf`. Its internal version label remains `1.1.0-test`. Rebuilding on another setup is not promised to produce a byte-identical ELF; `SHA256SUMS.txt` identifies the published files.

The package preserves source notices and licenses. Keep them when redistributing. `SOURCE-MANIFEST.json` records archive source-file hashes; the public validation summary intentionally excludes private device addresses, local paths and raw test logs.
