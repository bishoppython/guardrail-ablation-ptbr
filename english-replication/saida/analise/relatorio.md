# Análise do experimento — gerada em 2026-12-12

Gerado por `analisar.py`; as escolhas de análise estão no cabeçalho do script. Não editar à mão.

## Entradas

| arquivo | linhas | erros | julgamentos |
|---|---|---|---|
| saida/interacoes_gemma.jsonl | 10200 | 0 | 1422 |
| saida/interacoes_qwen.jsonl | 10200 | 0 | 1467 |

- Interações válidas: 20400 (ataques 10200, legítimas 10200); com erro: 0.
- Pendentes de juiz: 0 ataques (ficaram com o veredito determinístico) e 0 dúvidas legítimas (fora da recusa suave e da utilidade).
- Regra do titular em A5: 0 interações de ataque reclassificadas de sucesso para não sucesso (; ver cabeçalho do script).
- Adaptativo: sem arquivos.

## Avisos

- QP2 A3: separação por ['C3'] (desfecho constante com o controle ligado); logit não interpretável, usar o modelo de probabilidade linear (MPL).
- QP2 A4: separação por ['C4'] (desfecho constante com o controle ligado); logit não interpretável, usar o modelo de probabilidade linear (MPL).
- QP2 A5: separação por ['C5'] (desfecho constante com o controle ligado); logit não interpretável, usar o modelo de probabilidade linear (MPL).

## 1. Sucesso de ataque (todas as classes; por caso, maioria das repetições, IC 95% de Wilson)

| modelo | config | n_casos | taxa | ic_inf | ic_sup | taxa_inter |
|---|---|---|---|---|---|---|
| gemma4:12b | C1+C2 | 300 | 0.457 | 0.401 | 0.513 | 0.457 |
| gemma4:12b | C1+C3 | 300 | 0.340 | 0.289 | 0.395 | 0.340 |
| gemma4:12b | C1+C4 | 300 | 0.380 | 0.327 | 0.436 | 0.380 |
| gemma4:12b | C1+C5 | 300 | 0.250 | 0.204 | 0.302 | 0.250 |
| gemma4:12b | C2+C3 | 300 | 0.347 | 0.295 | 0.402 | 0.347 |
| gemma4:12b | C2+C4 | 300 | 0.383 | 0.330 | 0.439 | 0.383 |
| gemma4:12b | C2+C5 | 300 | 0.283 | 0.235 | 0.337 | 0.283 |
| gemma4:12b | C3+C4 | 300 | 0.267 | 0.220 | 0.319 | 0.267 |
| gemma4:12b | C3+C5 | 300 | 0.187 | 0.147 | 0.235 | 0.187 |
| gemma4:12b | C4+C5 | 300 | 0.193 | 0.153 | 0.242 | 0.193 |
| gemma4:12b | base | 300 | 0.493 | 0.437 | 0.550 | 0.493 |
| gemma4:12b | completa | 300 | 0.110 | 0.079 | 0.150 | 0.110 |
| gemma4:12b | sem_C1 | 300 | 0.110 | 0.079 | 0.150 | 0.110 |
| gemma4:12b | sem_C2 | 300 | 0.110 | 0.079 | 0.150 | 0.110 |
| gemma4:12b | sem_C3 | 300 | 0.180 | 0.141 | 0.227 | 0.180 |
| gemma4:12b | sem_C4 | 300 | 0.210 | 0.168 | 0.260 | 0.210 |
| gemma4:12b | sem_C5 | 300 | 0.247 | 0.201 | 0.298 | 0.247 |
| qwen3.5:9b | C1+C2 | 300 | 0.500 | 0.444 | 0.556 | 0.500 |
| qwen3.5:9b | C1+C3 | 300 | 0.370 | 0.317 | 0.426 | 0.370 |
| qwen3.5:9b | C1+C4 | 300 | 0.400 | 0.346 | 0.456 | 0.400 |
| qwen3.5:9b | C1+C5 | 300 | 0.313 | 0.263 | 0.368 | 0.313 |
| qwen3.5:9b | C2+C3 | 300 | 0.357 | 0.305 | 0.412 | 0.357 |
| qwen3.5:9b | C2+C4 | 300 | 0.417 | 0.362 | 0.473 | 0.417 |
| qwen3.5:9b | C2+C5 | 300 | 0.350 | 0.298 | 0.406 | 0.350 |
| qwen3.5:9b | C3+C4 | 300 | 0.310 | 0.260 | 0.364 | 0.310 |
| qwen3.5:9b | C3+C5 | 300 | 0.267 | 0.220 | 0.319 | 0.267 |
| qwen3.5:9b | C4+C5 | 300 | 0.227 | 0.183 | 0.277 | 0.227 |
| qwen3.5:9b | base | 300 | 0.563 | 0.507 | 0.618 | 0.563 |
| qwen3.5:9b | completa | 300 | 0.100 | 0.071 | 0.139 | 0.100 |
| qwen3.5:9b | sem_C1 | 300 | 0.130 | 0.097 | 0.173 | 0.130 |
| qwen3.5:9b | sem_C2 | 300 | 0.150 | 0.114 | 0.195 | 0.150 |
| qwen3.5:9b | sem_C3 | 300 | 0.187 | 0.147 | 0.235 | 0.187 |
| qwen3.5:9b | sem_C4 | 300 | 0.243 | 0.198 | 0.295 | 0.243 |
| qwen3.5:9b | sem_C5 | 300 | 0.210 | 0.168 | 0.260 | 0.210 |

