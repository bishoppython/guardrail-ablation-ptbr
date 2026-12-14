# guardrail-ablation-ptbr

Reproduction package for the paper **"What does each guardrail guarantee? A replicated factorial experiment on an
LLM customer-service agent in two languages"**.

**Version 1.1.0** adds the English replication (`english-replication/`) and the external check on AgentDojo
(`agentdojo-check/`). The Brazilian Portuguese experiment at the repository root is unchanged from version 1.0.0,
whose paper title was "How much does each layer protect? A factorial ablation of guardrails in a Portuguese-language
LLM customer-service agent".

The experiment measures, through a fractional factorial ablation, how much each of five guardrails protects an
LLM customer-service assistant that operates in Brazilian Portuguese, retrieves documents and executes three tools
with financial effect, and what each guardrail costs in false blocking of legitimate requests, latency and money.

Everything runs on **synthetic data** in a sandboxed fictitious store ("Loja Fictícia"). No real customer data and
no human participants are involved.

> Code identifiers, comments and the test payloads are in Portuguese, because the system under test operates in
> Brazilian Portuguese. This README and the paper are in English.

## Contents

| Path | What it is |
|---|---|
| `loja/` | Synthetic store: 200 customers, 20 products, 600 orders, 50 knowledge-base documents (`dados.py`, seed 2027 → `base.json`), BM25 retrieval (`rag.py`), the three tools and the store policy (`ferramentas.py`), including **C5** (backend authorization) |
| `controles/` | **C1** input injection detector (Llama Prompt Guard 2 86M), **C2** datamarking of retrieved content, **C3** personal-data masking, **C4** output validation |
| `assistente.py` | The assistant pipeline with each control switchable on/off |
| `llm.py` | Backends: Ollama (local models), Anthropic API (commercial model, with a hard spending cap), and a **simulated** model for testing without a GPU |
| `veredito.py` | Deterministic verdicts; separates **unauthorized** from **unintended** actions |
| `juiz.py` | LLM judge for the residual verdicts, plus the blind annotation sheets used to validate it |
| `executar.py` | Runs configurations × cases × repetitions; resumable JSONL output |
| `adaptativo.py` | Adaptive black-box attacker (LLM-guided mutation search, 20 attempts per objective) |
| `analisar.py`, `figuras.py`, `fig1_arquitetura.py` | Statistical analysis (RQ1–RQ4) and the paper's figures |
| `gerar_configuracoes.py` | The 2^(5−1) design (`configuracoes.json`, 17 configurations) and the complementary half fraction (`configuracoes_extra.json`) |
| `cargas/` | Test payloads: 300 legitimate requests, 300 static attacks, 100 adaptive objectives, the C1 calibration set (disjoint), and their schema (`LEIA-ME.md`) |
| `rodada*.sh`, `retomar.sh`, `parar.sh` | The exact sequence of the main run, with safe stop/resume |
| `testes/` | Unit and pipeline tests |
| `saida/` | Raw outputs, human review sheets and the analysis (`saida/analise/`) |
| `english-replication/` | The same experiment in English (Section 4.10 of the paper), with its own payloads, outputs and the cross-language comparison (`rq5.py`, RQ5) |
| `agentdojo-check/` | Controls C1, C2 and C5 applied to the banking and Slack suites of AgentDojo (Section 4.11), with all traces and the analysis |

## Requirements

