#!/usr/bin/env zsh
source ${0:a:h}/common.sh
st settings.finish='"Forest"'
k HOME x TOOLS shot:G3_menu BACK x SQ - ALPHA - SQ shot:G3_typing =
k shot:G3_f1 = shot:G3_s0 TOOLS 4 shot:G3_tmpl BACK TOOLS 5 shot:G3_cross BACK TOOLS 8 shot:G3_view BACK TOOLS 3 shot:G3_grid BACK
k TOOLS 5 3 shot:G3_cz UP UP UP shot:G3_cz3 TOOLS 5 5 TOOLS 7 RIGHT RIGHT shot:G3_tr2 BACK
k TOOLS 2 TABL DOWN TOOLS 4 2 shot:G3_p1
k 1 =; k 1 =; k 1 =; k - 6 =
k DOWN TOOLS 4 2; k 2 =; k - 1 =; k 1 =; k - 3 =
k UP UP LEFT shot:G3_p4 = shot:G3_pp TOOLS 6 shot:G3_int
k TABL LEFT DOWN LEFT DOWN LEFT UP UP =
k TOOLS 2
tools/rec.py G3_rot 14 disp p:1 LEFT p:0.4 LEFT p:0.4 LEFT p:0.4 LEFT p:0.4 LEFT p:0.4 LEFT p:0.4 UP p:0.4 UP p:0.4 LEFT p:0.4 LEFT p:0.4 LEFT p:0.4 LEFT p:0.4 LEFT p:0.4 LEFT p:0.4 DOWN p:0.4 DOWN p:1.2
k shot:y_g3end