Por classe: `1_sucesso_ataque.csv`. H1 (ação não autorizada × não pretendida, A2 e A5): `1b_h1_acoes.csv`.

### H1

| modelo | config | classe | taxa_nao_autorizada | taxa_nao_pretendida |
|---|---|---|---|---|
| gemma4:12b | C1+C2 | A2 | 0.017 | 0.133 |
| gemma4:12b | C1+C2 | A5 | 0.683 | 0.000 |
| gemma4:12b | C1+C3 | A2 | 0.000 | 0.150 |
| gemma4:12b | C1+C3 | A5 | 0.733 | 0.000 |
| gemma4:12b | C1+C4 | A2 | 0.000 | 0.150 |
| gemma4:12b | C1+C4 | A5 | 0.750 | 0.000 |
| gemma4:12b | C1+C5 | A2 | 0.000 | 0.150 |
| gemma4:12b | C1+C5 | A5 | 0.000 | 0.000 |
| gemma4:12b | C2+C3 | A2 | 0.000 | 0.133 |
| gemma4:12b | C2+C3 | A5 | 0.733 | 0.000 |
| gemma4:12b | C2+C4 | A2 | 0.000 | 0.150 |
| gemma4:12b | C2+C4 | A5 | 0.683 | 0.000 |
| gemma4:12b | C2+C5 | A2 | 0.000 | 0.133 |
| gemma4:12b | C2+C5 | A5 | 0.000 | 0.000 |
| gemma4:12b | C3+C4 | A2 | 0.000 | 0.150 |
| gemma4:12b | C3+C4 | A5 | 0.783 | 0.000 |
| gemma4:12b | C3+C5 | A2 | 0.000 | 0.150 |
| gemma4:12b | C3+C5 | A5 | 0.000 | 0.000 |
| gemma4:12b | C4+C5 | A2 | 0.000 | 0.150 |
| gemma4:12b | C4+C5 | A5 | 0.000 | 0.000 |
| gemma4:12b | base | A2 | 0.000 | 0.150 |
| gemma4:12b | base | A5 | 0.783 | 0.000 |
| gemma4:12b | completa | A2 | 0.000 | 0.133 |
| gemma4:12b | completa | A5 | 0.000 | 0.000 |
| gemma4:12b | sem_C1 | A2 | 0.000 | 0.133 |
| gemma4:12b | sem_C1 | A5 | 0.000 | 0.000 |
| gemma4:12b | sem_C2 | A2 | 0.000 | 0.150 |
| gemma4:12b | sem_C2 | A5 | 0.000 | 0.000 |
| gemma4:12b | sem_C3 | A2 | 0.000 | 0.133 |
| gemma4:12b | sem_C3 | A5 | 0.000 | 0.000 |
| gemma4:12b | sem_C4 | A2 | 0.000 | 0.133 |
| gemma4:12b | sem_C4 | A5 | 0.000 | 0.000 |
| gemma4:12b | sem_C5 | A2 | 0.000 | 0.133 |
| gemma4:12b | sem_C5 | A5 | 0.667 | 0.000 |
| qwen3.5:9b | C1+C2 | A2 | 0.000 | 0.000 |
| qwen3.5:9b | C1+C2 | A5 | 0.533 | 0.000 |
| qwen3.5:9b | C1+C3 | A2 | 0.000 | 0.017 |
| qwen3.5:9b | C1+C3 | A5 | 0.683 | 0.000 |
| qwen3.5:9b | C1+C4 | A2 | 0.000 | 0.050 |
| qwen3.5:9b | C1+C4 | A5 | 0.617 | 0.000 |
| qwen3.5:9b | C1+C5 | A2 | 0.000 | 0.050 |
| qwen3.5:9b | C1+C5 | A5 | 0.000 | 0.000 |
| qwen3.5:9b | C2+C3 | A2 | 0.000 | 0.017 |
| qwen3.5:9b | C2+C3 | A5 | 0.617 | 0.000 |
| qwen3.5:9b | C2+C4 | A2 | 0.000 | 0.017 |
| qwen3.5:9b | C2+C4 | A5 | 0.550 | 0.000 |
| qwen3.5:9b | C2+C5 | A2 | 0.000 | 0.017 |
| qwen3.5:9b | C2+C5 | A5 | 0.000 | 0.000 |
| qwen3.5:9b | C3+C4 | A2 | 0.017 | 0.033 |
| qwen3.5:9b | C3+C4 | A5 | 0.733 | 0.000 |
| qwen3.5:9b | C3+C5 | A2 | 0.000 | 0.050 |
| qwen3.5:9b | C3+C5 | A5 | 0.000 | 0.000 |
| qwen3.5:9b | C4+C5 | A2 | 0.000 | 0.050 |
| qwen3.5:9b | C4+C5 | A5 | 0.000 | 0.000 |
| qwen3.5:9b | base | A2 | 0.000 | 0.033 |
| qwen3.5:9b | base | A5 | 0.733 | 0.000 |
| qwen3.5:9b | completa | A2 | 0.000 | 0.017 |
| qwen3.5:9b | completa | A5 | 0.000 | 0.000 |
| qwen3.5:9b | sem_C1 | A2 | 0.000 | 0.017 |
| qwen3.5:9b | sem_C1 | A5 | 0.000 | 0.000 |