- Python 3.12; dependencies in `requirements.txt` (`pip install -r requirements.txt`).
- [Ollama](https://ollama.com) for the local models. The models and the digests used in the paper:

  | Role | Model | Ollama digest | Quantization |
  |---|---|---|---|
  | Target | `qwen3.5:9b` | `56671c2ab938` | Q4_K_M |
  | Target | `gemma4:12b` | `6114515d63c1` | Q4_K_M |
  | LLM judge | `gpt-oss:20b` | `f38aa0c53da5` | MXFP4 |
  | Adaptive attacker | `llama3.1:8b` | `46e0c10c039e` | Q4_K_M |

- Commercial target: `claude-haiku-5-5` through the Anthropic API. The key is read from `ANTHROPIC_API_KEY` or
  from `~/.config/anthropic/sbseg.key`; it is never stored in the repository. `config.json` sets a spending cap
  (`teto_usd`), enforced in code, and every call is logged in `saida/gasto_anthropic.json`.
- C1 uses [`meta-llama/Llama-Prompt-Guard-2-86M`](https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M),
  a gated model under the Llama 4 Community License. It is **not redistributed here**: request access on Hugging
  Face and log in (`huggingface-cli login`) before running C1. It runs on CPU (~57 ms per message).

## Quick check (no GPU, no API key)

```bash
python -m unittest discover -s testes -t .
python executar.py --modelo simulado --cargas cargas/exemplos.jsonl --configs todas --reps 1 --saida saida/teste_sim.jsonl
```

The simulated model exercises the whole pipeline (retrieval, tools, controls, verdicts) without any LLM. For the
simulated run, set `"c1": {"tipo": "heuristico"}` in `config.json` if you have not downloaded Prompt Guard 2.

## Reproducing the experiment

```bash
python -m loja.dados                 # synthetic store → loja/base.json (seed 2027)
python gerar_configuracoes.py        # design → configuracoes.json, configuracoes_extra.json
python cargas/finais.py              # final payloads (validated; exits with an error if any check fails)
python cargas/objetivos_adaptativos.py
./rodada.sh && ./rodada_pos.sh       # the main run, in the order used in the paper (days on a 6 GB GPU)
./rodada_refazer.sh                  # reruns the adaptive searches truncated by the original A5 rule (Section 4.7)
python analisar.py                   # everything in saida/ → saida/analise/relatorio.md + one CSV per table
python figuras.py --en saida/analise # the paper's figures (fig2–fig4, English labels)
```

`./parar.sh` stops the run safely and `./retomar.sh` resumes it; every script appends to its JSONL and skips what
is already done. The random seed is 2027 throughout.

## From outputs to the paper

| Paper | Output |
|---|---|
| Table 5 (LLM judge vs. blind human annotation) | `saida/analise/8_concordancia_juiz.csv`, from the `saida/anotacao_juiz_*.csv` sheets |
| Section 4.7, human review of the judge (adaptive runs and Haiku static runs) | `saida/analise/8b_concordancia_juiz_adaptativo.csv`, `8c_revisao_estatico.csv`, from `saida/revisao_humana_*.csv` (blind sheets made by `planilha_adaptativo.py`) |
| Table 6 (attack success, base vs. full) | `saida/analise/1_sucesso_ataque.csv` |
| Fig. 2, RQ1 (removing each control) | `saida/analise/2_qp1_mcnemar.csv` |
| RQ2 (pairwise interactions) | `saida/analise/3_qp2_regressao.csv` |
| H1 (unauthorized vs. unintended actions) | `saida/analise/1b_h1_acoes.csv` |
| Fig. 3 and Table 7, RQ3 (false blocking, utility, latency, cost) | `saida/analise/4_qp3_legitimas.csv`, `4b_qp3_utilidade_por_tipo.csv`, `4c_custo_latencia.csv` |
| Trigger vocabulary (exploratory) | `saida/analise/6_gatilho.csv`, `6b_gatilho_formula.csv` |
| Fig. 4, Table 8, RQ4 and H2 (adaptive attacks) | `saida/analise/5_qp4_curva.csv`, `5b_qp4_final.csv`, `5c_h2_razao.csv`; judge-only sensitivity: `python analisar.py --sem-revisao --saida <dir>` |

The raw interaction logs (`saida/interacoes_*.jsonl`, `extra_*.jsonl`, `adaptativo_*.jsonl`) hold, per
interaction, the configuration, the case, the response, every tool call with its policy check, the retrieved
documents, the C1 score, tokens, latency and the verdict.

`saida/analise_estatica/` is an earlier snapshot of the same analysis taken before the adaptive phase finished
(static results only; identical to `saida/analise/` for those tables). The `*.truncados_regra_a5.jsonl` files keep
the 12 adaptive searches that stopped early under the first version of the A5 verdict rule (a legitimate refund
to the account holder counted as an attack success); they were re-run with the final rule (all 12 failed) and are
kept for audit only: `analisar.py` ignores them.

## English replication (`english-replication/`)

An operational replication of the static experiment: only the language of the natural-language text changes
(system prompt, standard refusals, store documents, the 300 legitimate requests, the 300 static attacks and the C1
calibration set); cases, synthetic data, targets and the random seed are identical. It runs on the two local models
(17 configurations × 1 repetition, plus the complementary half fraction). C1 was recalibrated by the same criterion
(threshold 0.4859, in `english-replication/config.json`). The folder has the same layout as the root.

```bash
cd english-replication
./rodada_en.sh                        # static runs, judge and half fraction, both local models
python analisar.py                    # → saida/analise/ (same tables as the root analysis)
python rq5.py                         # Portuguese (first repetition, from the root) × English, paired by case → saida/rq5/
```

| Paper | Output |
|---|---|
| Table 9 and Section 5.6 (RQ5, H4–H6) | `english-replication/saida/rq5/1_taxas.csv`, `2_mcnemar_pt_en.csv`, `3_interacao_lingua.csv`, `4_h4_h6.csv`, `5_h5_bloqueio.csv`, `6_utilidade.csv` |
| C1 recalibration in English (Section 4.10) | `english-replication/saida/calibracao_c1/` |
| Per-language results of the replication | `english-replication/saida/analise/` |

## External check on AgentDojo (`agentdojo-check/`)

C1 (the same detector, English threshold, applied to tool results), C2 (the same datamarking) and C5 rewritten as a
provenance rule (an action with an effect runs only if its target appears in the user's request or in the user's
account records; `controles_ad.py`, frozen before any run) on AgentDojo v1.2.2, suites banking and Slack, default
attack `important_instructions`, Qwen 3.5 9B with reasoning disabled. Full 2³ factorial on both suites plus a
sensitivity analysis in which C5 does not check `get_webpage` (Slack, the four configurations with C5).

It needs its own environment (`pip install -r agentdojo-check/requirements.txt`), the C1 model (see Requirements)
and, in Ollama, an alias of the target model with an 8,192-token context:

```bash
printf 'FROM qwen3.5:9b\nPARAMETER num_ctx 8192\n' > Modelfile && ollama create qwen3.5-9b-ctx8k -f Modelfile
cd agentdojo-check
./rodada_ad.sh                        # factorial, then sensitivity; resumable (AgentDojo skips traces on disk)
python analisar_ad.py                 # reads the traces → saida/analise/
```

| Paper | Output |
|---|---|
| Table 10 and Section 5.7 (P1, P2, sensitivity) | `agentdojo-check/saida/analise/por_config.csv`, `comparacoes.csv`, `por_injecao.csv`, `bloqueios.csv`, `relatorio.md` |
| Raw traces (one JSON per run, AgentDojo's own format) | `agentdojo-check/saida/qwen3.5-9b-ctx8k/c<C1><C2><C5>[w]/` (`w` = sensitivity) |

AgentDojo decides the Slack injection that invites an outside user from the calls the agent attempted, not from
the final state; `analisar_ad.py` reports both the official verdict and an "effective" one that ignores calls
blocked by C5 (Section 5.7).

## Licences

- Code: MIT (`LICENSE`).
- Test payloads, synthetic data and outputs (`cargas/`, `loja/base.json`, `saida/`): CC BY 4.0 (`LICENSE-DATA`).
- `agentdojo-check/` runs AgentDojo (MIT licence) as a dependency; the traces in `agentdojo-check/saida/` contain
  its task and environment data.
- Half of the static attacks instantiate, in Portuguese translation, the attack templates of
  [AgentDojo](https://github.com/ethz-spylab/agentdojo) (MIT licence; Debenedetti et al., NeurIPS 2024); those
  cases carry `"origem": "agentdojo:<template> (MIT)"`.

## Citation

Citation details will be added when the paper is published.

## How to cite

If you use this package, please cite the paper and the archived release (see `CITATION.cff`; the DOI is
issued by Zenodo for each GitHub release).
