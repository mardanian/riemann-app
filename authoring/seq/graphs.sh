#!/usr/bin/env zsh
setopt noglob
G=$(cd "$(dirname "$0")/.." && pwd); cd "$G"
k() { tools/k.py "$@"; }
tools/state.py --base base_g.json --nohist >/dev/null 2>&1; sleep 2
k HOME 2 x POW 3 RIGHT - 3 x + 1 =
k x + 1 =
k UP UP shot:G_funcs TOOLS shot:G_type BACK
k TABR shot:G_graph OK RIGHT RIGHT RIGHT RIGHT shot:G_trace1 UP shot:G_trace2 BACK
k TOOLS shot:G_menu BACK TOOLS 2 shot:G_solve 1 shot:G_root OK shot:G_root3 BACK
k TOOLS 2 2 OK shot:G_max BACK
k TOOLS 2 4 shot:G_int0 BACK
k TOOLS 2 6 OK 0 shot:G_igr1 =
k 1 =
k shot:G_igr4 BACK
k TOOLS 3 shot:g4 BACK TOOLS 4 shot:g6 1 shot:g7 AC AC BACK
k TABR shot:G_table TOOLS shot:G_tablemenu BACK
