#!/usr/bin/env zsh
setopt noglob
G=$(cd "$(dirname "$0")/.." && pwd); cd "$G"
tools/state.py settings.finish='"Ivory"' --nohist >/dev/null 2>&1; sleep 2
k() { tools/k.py "$@"; }
k HOME 1 9 . 8 1 SHIFT x ALPHA , = CATALOG 9 DOWN*13 OK 7 2 , 8 5 , 6 4 , 9 0 , 7 8 CATALOG 9 DOWN*14 OK SHIFT x VARIABLE 5 2 = TOOLS 4 5 1 RIGHT 2 RIGHT 3 RIGHT 4 RIGHT SHIFT x VARIABLE 4 1 = HOME sin shot:DA_vars
k DOWN DOWN OK shot:DA_edit 9 . 8 0 6 6 5 = shot:DA_edited TABR shot:DA_lists OK shot:DA_listmenu BACK TABR shot:DA_mats TABR shot:DA_funcs TOOLS shot:DA_tools BACK DEL shot:DA_del BACK
