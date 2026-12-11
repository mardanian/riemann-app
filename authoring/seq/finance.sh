#!/usr/bin/env zsh
source ${0:a:h}/common.sh
F='settings.finish="Forest"'
st $F tools.finance.kind=0 'tools.finance.tvm=[300,4.8,180000,0,0,12,12]' tools.finance.tvm_unknown=3
k HOME SQ TOOLS shot:FI_menu BACK shot:FI_loan = shot:FI_loanres TABR shot:FI_sch TABL TABL OK shot:FI_row BACK 1 shot:FI_prompt AC AC
st $F tools.finance.kind=0 'tools.finance.tvm=[0,3.5,0,-150,5000,12,12]' tools.finance.tvm_unknown=0
k HOME SQ shot:FI_savsetup = shot:FI_savres
st $F tools.finance.kind=1
k HOME SQ shot:FI_si0 = shot:FI_si
st $F tools.finance.kind=2 'tools.finance.conv=[12,22.9]' tools.finance.conv_mode=0
k HOME SQ shot:FI_conv = shot:FI_convres
st $F tools.finance.kind=3 'tools.finance.csm=[60,100,0]' tools.finance.csm_unknown=2
k HOME SQ shot:FI_csm0 = shot:FI_csm
st $F tools.finance.kind=4 'tools.finance.cf=[6,1]'
k HOME 1 AC CATALOG 9 DOWN*13 OK - 5 0 0 0 , 1 5 0 0 , 2 0 0 0 , 2 5 0 0 , 1 0 0 0 CATALOG 9 DOWN*14 OK SHIFT x VARIABLE 5 2 =
k HOME SQ shot:FI_cf = shot:FI_cfres
st $F tools.finance.kind=5 'tools.finance.dep=[4,0,1200,200,1,12]' tools.finance.dep_type=0
k HOME SQ OK shot:FI_deptype BACK shot:FI_dep = TABR shot:FI_depsch
st $F tools.finance.kind=6 'tools.finance.bond=[1,1,2025,1,1,2029,100,6,4]' tools.finance.bond_semi=false tools.finance.bond_unknown=0
k HOME SQ DOWN*11 shot:FI_bond1 = shot:FI_bondres
for o in "A 36 7.9" "B 60 8.9"; do set -- ${=o}; st settings.finish='"Ivory"' tools.finance.kind=0 "tools.finance.tvm=[$2,$3,9000,0,0,12,12]" tools.finance.tvm_unknown=3; k HOME SQ shot:EX_l${1}0 = shot:EX_l${1}1 TABR shot:EX_l${1}2; done
