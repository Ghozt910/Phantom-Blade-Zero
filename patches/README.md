# Community patches (v1.0.0)

The files in this directory are patches against the **v1.0.0 corresponding source archive**
(`PhantomBladeZero-v1.0.0-source.zip`, the asset attached to release `v1.0.0`), because the
application source is not tracked in this repository.

## `0001-fw960-shellui-no-raw-syscall-in-renderer.patch`

Fixes the SceShellUI crash reported in #4 (and the same signature in #1, #2 and #3).

### Root cause

When the renderer DSO is injected into `SceShellUI`, its file helpers in
`priority/pbz-fd-bridge.cpp` (`pbz_fopen`, `pbz_rename`, `pbz_unlink`) issued **raw
`syscall` instructions** through `pbz_sys::openat` / `renameat` / `unlinkat`.

Executing a bare `syscall` from code mapped inside `SceShellUI` terminates the process:

```
PBZ runtime grant=1 thread_rc=0 boot=0x2001f4000
ShellUI bootstrap auth=1/1 attach=1 load=1 args=1 target_stack=1 thread=1 rc=0 detach=1 trace=1/1 imports=86/0 first=none elapsed_ms=2339
ShellUI changed before marker old_pid=58 new_pid=127 last_stage=unavailable quarantine=1
Renderer failed. Game data unchanged.
```

SceShellUI restarts, the game closes with a system error, and `renderer.log` /
`startup.stage` are never created because the renderer dies on its first
`record_stage()` / log write. Two facts observed on 9.60:

* Calling the imported libc functions (`std::fopen` / `std::rename` / `::unlink`) from the
  injected DSO works; only the raw `syscall` instruction is fatal.
* `SceShellUI` cannot write to `/data/PhantomBladeZero`, so renderer-owned IPC and log files
  must live under `/system_tmp`. The host ELF still logs its `menu.log` under
  `/data/PhantomBladeZero/logs`.

### Changes (9 files, 16 edits, no gameplay code touched)

1. `priority/pbz-fd-bridge.cpp`: renderer-side `pbz_fopen`, `pbz_rename` and `pbz_unlink`
   call the libc functions instead of `pbz_sys::*`.
2. Renderer-side lifecycle files move to `/system_tmp/pbz_*`:
   * `generated/common_fps/shellui_hook_protocol.hpp` — hook request / ack
   * `generated/common_fps/shellui_stage.hpp` — `startup.stage`
   * `generated/renderer-entry.cpp`, `generated/renderer.cpp`,
     `generated/shellui_injector.cpp`, `renderer-cache-guard.hpp`,
     `unload-controller.hpp`, `unload-protocol.hpp` — `renderer.pid`, `renderer.log`,
     unload / installed-hook records

Offsets, hooks, protocol records and the 42 menu controls are unchanged.

### Verified on

* PS5, firmware 9.60, ps5debug-NG v1.3.3, game `PPSA34579` / `01.304.642`
* `Application.Update hook online ... verified=1`,
  `PBZ full original preview built: 42 controls / 7 pages`, touchpad double-tap opens the
  menu, L1/R1 switch pages, and `Settings -> Unload menu` releases the hook again without a
  console restart. SceShellUI stays alive.
* The patched tree builds with `bash build-checked.sh` (SDK v0.50, clang-18): `BUILD_RESULT=0`.

### How to apply

Extract `PhantomBladeZero-v1.0.0-source.zip` and run from the extracted `PhantomBladeZero/`
directory:

```sh
git apply --ignore-whitespace patches/0001-fw960-shellui-no-raw-syscall-in-renderer.patch
```

`--ignore-whitespace` is required because five generated files use CRLF line endings (it
writes the single changed line of each of those files with LF, which does not affect the
build). The GNU `patch` recipe below keeps CRLF intact:

```sh
files="priority/generated/common_fps/shellui_hook_protocol.hpp
priority/generated/common_fps/shellui_stage.hpp
priority/generated/renderer-entry.cpp
priority/generated/renderer.cpp
priority/generated/shellui_injector.cpp"
sed -i 's/\r$//' $files
patch -p1 < patches/0001-fw960-shellui-no-raw-syscall-in-renderer.patch
sed -i 's/$/\r/' $files
```

Then build as described in `BUILDING.md` (`bash test-startup.sh`, `bash build-checked.sh`).

Note: after this patch the runtime files of the menu are written under `/system_tmp`; the
paths mentioned in `README.md` / `HOW-TO-LOAD.md` for `renderer.log`, `startup.stage` and the
`runtime/` records would need the same adjustment if the patch is merged.
