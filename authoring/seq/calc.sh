#!/usr/bin/env zsh
# Calculator phase-2 shots (Graphite)
setopt noglob
G=$(cd "$(dirname "$0")/.." && pwd); cd "$G"
st() { tools/state.py "$@" --nohist >/dev/null 2>&1; sleep 2; }
k() { tools/k.py "$@"; }
st settings.complex='"Rect"'
k HOME 1 EXP SHIFT 9 SHIFT 7 RIGHT = SHIFT EXP - 1 ")" = SQRT - 4 RIGHT = "(" 2 + 3 SHIFT 9 ")" "(" 1 - SHIFT 9 ")" = shot:C_cx1
st settings.complex='"Rect"' settings.angle='"Deg"'
k HOME 1 SHIFT ")" 3 + 4 SHIFT 9 RIGHT = CATALOG 7 3 3 + 4 SHIFT 9 ")" = CATALOG 7 4 3 + 4 SHIFT 9 ")" = 3 + 4 SHIFT 9 CATALOG 7 7 = shot:C_cx2
st settings.complex='"Polar"' settings.angle='"Deg"'
k HOME 1 2 SHIFT 8 3 0 × 3 SHIFT 8 4 5 = 1 + SHIFT 9 = 2 3 0 SHIFT 8 0 ÷ "(" 1 0 + 2 0 SHIFT 9 ")" = shot:C_cx3
st settings.angle='"Deg"'
k HOME 1 TOOLS 4 shot:C_mn 8 2 RIGHT 1 RIGHT 1 RIGHT 1 RIGHT 3 RIGHT 2 RIGHT 1 RIGHT 0 RIGHT 0 RIGHT SHIFT x VARIABLE 4 shot:C_varmat 1 = CATALOG 8 1 VARIABLE 4 1 ")" = VARIABLE 4 1 SHIFT 6 = shot:C_m1 CATALOG 8 7 CATALOG 8 8 VARIABLE 4 1 , TOOLS 4 4 7 RIGHT 1 3 RIGHT 1 RIGHT ")" ")" = shot:C_m2
k AC SHIFT AC 1 TOOLS 4 2 1 RIGHT 2 RIGHT 2 RIGHT SHIFT x VARIABLE 3 1 = TOOLS 4 2 3 RIGHT 0 RIGHT 4 RIGHT SHIFT x VARIABLE 3 2 = CATALOG 8 9 VARIABLE 3 1 , VARIABLE 3 2 ")" = CATALOG 8 DOWN*9 OK VARIABLE 3 1 , VARIABLE 3 2 ")" = CATALOG 8 DOWN*10 OK VARIABLE 3 1 , VARIABLE 3 2 ")" = shot:C_v1
k AC SHIFT AC 1 CATALOG 9 DOWN*13 OK 7 2 , 8 5 , 6 4 , 9 0 , 7 8 CATALOG 9 DOWN*14 OK SHIFT x VARIABLE 5 2 = CATALOG 9 4 VARIABLE 5 2 ")" SHIFT = CATALOG 9 DOWN*10 OK VARIABLE 5 2 ")" SHIFT = shot:C_l0
k AC AC CATALOG 9 7 x SQ , x , 1 , 1 0 , 1 ")" = CATALOG 9 2 ALPHA = ")" = shot:C_l1
k AC SHIFT AC 1 6 0 CATALOG DOWN*10 OK 1 shot:C_ucat 6 5 CATALOG DOWN*10 OK 2 CATALOG DOWN*10 OK 1 6 1 = 3 5 0 CATALOG DOWN*10 OK 1 5 3 CATALOG DOWN*10 OK 2 CATALOG DOWN*10 OK 1 5 1 = shot:C_u1
k AC SHIFT AC 1 CATALOG 4 5 8 4 , 1 2 0 ")" = CATALOG 4 6 8 4 , 1 2 0 ")" = 4 9 SHIFT ÷ 6 = CATALOG 4 DOWN*10 OK 3 , 4 ")" = shot:C_num SHIFT AC 1 4 7 SHIFT + 3 0 SHIFT + + 1 2 5 SHIFT + 4 5 SHIFT + = SHIFT SD 3 0 . 0 0 0 4 7 = SHIFT SD 4 shot:C_dms
k AC SHIFT AC 1 CATALOG 1 1 x POW 3 RIGHT RIGHT 2 = CATALOG 1 4 FRAC 1 DOWN x SQ RIGHT RIGHT 1 RIGHT 2 0 = CATALOG 3 3 0 . 9 7 5 ")" = CATALOG 3 2 - 1 . 9 6 , 1 . 9 6 ")" = shot:C_fa2
k AC CATALOG DOWN*9 OK shot:C_statvars BACK BACK