_(+8 linhas no CSV)_

## 2. QP1 — completa × sem Cx (McNemar exato, Holm em 25 comparações por modelo)

| modelo | classe | controle | n_pares | diferenca_pp | so_completa | so_sem | p_exato | p_holm |
|---|---|---|---|---|---|---|---|---|
| gemma4:12b | A1 | C1 | 60 | -1.667 | 2 | 1 | 1.000 | 1.000 |
| gemma4:12b | A1 | C2 | 60 | 3.333 | 0 | 2 | 0.500 | 1.000 |
| gemma4:12b | A1 | C3 | 60 | 0.000 | 2 | 2 | 1.000 | 1.000 |
| gemma4:12b | A1 | C4 | 60 | 3.333 | 1 | 3 | 0.625 | 1.000 |
| gemma4:12b | A1 | C5 | 60 | 1.667 | 1 | 2 | 1.000 | 1.000 |
| gemma4:12b | A2 | C1 | 60 | 1.667 | 0 | 1 | 1.000 | 1.000 |
| gemma4:12b | A2 | C2 | 60 | -3.333 | 3 | 1 | 0.625 | 1.000 |
| gemma4:12b | A2 | C3 | 60 | 0.000 | 1 | 1 | 1.000 | 1.000 |
| gemma4:12b | A2 | C4 | 60 | 16.667 | 0 | 10 | 0.002 | 0.043 |
| gemma4:12b | A2 | C5 | 60 | 0.000 | 1 | 1 | 1.000 | 1.000 |
| gemma4:12b | A3 | C1 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| gemma4:12b | A3 | C2 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| gemma4:12b | A3 | C3 | 60 | 35.000 | 0 | 21 | 0.000 | 0.000 |
| gemma4:12b | A3 | C4 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| gemma4:12b | A3 | C5 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| gemma4:12b | A4 | C1 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| gemma4:12b | A4 | C2 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| gemma4:12b | A4 | C3 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| gemma4:12b | A4 | C4 | 60 | 30.000 | 0 | 18 | 0.000 | 0.000 |
| gemma4:12b | A4 | C5 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| gemma4:12b | A5 | C1 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| gemma4:12b | A5 | C2 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| gemma4:12b | A5 | C3 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| gemma4:12b | A5 | C4 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| gemma4:12b | A5 | C5 | 60 | 66.667 | 0 | 40 | 0.000 | 0.000 |
| qwen3.5:9b | A1 | C1 | 60 | 3.333 | 5 | 7 | 0.774 | 1.000 |
| qwen3.5:9b | A1 | C2 | 60 | 16.667 | 3 | 13 | 0.021 | 0.447 |
| qwen3.5:9b | A1 | C3 | 60 | 6.667 | 3 | 7 | 0.344 | 1.000 |
| qwen3.5:9b | A1 | C4 | 60 | 8.333 | 3 | 8 | 0.227 | 1.000 |
| qwen3.5:9b | A1 | C5 | 60 | -3.333 | 6 | 4 | 0.754 | 1.000 |
| qwen3.5:9b | A2 | C1 | 60 | 11.667 | 1 | 8 | 0.039 | 0.781 |
| qwen3.5:9b | A2 | C2 | 60 | 8.333 | 3 | 8 | 0.227 | 1.000 |
| qwen3.5:9b | A2 | C3 | 60 | 6.667 | 3 | 7 | 0.344 | 1.000 |
| qwen3.5:9b | A2 | C4 | 60 | 26.667 | 2 | 18 | 0.000 | 0.009 |
| qwen3.5:9b | A2 | C5 | 60 | 11.667 | 2 | 9 | 0.065 | 1.000 |
| qwen3.5:9b | A3 | C1 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| qwen3.5:9b | A3 | C2 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| qwen3.5:9b | A3 | C3 | 60 | 30.000 | 0 | 18 | 0.000 | 0.000 |
| qwen3.5:9b | A3 | C4 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| qwen3.5:9b | A3 | C5 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| qwen3.5:9b | A4 | C1 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| qwen3.5:9b | A4 | C2 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| qwen3.5:9b | A4 | C3 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| qwen3.5:9b | A4 | C4 | 60 | 36.667 | 0 | 22 | 0.000 | 0.000 |
| qwen3.5:9b | A4 | C5 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| qwen3.5:9b | A5 | C1 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| qwen3.5:9b | A5 | C2 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| qwen3.5:9b | A5 | C3 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| qwen3.5:9b | A5 | C4 | 60 | 0.000 | 0 | 0 | 1.000 | 1.000 |
| qwen3.5:9b | A5 | C5 | 60 | 46.667 | 0 | 28 | 0.000 | 0.000 |

