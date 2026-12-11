#!/usr/bin/env zsh
setopt noglob
G=$(cd "$(dirname "$0")/.." && pwd); cd "$G"
k() { tools/k.py "$@"; }
st() { tools/state.py --base $1 --nohist >/dev/null 2>&1; sleep 2; }
st base_exA.json
k HOME 7 2 1; k 2 OK - 5 OK - 3 OK shot:A_2 = shot:A_3
k HOME 2 2 x SQ - 5 x - 3 =; k = shot:A_4 TOOLS 2 3 shot:A_5
st base_exB.json
k HOME 2 x SQ - 4 x + 1 =; k 2 x - 4 =; k UP UP shot:B_1 = shot:B_2 TOOLS 2 4 shot:B_3 RIGHT shot:B_4 BACK
st base_exC.json
k HOME 2 6 + x - x SQ =; k = shot:I_1 TOOLS 2 1 shot:I_2 RIGHT shot:I_3 BACK
k TOOLS 2 6 - 2 OK 3 OK shot:I_4
