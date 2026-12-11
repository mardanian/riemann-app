setopt noglob
G=$(cd "$(dirname "$0")/.." && pwd); cd "$G"
k() { tools/k.py "$@"; }
st() { tools/state.py "$@" --nohist >/dev/null 2>&1; sleep 2; }
stb() { tools/state.py --base "$@" --nohist >/dev/null 2>&1; sleep 2; }