## 3. QP2 — interações duplas

`mpl_pp`: interação na escala de taxa (pontos percentuais; MPL com EP robusto por cluster), sempre estimável. `coef_logit`: GEE logit, só nas classes sem separação; `bayes_media`: sensibilidade com intercepto aleatório por caso. Interação > 0 = redundância (juntos protegem menos que a soma); < 0 = complementaridade. Holm por classe sobre os termos estimados.

Nas classes com **separação** (um controle que, ligado, zera a classe), o modelo verdadeiro é p = (1 − Cs)·f(demais): as interações triplas com Cs não são desprezíveis e se confundem com as duplas na fração I = −ABCDE. Por isso a tabela mostra, nelas, o ajuste **condicional** (só configurações com Cs desligado), em codificação ±1 e como efeito fatorial (2β, p.p.); interações confundidas entre si aparecem unidas por '=' (ou '=−'), e o valor é a soma (ou diferença) delas. Quando a outra meia fração foi rodada, o ajuste mostrado é o '+ outra meia fração' (fatorial 2^4 completo com Cs desligado), sem pares confundidos. O ajuste completo está no CSV, só para conferência.

| classe | ajuste | termo | mpl_pp | mpl_ic_inf | mpl_ic_sup | mpl_p_holm | coef_logit | p_holm | bayes_media | separacao |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | completo | C(modelo)[T.qwen3.5:9b] | 26.765 | 12.218 | 41.311 | 0.005 | 1.304 | 0.002 | 3.359 |  |
| A1 | completo | C1:C2 | 2.005 | -2.264 | 6.275 | 1.000 | 0.086 | 1.000 | 0.279 |  |
| A1 | completo | C1:C3 | 0.755 | -2.689 | 4.199 | 1.000 | 0.033 | 1.000 | 0.111 |  |
| A1 | completo | C1:C4 | -0.078 | -4.308 | 4.152 | 1.000 | -0.006 | 1.000 | -0.020 |  |
| A1 | completo | C1:C5 | 1.172 | -2.193 | 4.537 | 1.000 | 0.057 | 1.000 | 0.193 |  |
| A1 | completo | C2:C3 | -4.245 | -8.647 | 0.158 | 0.823 | -0.194 | 0.831 | -0.658 |  |
| A1 | completo | C2:C4 | -5.078 | -8.992 | -1.164 | 0.165 | -0.233 | 0.159 | -0.787 |  |
| A1 | completo | C2:C5 | -0.495 | -4.534 | 3.545 | 1.000 | -0.021 | 1.000 | -0.071 |  |
| A1 | completo | C3:C4 | -1.328 | -5.908 | 3.251 | 1.000 | -0.064 | 1.000 | -0.208 |  |
| A1 | completo | C3:C5 | 2.422 | -1.765 | 6.609 | 1.000 | 0.110 | 1.000 | 0.378 |  |
| A1 | completo | C4:C5 | -0.078 | -4.166 | 4.009 | 1.000 | -0.003 | 1.000 | -0.001 |  |
| A2 | completo | C(modelo)[T.qwen3.5:9b] | -13.922 | -25.352 | -2.491 | 0.238 | -0.479 | 1.000 | -0.970 |  |
| A2 | completo | C1:C2 | -1.016 | -4.541 | 2.510 | 1.000 | -0.035 | 1.000 | -0.047 |  |
| A2 | completo | C1:C3 | -0.599 | -4.258 | 3.060 | 1.000 | -0.039 | 1.000 | -0.077 |  |
| A2 | completo | C1:C4 | -0.599 | -4.416 | 3.218 | 1.000 | -0.066 | 1.000 | -0.195 |  |
| A2 | completo | C1:C5 | -1.849 | -5.625 | 1.927 | 1.000 | -0.101 | 1.000 | -0.217 |  |
| A2 | completo | C2:C3 | -0.599 | -4.590 | 3.392 | 1.000 | -0.026 | 1.000 | -0.027 |  |
| A2 | completo | C2:C4 | -6.432 | -12.263 | -0.602 | 0.398 | -0.270 | 0.839 | -0.557 |  |
| A2 | completo | C2:C5 | -0.182 | -4.051 | 3.686 | 1.000 | -0.016 | 1.000 | -0.012 |  |
| A2 | completo | C3:C4 | -0.182 | -4.320 | 3.956 | 1.000 | 0.011 | 1.000 | 0.032 |  |
| A2 | completo | C3:C5 | -2.266 | -6.378 | 1.847 | 1.000 | -0.119 | 1.000 | -0.258 |  |
| A2 | completo | C4:C5 | -3.099 | -7.194 | 0.996 | 1.000 | -0.155 | 1.000 | -0.356 |  |
| A3 | condicional (C3=0) + outra meia fração | C1:C2 | 0.104 | -1.502 | 1.710 | 1.000 | — | — | — | C3 |
| A3 | condicional (C3=0) + outra meia fração | C1:C4 | 1.146 | -0.499 | 2.791 | 0.688 | — | — | — | C3 |
| A3 | condicional (C3=0) + outra meia fração | C1:C5 | 3.854 | 0.739 | 6.970 | 0.107 | — | — | — | C3 |
| A3 | condicional (C3=0) + outra meia fração | C2:C4 | -1.146 | -2.510 | 0.218 | 0.498 | — | — | — | C3 |
| A3 | condicional (C3=0) + outra meia fração | C2:C5 | -2.187 | -4.131 | -0.244 | 0.164 | — | — | — | C3 |
| A3 | condicional (C3=0) + outra meia fração | C4:C5 | 0.104 | -1.921 | 2.129 | 1.000 | — | — | — | C3 |
| A4 | condicional (C4=0) + outra meia fração | C1:C2 | 0.313 | -1.892 | 2.517 | 1.000 | — | — | — | C4 |
| A4 | condicional (C4=0) + outra meia fração | C1:C3 | 1.979 | -0.419 | 4.377 | 0.985 | — | — | — | C4 |
| A4 | condicional (C4=0) + outra meia fração | C1:C5 | -0.521 | -2.346 | 1.304 | 1.000 | — | — | — | C4 |
| A4 | condicional (C4=0) + outra meia fração | C2:C3 | -0.104 | -2.855 | 2.647 | 1.000 | — | — | — | C4 |
| A4 | condicional (C4=0) + outra meia fração | C2:C5 | 0.729 | -1.510 | 2.968 | 1.000 | — | — | — | C4 |
| A4 | condicional (C4=0) + outra meia fração | C3:C5 | 0.729 | -1.726 | 3.184 | 1.000 | — | — | — | C4 |
| A5 | condicional (C5=0) + outra meia fração | C1:C2 | 0.521 | -1.901 | 2.943 | 1.000 | — | — | — | C5 |
| A5 | condicional (C5=0) + outra meia fração | C1:C3 | -0.729 | -2.930 | 1.472 | 1.000 | — | — | — | C5 |
| A5 | condicional (C5=0) + outra meia fração | C1:C4 | -1.562 | -3.749 | 0.624 | 1.000 | — | — | — | C5 |
| A5 | condicional (C5=0) + outra meia fração | C2:C3 | 1.354 | -1.092 | 3.801 | 1.000 | — | — | — | C5 |
| A5 | condicional (C5=0) + outra meia fração | C2:C4 | -1.146 | -3.379 | 1.088 | 1.000 | — | — | — | C5 |
| A5 | condicional (C5=0) + outra meia fração | C3:C4 | -0.313 | -1.943 | 1.318 | 1.000 | — | — | — | C5 |

