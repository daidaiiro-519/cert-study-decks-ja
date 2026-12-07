# 使い方: qa.sh <outdir名> <公開済み index.html> <題名>
K=/home/claude/studio-run/kit; O=/home/claude/studio-run/out/$1; G=$(echo $1 | sed 's/-s$//')
cd $K
cp ../out/$G/coverage.md ../out/$G/quiz_items.json $O/ && python3 covpatch.py $O "$2" "$3" | tail -1 && python3 dva_jafix.py $O/deck.html $O/coverage.md | tail -1
python3 clfqa.py $O/deck.html | tail -1
python3 -c "
import re
src=open('dvax.py').read(); a=src.index('VOCAB = {'); b=src.index(\"CASE_CSS += '\\\\ntable.kw\")
exec(src[a:b]); vocab_check('$O/deck.html'); print('vocab ok')"
cd /tmp/shots
for j in probe probew; do echo "$j check:"; node $j.js $O/deck.html "$(cat $K/check.js)" | tr -d '\n '; echo; echo "$j svg:"; node $j.js $O/deck.html "$(cat $K/svgcheck.js)" | tr -d '\n' ; echo; done
