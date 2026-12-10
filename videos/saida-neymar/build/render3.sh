#!/bin/bash
# Renderiza as placas 3D da v3 (uma cena por processo, 3 em paralelo). Saída: placas3/<cena>/fXXXXX_bg.png
cd "$(dirname "$0")/.."
P=placas3
roda() { c=$1
  if [ "$c" = sala ]; then node sala3d/render_sala.js $P/sala/jobs.json $P/sala > $P/log_sala.txt 2>&1
  else node cenas3d/render.js $c $P/$c/jobs.json $P/$c > $P/log_$c.txt 2>&1; fi
  echo "feito $c"; }
export -f roda; export P
printf "%s\n" sala vestiario ct mansao psg campnou paris | xargs -P 3 -I{} bash -c 'roda {}'
node cenas3d/render.js psg $P/psg/jobs_extra.json $P/psg_extra > $P/log_extra.txt 2>&1
echo TUDO
