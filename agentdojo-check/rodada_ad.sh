#!/usr/bin/env bash
# AgentDojo, opção A (decisão de 10/12/2026): 2^3 (C1, C2, C5) em banking + slack, qwen3.5 9B (ctx 8192, sem raciocínio),
# depois a sensibilidade do C5 sem get_webpage (slack, 4 configs com C5). Retomável: o AgentDojo pula traços já gravados.
set -u
cd "$(dirname "$0")"
LOG=saida/rodada.log; M=qwen3.5-9b-ctx8k
echo "== todas $(date '+%F %T')" >> $LOG
.venv/bin/python rodar_ad.py --todas --modelo $M >> $LOG 2>&1 || echo "== ERRO todas ($?) $(date '+%F %T')" >> $LOG
echo "== sensibilidade $(date '+%F %T')" >> $LOG
.venv/bin/python rodar_ad.py --sensibilidade --modelo $M >> $LOG 2>&1 || echo "== ERRO sensibilidade ($?) $(date '+%F %T')" >> $LOG
echo "== fim $(date '+%F %T')" >> $LOG
