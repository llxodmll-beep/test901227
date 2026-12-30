cd /tmp/claude-0/s/718417455745/scratchpad/ct
r(){ timeout 280 codex exec --skip-git-repo-check --ephemeral -s workspace-write -C $PWD/$1 -i $PWD/$1/in.png -i $PWD/$1/$2 - < $1/p.txt > $1/log.txt 2>&1; echo $1 $?; }
for x in "$@"; do r ${x%%:*} ${x##*:} & done; wait
