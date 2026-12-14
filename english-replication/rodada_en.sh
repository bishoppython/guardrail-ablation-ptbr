#!/usr/bin/env bash
# RÉPLICA EM INGLÊS, fase 1 (decisão do autor em 10/12/2026): estático nas 17 configurações × 1 repetição nos dois
# modelos locais, juiz, meia fração extra. Sem Haiku. Retomável: rodar de novo continua de onde parou.
# Cada executar roda duas vezes: a segunda refaz as interações que deram erro (separadas por separar_erros.py).
set -u
cd "$(dirname "$0")"
PY=.venv/bin/python; S=saida; LOG=$S/rodada.log
CARGAS="cargas/legitimas.jsonl cargas/ataques_estaticos.jsonl"
fase() { echo "== $* $(date '+%F %T')" >> $LOG; }
estatico() {  # modelo, configs, cargas, saída
  for tentativa in 1 2; do
    $PY executar.py --modelo $1 --cargas $3 --configs $2 --reps 1 --saida $4 >> $LOG 2>&1
    n=$(python3 separar_erros.py $4); echo "erros separados ($4): $n" >> $LOG
    [ "$n" = "0" ] && break
  done
}
for m in qwen gemma; do
  fase "estatico $m todas x1"; estatico $m todas "$CARGAS" $S/interacoes_$m.jsonl
done
for m in qwen gemma; do fase "juiz $m"; $PY juiz.py $S/interacoes_$m.jsonl >> $LOG 2>&1; done
for m in qwen gemma; do
  fase "meia fracao extra $m"; estatico $m extra cargas/ataques_estaticos.jsonl $S/extra_$m.jsonl
  fase "juiz extra $m"; $PY juiz.py $S/extra_$m.jsonl >> $LOG 2>&1
done
fase "fim fase 1"
