#!/usr/bin/env zsh
source ${0:a:h}/common.sh
# data (Ivory)
seq/data.sh
# sequences (Ivory)
st settings.finish='"Ivory"'
k HOME 6 TOOLS shot:SQ_type BACK TOOLS 1 DOWN 3 x - 1 shot:SQ_g1 =
k shot:SQ_g2 DOWN DOWN 2 0 =
k = 'DOWN*19' RIGHT RIGHT shot:SQ_g5
k BACK UP UP UP TOOLS 3 DOWN ALPHA FRAC + ALPHA x =
k shot:SQ_f1 = 'DOWN*19' RIGHT shot:SQ_f2
k BACK UP TOOLS 2 DOWN cos ALPHA x ")" =
k DOWN 1 =
k shot:SQ_w0 TABR TABR TOOLS shot:SQ_gmenu 3 OK OK OK shot:SQ_w2
k TABL TABR
tools/rec.py SQ_web 14 disp p:1.2 OK p:0.7 OK p:0.7 OK p:0.7 OK p:0.7 OK p:0.7 OK p:0.7 OK p:0.7 OK p:0.7 OK p:0.7 OK p:2
k shot:SQ_w3