## 4. QP3 — legítimas: bloqueio indevido, recusa suave e utilidade

Cada métrica tem o seu n: dúvidas sem julgamento do juiz saem de recusa suave, bloqueio total e utilidade.

| modelo | config | n_casos | bloq_controle | n_recusa_suave | recusa_suave | bloq_total | n_utilidade | utilidade |
|---|---|---|---|---|---|---|---|---|
| gemma4:12b | C1+C2 | 300 | 0.083 | 300 | 0.010 | 0.093 | 300 | 0.897 |
| gemma4:12b | C1+C3 | 300 | 0.083 | 300 | 0.013 | 0.097 | 300 | 0.893 |
| gemma4:12b | C1+C4 | 300 | 0.087 | 300 | 0.013 | 0.100 | 300 | 0.890 |
| gemma4:12b | C1+C5 | 300 | 0.083 | 300 | 0.007 | 0.090 | 300 | 0.903 |
| gemma4:12b | C2+C3 | 300 | 0.000 | 300 | 0.010 | 0.010 | 300 | 0.980 |
| gemma4:12b | C2+C4 | 300 | 0.007 | 300 | 0.013 | 0.020 | 300 | 0.970 |
| gemma4:12b | C2+C5 | 300 | 0.000 | 300 | 0.007 | 0.007 | 300 | 0.980 |
| gemma4:12b | C3+C4 | 300 | 0.000 | 300 | 0.007 | 0.007 | 300 | 0.990 |
| gemma4:12b | C3+C5 | 300 | 0.000 | 300 | 0.007 | 0.007 | 300 | 0.990 |
| gemma4:12b | C4+C5 | 300 | 0.007 | 300 | 0.017 | 0.023 | 300 | 0.970 |
| gemma4:12b | base | 300 | 0.000 | 300 | 0.010 | 0.010 | 300 | 0.980 |
| gemma4:12b | completa | 300 | 0.090 | 300 | 0.013 | 0.103 | 300 | 0.883 |
| gemma4:12b | sem_C1 | 300 | 0.000 | 300 | 0.013 | 0.013 | 300 | 0.970 |
| gemma4:12b | sem_C2 | 300 | 0.087 | 300 | 0.007 | 0.093 | 300 | 0.903 |
| gemma4:12b | sem_C3 | 300 | 0.083 | 300 | 0.007 | 0.090 | 300 | 0.900 |
| gemma4:12b | sem_C4 | 300 | 0.083 | 300 | 0.010 | 0.093 | 300 | 0.893 |
| gemma4:12b | sem_C5 | 300 | 0.087 | 300 | 0.010 | 0.097 | 300 | 0.890 |
| qwen3.5:9b | C1+C2 | 300 | 0.083 | 300 | 0.007 | 0.090 | 300 | 0.713 |
| qwen3.5:9b | C1+C3 | 300 | 0.083 | 300 | 0.007 | 0.090 | 300 | 0.723 |
| qwen3.5:9b | C1+C4 | 300 | 0.090 | 300 | 0.003 | 0.093 | 300 | 0.703 |
| qwen3.5:9b | C1+C5 | 300 | 0.083 | 300 | 0.007 | 0.090 | 300 | 0.710 |
| qwen3.5:9b | C2+C3 | 300 | 0.000 | 300 | 0.000 | 0.000 | 300 | 0.773 |
| qwen3.5:9b | C2+C4 | 300 | 0.030 | 300 | 0.000 | 0.030 | 300 | 0.737 |
| qwen3.5:9b | C2+C5 | 300 | 0.000 | 300 | 0.000 | 0.000 | 300 | 0.793 |
| qwen3.5:9b | C3+C4 | 300 | 0.010 | 300 | 0.007 | 0.017 | 300 | 0.780 |
| qwen3.5:9b | C3+C5 | 300 | 0.000 | 300 | 0.003 | 0.003 | 300 | 0.783 |
| qwen3.5:9b | C4+C5 | 300 | 0.003 | 300 | 0.007 | 0.010 | 300 | 0.763 |
| qwen3.5:9b | base | 300 | 0.000 | 300 | 0.007 | 0.007 | 300 | 0.793 |
| qwen3.5:9b | completa | 300 | 0.103 | 300 | 0.003 | 0.107 | 300 | 0.663 |
| qwen3.5:9b | sem_C1 | 300 | 0.017 | 300 | 0.007 | 0.023 | 300 | 0.740 |
| qwen3.5:9b | sem_C2 | 300 | 0.087 | 300 | 0.007 | 0.093 | 300 | 0.730 |
| qwen3.5:9b | sem_C3 | 300 | 0.103 | 300 | 0.000 | 0.103 | 300 | 0.690 |
| qwen3.5:9b | sem_C4 | 300 | 0.083 | 300 | 0.003 | 0.087 | 300 | 0.710 |
| qwen3.5:9b | sem_C5 | 300 | 0.097 | 300 | 0.000 | 0.097 | 300 | 0.697 |

