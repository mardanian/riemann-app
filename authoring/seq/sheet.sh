#!/usr/bin/env zsh
source ${0:a:h}/common.sh
st
k HOME 5 TOOLS shot:SS_menu BACK TOOLS 1 9 1 6 4 shot:SS_typing =
k 8 2 = 5 5 = 9 0 = 7 3 = 4 7 =
k UP*6 RIGHT 7 1 = 7 7 = 6 2 = 8 8 = 6 9 = 5 8 =
k UP*6 RIGHT 6 8 = 8 5 = 5 8 = 9 3 = 7 5 = 6 1 =
k UP*6 RIGHT = CATALOG 9 4 ALPHA x 1 SHIFT , ALPHA SQRT 1 ")" shot:SS_formula =
k UP SHIFT 0 DOWN*5 shot:SS_sel TOOLS 1 shot:SS_edit BACK BACK
k UP*5 SHIFT 0 DOWN*5 TOOLS 1 1 shot:SS_fill
k UP*5 SHIFT 0 DOWN*5 TOOLS 6 shot:SS_stats 1 shot:SS_1var
k TABL SHIFT 0 DOWN*5 TOOLS 6 7 shot:SS_col
k = TOOLS 4 2 TOOLS 4 4 SHIFT 0 RIGHT DOWN*5 shot:SS_selAB TOOLS 6 3 shot:SS_regmenu 1 shot:SS_reg TABL shot:SS_regplot
k = TOOLS 4 2 TOOLS 4 4 RIGHT RIGHT RIGHT SHIFT 0 DOWN*5 TOOLS 7 shot:SS_store 1 shot:SS_storep 3 =
k TOOLS 9 shot:SS_setup BACK BACK TOOLS 4 shot:SS_jump BACK BACK
# data ranges prompt
k TOOLS 6 6 shot:SS_ranges 1 shot:SS_rangep AC AC BACK BACK
# sequence fill: squares of 1..10 into F1
k TOOLS 4 2 TOOLS 4 4 RIGHT*5 TOOLS 5 shot:SS_seq0 1 shot:SS_seqexpr
k AC x SQ =
k shot:SS_seq1 7 shot:SS_seqdone
