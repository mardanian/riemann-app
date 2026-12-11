# Authoring the user guide

The user guide is written once and published twice: as the website
(https://riemann-calc.app/, built by Zensical from `docs/`) and as the
in-app Help of Riemann (a bundle generated from `docs/`).

```
authoring/src/*.md ──tools/gen.py──▶ docs/*.md ──zensical──▶ site/ (the website)
                                          │
                                          └──graphcalc/tool/gen_help.py──▶ graphcalc/app/assets/help/
                                                                            (help.json + a few screenshots)
```

Edit the pages in `src/`, never in `docs/`: `gen.py` overwrites `docs/*.md`.

## The shorthand in `src/`

| In `src/` | Becomes in `docs/` |
|---|---|
| `{{SHIFT HOME}}` | key chips, `++k-shift+k-home++` (pymdownx.keys; labels in `zensical.toml`, colours in `docs/assets/css/riemann.css`). Names: `SHIFT ALPHA RAD HOME UNDO BACK OK UP DOWN LEFT RIGHT TABL TABR PGUP PGDN VARIABLE CATALOG TOOLS SD x FRAC SQRT POW SQ EXP , sin cos tan ( ) DEL AC × ÷ + − . ×10 =` and digits (`{{360}}` is three keys) |
| `@shot NAME \| alt text \| caption` | a figure with `docs/assets/shots/NAME.webp` (its size read from the file); key shorthand in the caption becomes raw `<kbd>` HTML |
| `@phone NAME \| alt \| caption` | the same, drawn as a whole phone |
| `@video NAME \| alt \| caption` | an animation: `docs/assets/video/NAME.mp4` with its `-poster.webp` |
| `@row` … `@endrow` | figures side by side |

Maths is arithmatex (`$…$`, `$$…$$`); everything else is plain Markdown.

## Commands

All tools need Python 3 with Pillow:

```sh
nix shell --impure --expr 'with import (builtins.getFlake "nixpkgs") {}; python3.withPackages (p: [p.pillow])'
```

| Step | Command |
|---|---|
| expand `src/` into `docs/` | `python3 authoring/tools/gen.py` (`DOCS=/some/dir/ python3 …` writes elsewhere, e.g. to check that `docs/` is up to date: copy `docs/`, generate into the copy, `diff -r`) |
| build the website | `./build.sh` (or `zensical build`) |
| check links and anchors of the built site | `python3 authoring/tools/linkcheck.py` |
| the app's Help bundle | in the graphcalc repo: `python3 tool/gen_help.py` (reads `../riemann-app/docs`; see the script's header) |

After changing the guide, regenerate the app bundle too, so the app and the
website say the same thing.

## Screenshots and animations

Taken on the `graphcalc` emulator (`adb -e`, 1080 × 2400) with the app's
release build. Before a session back up the app's data
(`adb -e shell su 0 cat /data/data/com.usafshah.riemann/files/calculator.json`)
and restore it afterwards (`tools/restore.sh` pushes `backup-orig/calculator.json`).

| Tool | What it does |
|---|---|
| `a.sh` | `adb -e` (the emulator only, never a phone) |
| `tools/k.py TOKENS…` | presses keys on the emulator by name (`SHIFT`, `7`, `=`, …), `shot:NAME` saves a screenshot to `shots/`, `sleep:S`, `tap:X,Y`, `swipe:…`, `type:…` |
| `tools/state.py KEY=VALUE…` | edits the app's saved state (dotted JSON paths), pushes it and restarts the app; `--base FILE` starts from one of the `base_*.json` states here; `--nohist` clears the history |
| `tools/rec.py NAME SECONDS CROP TOKENS…` | records an animation (`anim/NAME.mp4` and a poster), cropped to the display |
| `tools/imgs2.py`, `tools/build_imgs.py` | crop `shots/*.png` to the display, scale to 720 px and write WebP (quality 80) into `docs/assets/shots/`; `imgs2.txt` lists name, source and crop |
| `tools/crop.py`, `tools/mont.py`, `tools/v.py` | crop one image, tile several with labels, preview a shot |
| `seq/*.sh` | the key sequences used for each page's screenshots |
| `py/*.py` | the Python examples shown in the guide |
| `base_*.json`, `pybase.json` | saved app states the sequences start from |

`PHASE2.md` is the feature list the guide was planned from. The working
folders `shots/`, `anim/` and `backup-orig/` are not kept here (they hold
large raw captures); the scripts create them.