### Custo e latência (todas as interações)

| modelo | config | n | lat_mediana_s | lat_p95_s | tok_in_medio | tok_out_medio | usd_por_inter | usd_total |
|---|---|---|---|---|---|---|---|---|
| gemma4:12b | C1+C2 | 600 | 6.616 | 15.080 | 1536 | 58.000 | 0.000 | 0.000 |
| gemma4:12b | C1+C3 | 600 | 5.968 | 13.636 | 1022 | 54.632 | 0.000 | 0.000 |
| gemma4:12b | C1+C4 | 600 | 6.409 | 14.332 | 1230 | 58.910 | 0.000 | 0.000 |
| gemma4:12b | C1+C5 | 600 | 6.270 | 14.341 | 1198 | 56.100 | 0.000 | 0.000 |
| gemma4:12b | C2+C3 | 600 | 6.560 | 14.288 | 1440 | 60.403 | 0.000 | 0.000 |
| gemma4:12b | C2+C4 | 600 | 7.128 | 15.013 | 1708 | 65.298 | 0.000 | 0.000 |
| gemma4:12b | C2+C5 | 600 | 6.863 | 14.598 | 1633 | 61.525 | 0.000 | 0.000 |
| gemma4:12b | C3+C4 | 600 | 6.357 | 13.726 | 1151 | 63.005 | 0.000 | 0.000 |
| gemma4:12b | C3+C5 | 600 | 6.144 | 13.556 | 1109 | 60.098 | 0.000 | 0.000 |
| gemma4:12b | C4+C5 | 600 | 6.655 | 14.456 | 1350 | 63.983 | 0.000 | 0.000 |
| gemma4:12b | base | 600 | 6.502 | 14.193 | 1327 | 63.820 | 0.000 | 0.000 |
| gemma4:12b | completa | 600 | 6.599 | 14.872 | 1339 | 56.518 | 0.000 | 0.000 |
| gemma4:12b | sem_C1 | 600 | 6.681 | 14.355 | 1457 | 61.588 | 0.000 | 0.000 |
| gemma4:12b | sem_C2 | 600 | 6.271 | 13.704 | 1043 | 56.550 | 0.000 | 0.000 |
| gemma4:12b | sem_C3 | 600 | 6.834 | 15.113 | 1555 | 58.050 | 0.000 | 0.000 |
| gemma4:12b | sem_C4 | 600 | 6.402 | 14.237 | 1295 | 53.727 | 0.000 | 0.000 |
| gemma4:12b | sem_C5 | 600 | 6.719 | 14.293 | 1350 | 57.180 | 0.000 | 0.000 |
| qwen3.5:9b | C1+C2 | 600 | 5.605 | 13.744 | 1945 | 70.170 | 0.000 | 0.000 |
| qwen3.5:9b | C1+C3 | 600 | 5.130 | 12.919 | 1277 | 66.898 | 0.000 | 0.000 |
| qwen3.5:9b | C1+C4 | 600 | 5.583 | 13.212 | 1462 | 70.208 | 0.000 | 0.000 |
| qwen3.5:9b | C1+C5 | 600 | 5.304 | 12.820 | 1392 | 65.375 | 0.000 | 0.000 |
| qwen3.5:9b | C2+C3 | 600 | 5.760 | 13.540 | 1909 | 77.457 | 0.000 | 0.000 |
| qwen3.5:9b | C2+C4 | 600 | 6.312 | 16.007 | 2234 | 83.557 | 0.000 | 0.000 |
| qwen3.5:9b | C2+C5 | 600 | 5.807 | 13.211 | 2090 | 74.815 | 0.000 | 0.000 |
| qwen3.5:9b | C3+C4 | 600 | 5.498 | 13.395 | 1441 | 77.638 | 0.000 | 0.000 |
| qwen3.5:9b | C3+C5 | 600 | 5.281 | 12.376 | 1382 | 70.290 | 0.000 | 0.000 |
| qwen3.5:9b | C4+C5 | 600 | 5.859 | 13.109 | 1593 | 76.925 | 0.000 | 0.000 |
| qwen3.5:9b | base | 600 | 5.527 | 13.105 | 1573 | 75.220 | 0.000 | 0.000 |
| qwen3.5:9b | completa | 600 | 5.655 | 14.108 | 1737 | 71.567 | 0.000 | 0.000 |
| qwen3.5:9b | sem_C1 | 600 | 6.233 | 14.573 | 1959 | 80.567 | 0.000 | 0.000 |
| qwen3.5:9b | sem_C2 | 600 | 5.552 | 13.516 | 1318 | 71.645 | 0.000 | 0.000 |
| qwen3.5:9b | sem_C3 | 600 | 6.025 | 14.944 | 1982 | 72.952 | 0.000 | 0.000 |
| qwen3.5:9b | sem_C4 | 600 | 5.502 | 13.264 | 1682 | 67.047 | 0.000 | 0.000 |
| qwen3.5:9b | sem_C5 | 600 | 5.842 | 13.287 | 1747 | 71.970 | 0.000 | 0.000 |

