#!/usr/bin/env zsh
source ${0:a:h}/common.sh
stb base_st.json
k HOME 3 TABR LEFT = ; k shot:S_scatter
tools/rec.py S_regs 16 disp p:0.8 TABL p:0.3 TABL p:0.6 DOWN p:0.4 RIGHT p:0.4 RIGHT p:0.6 = p:1.6 TABL p:0.3 TABL p:0.5 RIGHT p:0.3 RIGHT p:0.3 RIGHT p:0.3 RIGHT p:0.6 = p:2
k TABL TABL LEFT*8 RIGHT DOWN RIGHT = ; k shot:S_box
stb base_st2.json
k HOME 3 TABR LEFT =; k shot:R_15
st settings.finish='"ModernDark"'
k HOME 4 TOOLS 2 DOWN OK 2 DOWN; k 4 OK; k 2 0 OK; k 0 . 3 OK; k = TABR shot:D_bgr
tools/rec.py D_shape 16 disp p:1 TABL p:0.3 TABL p:0.5 0 p:0.2 . p:0.2 5 p:0.3 OK p:0.4 = p:0.4 TABR p:1.8 TABL p:0.3 TABL p:0.5 0 p:0.2 . p:0.2 8 p:0.3 OK p:0.4 = p:0.4 TABR p:2
st settings.finish='"Forest"'
k HOME 4 TOOLS 1 DOWN OK 2 DOWN; k 4 9 8 OK; k 5 0 2 OK; k 3 . 5 OK
k shot:N_1 = shot:N_2 TABR shot:N_3
I='settings.finish="ModernLight"'
st $I tools.inequalities.degree=3 'tools.inequalities.coef=[1,-3,-6,8]' tools.inequalities.op=3
k HOME 8 shot:y_in0
