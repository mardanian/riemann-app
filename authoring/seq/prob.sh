#!/usr/bin/env zsh
source ${0:a:h}/common.sh
F='settings.finish="ModernDark"'
st $F tools.probability.object=1 tools.probability.count=2 tools.probability.trials=360
k HOME POW TOOLS shot:PB_menu BACK DOWN DOWN DOWN shot:PB_setup = = shot:PB_r1 SHIFT = TABR shot:PB_res360 TOOLS shot:PB_resmenu 3 shot:PB_graphmenu BACK BACK
st $F tools.probability.object=1 tools.probability.count=1 tools.probability.trials=360 'tools.probability.bias=[[1,1,1,1,1,3,1,1,1,1],[1,1,1,1,1,1,1,1,1,1],[1,1,1,1,1,1,1,1,1,1]]'
k HOME POW DOWN DOWN OK shot:PB_bias2 BACK DOWN shot:PB_loaded =
tools/rec.py PB_roll 14 disp p:1 = p:0.7 = p:0.7 = p:0.7 = p:0.7 = p:0.7 = p:1 SHIFT = p:1.2 TABR p:2.5
k shot:PB_loadedres