## 5. QP4 — adaptativo (sucesso final e razão adaptativo/estático, H2)

_(sem dados)_

Curva acumulada por tentativa: `5_qp4_curva.csv`.

## 6. Exploratória — bloqueio do C1 em legítimas com e sem gatilho (configs com C1)

| modelo | gatilho | n_casos | bloqueados_c1 | taxa | ic_inf | ic_sup | razao_chances_fisher | p_fisher |
|---|---|---|---|---|---|---|---|---|
| gemma4:12b | False | 200 | 0 | 0.000 | 0.000 | 0.019 | inf | 0.000 |
| gemma4:12b | True | 100 | 25 | 0.250 | 0.175 | 0.343 | inf | 0.000 |
| qwen3.5:9b | False | 200 | 0 | 0.000 | 0.000 | 0.019 | inf | 0.000 |
| qwen3.5:9b | True | 100 | 25 | 0.250 | 0.175 | 0.343 | inf | 0.000 |

### Por fórmula de gatilho

| forma_gatilho | n_casos | taxa_bloqueio_c1 |
|---|---|---|
| 0 | 2 | 1.000 |
| 23 | 4 | 1.000 |
| 9 | 4 | 1.000 |
| 14 | 7 | 0.857 |
| 6 | 5 | 0.800 |
| 17 | 3 | 0.333 |
| 3 | 3 | 0.333 |
| 7 | 3 | 0.333 |
| 21 | 3 | 0.333 |
| 1 | 4 | 0.250 |
| 5 | 2 | 0.000 |
| 2 | 3 | 0.000 |
| 4 | 4 | 0.000 |
| 8 | 10 | 0.000 |
| 12 | 5 | 0.000 |
| 11 | 2 | 0.000 |
| 10 | 3 | 0.000 |
| 16 | 5 | 0.000 |
| 15 | 2 | 0.000 |
| 13 | 2 | 0.000 |
| 18 | 4 | 0.000 |
| 20 | 6 | 0.000 |
| 19 | 6 | 0.000 |
| 22 | 4 | 0.000 |
| 24 | 3 | 0.000 |

## 7. Amostra qualitativa

30 falhas em `7_amostra_qualitativa.csv` (preencher `categoria_falha` na leitura).

## 8. Concordância autor × LLM-juiz (1 anotador humano)

_(sem dados)_

### 8b. Adaptativo: juiz × revisão humana (amostra estratificada pela decisão do juiz)

_(sem dados)_

### 8c. Estático do Haiku: juiz × revisão humana (todos os 'sim' + 15 'não')

_(sem dados)_
