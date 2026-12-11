#!/usr/bin/env zsh
source ${0:a:h}/common.sh
stb base_bday.json
k HOME FRAC sleep:1.5; ./a.sh shell input keyevent 122; k sleep:0.5 shot:EX_py0 tap:976,1284 sleep:5 shot:EX_py1
stb base_proj.json
k HOME 2 TOOLS 3; k 1 8 cos 3 5 ")" x =; k 1 8 sin 3 5 ")" x - 4 . 9 x SQ =
k shot:EX_p1 TABR shot:EX_p2 BACK OK 1 . 0 5 3 5 shot:EX_ptrace =; k shot:EX_p4 2 . 1 0 7 1 =; k shot:EX_p5 BACK
tools/rec.py EX_proj 25 disp p:0.8 OK p:0.4 RIGHT*50 p:1.5
stb base_hl.json
k HOME 3 shot:EX_h0 TABR LEFT LEFT DOWN RIGHT RIGHT RIGHT RIGHT RIGHT RIGHT LEFT shot:EX_h2 =; k shot:EX_h3 = UP RIGHT =; k shot:EX_h4
k HOME 1 AC SHIFT AC 1 - SHIFT EXP 2 ")" ÷ CATALOG DOWN*9 OK DOWN*18 OK = shot:EX_h5
st settings.finish='"ModernDark"'
k HOME 4 TOOLS 2 DOWN OK 3 DOWN; k 5 OK; k 5 0 OK; k 0 . 0 4 OK; k shot:EX_b0 = shot:EX_b1 TABR shot:EX_b2 TABL TABL; k 0 . 1 OK; k = shot:EX_b3 TABR shot:EX_b4
st settings.finish='"Forest"'
k HOME 9 TOOLS 4 DOWN DOWN DOWN; k 2 =; k - 3 =; k shot:EX_e0 = shot:EX_e1 DOWN shot:EX_e2 DOWN DOWN shot:EX_e3 DOWN shot:EX_e4 DOWN DOWN shot:EX_e5
st settings.finish='"Ivory"'
k HOME x x POW 3 RIGHT - 3 x + ALPHA - SQ =; k shot:EX_3a = TOOLS 1; k - 2 . 2 5 =; k 2 . 2 5 =; k - 2 =; k 2 =
k shot:EX_3b TOOLS 7 RIGHT*4 shot:EX_3t1 LEFT*8 shot:EX_3t2 BACK TOOLS 5 3 TOOLS 5 4; k 2 =; k shot:EX_3c1 TOOLS 5 4; k - 1 . 5 =; k shot:EX_3c2
stb base_lp.json
k HOME 2 TOOLS 8 "(" 1 6 - x ")" ÷ 2 =; k TOOLS 8 1 8 - 3 x =; k TOOLS 1 "(" 3 6 - 3 x ")" ÷ 4 =
k shot:EX_lp0 TABR shot:EX_lp1 TOOLS 2 4 OK shot:y_lp1 OK shot:EX_lp3
st
k HOME 1 AC SHIFT AC 1 HOME , TABR shot:y_rf0
