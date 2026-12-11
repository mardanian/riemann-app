#!/usr/bin/env zsh
setopt noglob
G=$(cd "$(dirname "$0")/.." && pwd); cd "$G"
k() { tools/k.py "$@"; }
A=./a.sh
RUN=tap:976,1284; BACKSH=tap:100,2230; FILES=tap:650,1330; SHELLTAB=tap:420,1330; CLEAR=tap:110,1284
row() { echo tap:200,$(( 278 + 58 * $1 )); }   # file row i (0-based) in the Files list
tools/state.py --base pybase.json --nohist >/dev/null 2>&1; sleep 2
k HOME FRAC sleep:1.5; $A shell input keyevent 122; k sleep:0.5 shot:PY_editor
k $RUN sleep:4 shot:PY_mc_graph $BACKSH sleep:1 shot:PY_mc_shell
for l in '[n*n%sfor%sn%sin%srange(1,%s11)]' 'sum(_)' 'import%smath;%smath.factorial(20)' '1/0'; do $A shell input text "'$l'"; $A shell input keyevent 66; sleep 1.2; done
k shot:PY_shell
k $FILES sleep:1 shot:PY_files
k $SHELLTAB sleep:1 $CLEAR sleep:0.5 $FILES sleep:1 $(row 5) $(row 5) sleep:1.5; $A shell input keyevent 122; k sleep:0.5 shot:PY_newton_ed
k $RUN sleep:1.5 shot:PY_input; $A shell input text 2; $A shell input keyevent 66; sleep 1.5; k shot:PY_newton
k $CLEAR sleep:0.5 $FILES sleep:1 $(row 6) $(row 6) sleep:1 $RUN sleep:3 shot:PY_koch $BACKSH sleep:1
k $CLEAR sleep:0.5 $FILES sleep:1 $(row 7) $(row 7) sleep:1 $RUN sleep:3 shot:PY_walk $BACKSH sleep:1 shot:PY_walk_shell
k $CLEAR sleep:0.5 $FILES sleep:1 $(row 8) $(row 8) sleep:1 $RUN sleep:6 shot:PY_mandel $BACKSH sleep:1
k $CLEAR sleep:0.5 $FILES sleep:1 $(row 9) $(row 9) sleep:1 $RUN sleep:2 shot:PY_running tap:110,2104 sleep:2 shot:PY_stopped
k $CLEAR sleep:0.5
tools/rec.py PY_run 12 190:1500 p:1 $FILES p:1 tap:200,626 p:0.6 tap:200,626 p:1.5 $RUN p:3 $BACKSH p:2
