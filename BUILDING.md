# Building v1.0.0

The corresponding source archive includes the PBZ project files and the required Common FPS / shsrv source snapshot. Install the PS5 payload SDK and a compatible Ubuntu toolchain separately. The development build used SDK v0.50, Clang 18 for assembly, Clang++ 23 for host tests, Python 3 and Pillow for asset preparation.

1. Extract the source archive.
2. Set `PBZ_OVERLAY_SOURCE` to the included `BuildDependencies/CommonFPS` directory. Use its Windows path for Windows Python and its Linux path for Ubuntu builds.
3. Set `PS5_PAYLOAD_SDK` to the installed SDK’s Linux directory.
4. Run `PhantomBladeZero/priority/prepare.py` with Windows Python and Pillow if regenerating the renderer.
5. In Ubuntu, enter `PhantomBladeZero/priority`, run `bash test-startup.sh`, then `bash build-checked.sh`.
6. Run `python3 verify.py` to tie the output ELF to the current source manifest.

The output is `out/PhantomBladeZero-v1.0.0-candidate.elf`. The published ELF is a byte-identical copy named `PhantomBladeZero-v1.0.0.elf`.

The included source and headers contain the exact notification portrait and menu artwork used for the published build. Keep source notices and dependency licenses when redistributing.
