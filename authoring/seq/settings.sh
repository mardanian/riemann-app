#!/usr/bin/env zsh
setopt noglob
G=$(cd "$(dirname "$0")/.." && pwd); cd "$G"
st() { tools/state.py settings.finish='"ModernLight"' "$@" --nohist >/dev/null 2>&1; sleep 2; }
k() { tools/k.py "$@"; }
st
k SHIFT HOME shot:ST_1 3 shot:ST_disp 3 shot:ST_fix BACK BACK 7 shot:ST_sci BACK 8 shot:ST_fmt BACK
st 'settings.display={"Fix":2}'; k HOME 1 1 0 0 0 × 1 . 0 3 5 POW 5 RIGHT = shot:ST_ex_fix
st 'settings.display={"Sci":3}'; k HOME 1 6 . 0 2 2 ×10 2 3 RIGHT ÷ 4 = shot:ST_ex_sci
st 'settings.display="Norm1"'; k HOME 1 1 ÷ 2 0 0 SHIFT = shot:ST_ex_n1
st 'settings.display="Norm2"'; k HOME 1 1 ÷ 2 0 0 SHIFT = shot:ST_ex_n2
st 'settings.frac_result="Mixed"'; k HOME 1 FRAC 7 DOWN 3 RIGHT + FRAC 1 DOWN 4 RIGHT = shot:ST_ex_mixed
st 'settings.sqrt_pi=false'; k HOME 1 SHIFT 7 × 3 SQ = SQRT 5 0 RIGHT = shot:ST_ex_nopi
