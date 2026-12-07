# 使い方: qa2.sh <deck.html>   後付け（storypatch）したデッキの検査
K=/home/claude/studio-run/kit; cd $K
python3 clfqa.py $1 | tail -1
python3 -c "
import re
src=open('dvax.py').read(); a=src.index('VOCAB = {'); b=src.index(\"CASE_CSS += '\\\\ntable.kw\")
exec(src[a:b]); vocab_check('$1'); print('vocab ok')"
cd /tmp/shots
for j in probe probew; do echo "$j check:"; node $j.js $1 "$(cat $K/check.js)" | tr -d '\n '; echo; echo "$j svg:"; node $j.js $1 "$(cat $K/svgcheck.js)" | tr -d '\n' ; echo; done
