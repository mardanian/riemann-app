#!/usr/bin/env zsh
source ${0:a:h}/common.sh
st settings.finish='"ModernDark"'
k HOME 9 TOOLS shot:CO_menu BACK DOWN 5 =
k 4 =
k shot:CO_f = shot:CO_e0 DOWN shot:CO_e1 DOWN shot:CO_e2 DOWN DOWN shot:CO_e4 TOOLS shot:CO_gmenu BACK
# Modify animation
k TOOLS 3 DOWN LEFT
tools/rec.py CO_mod 14 disp p:1 LEFT p:0.6 LEFT p:0.6 LEFT p:0.6 LEFT p:0.6 LEFT p:0.6 LEFT p:1 RIGHT p:0.5 RIGHT p:0.5 RIGHT p:0.5 RIGHT p:0.5 RIGHT p:0.5 RIGHT p:1.5
k shot:CO_m2 BACK
# parabola
k TABL TOOLS 1 DOWN; k 0 . 3 1 2 5 =; k shot:CO_p1 = DOWN shot:CO_p2 DOWN shot:CO_p3
# hyperbola
k TABL TOOLS 5 = DOWN shot:CO_h1 DOWN DOWN DOWN shot:CO_h4 DOWN shot:CO_h5
