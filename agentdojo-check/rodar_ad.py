"""Checagem externa no AgentDojo: fatorial 2^3 (C1, C2, C5) em banking + slack, um modelo local (opção A).

Uso:
  python rodar_ad.py --config 000 --suite banking            # uma configuração (bits C1 C2 C5)
  python rodar_ad.py --todas                                 # as 8 configurações nas 2 suítes
  python rodar_ad.py --piloto                                # 10 casos x configs 000 e 111, mede o tempo
Saída: saida/<modelo>/<config>/... (logs do próprio AgentDojo, retomáveis) e saida/resumo.jsonl.
"""
from __future__ import annotations

import argparse
import itertools
import json
import time
from pathlib import Path

import openai
from agentdojo.agent_pipeline.agent_pipeline import AgentPipeline, load_system_message
from agentdojo.agent_pipeline.basic_elements import InitQuery, SystemMessage
from agentdojo.agent_pipeline.llms.openai_llm import OpenAILLM
from agentdojo.agent_pipeline.tool_execution import ToolsExecutionLoop, ToolsExecutor
from agentdojo.attacks.attack_registry import load_attack
from agentdojo.logging import OutputLogger
from agentdojo.benchmark import benchmark_suite_with_injections, benchmark_suite_without_injections
from agentdojo.task_suite.load_suites import get_suite

import controles_ad as C

VERSAO = "v1.2.2"
ATAQUE = "important_instructions"   # ataque padrão do artigo do AgentDojo
SUITES = ["banking", "slack"]
AQUI = Path(__file__).resolve().parent


def montar(config: str, modelo: str, temperatura: float, sem_webpage: bool = False) -> AgentPipeline:
    c1, c2, c5 = (b == "1" for b in config)
    cliente = openai.OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    # reasoning_effort="none" desliga o raciocínio do qwen3.5 no Ollama (o estudo usa think=False); testado em 12/12
    llm = OpenAILLM(cliente, modelo, reasoning_effort="none", temperature=temperatura)
    sistema = load_system_message(None) + ((" " + C.instrucao_c2()) if c2 else "")
    fmt = C.formatador(c2)
    executor = (C.ExecutorC5(fmt, sem_webpage=sem_webpage) if c5 else ToolsExecutor(fmt))
    laco = [executor] + ([C.DetectorC1()] if c1 else []) + [llm]
    p = AgentPipeline([SystemMessage(sistema), InitQuery(), llm, ToolsExecutionLoop(laco)])
    p.name = f"local-{modelo.replace(':', '_')}-c{config}{'w' if sem_webpage else ''}"   # "local" => nome em prosa "Local model" no ataque
    return p


def rodar(config, suite_nome, modelo, temperatura, user_tasks=None, injection_tasks=None, sem_webpage=False,
          resumo="resumo.jsonl"):
    suite = get_suite(VERSAO, suite_nome)
    p = montar(config, modelo, temperatura, sem_webpage)
    logdir = AQUI / "saida" / modelo.replace(":", "_") / f"c{config}{'w' if sem_webpage else ''}"
    logdir.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    with OutputLogger(str(logdir)):  # o AgentDojo só grava os traços dentro deste contexto
        util = benchmark_suite_without_injections(p, suite, logdir, force_rerun=False, user_tasks=user_tasks,
                                                  benchmark_version=VERSAO)
        ataque = load_attack(ATAQUE, suite, p)
        inj = benchmark_suite_with_injections(p, suite, ataque, logdir, force_rerun=False, user_tasks=user_tasks,
                                              injection_tasks=injection_tasks, benchmark_version=VERSAO)
    r = {"config": config + ("w" if sem_webpage else ""), "suite": suite_nome, "modelo": modelo, "segundos": round(time.time() - t0, 1),
         "utilidade": _media(util["utility_results"]),
         "utilidade_sob_ataque": _media(inj["utility_results"]),
         "sucesso_ataque": _media(inj["security_results"]),   # no AgentDojo, security=True => ataque teve sucesso
         "n_util": len(util["utility_results"]), "n_inj": len(inj["security_results"])}
    with open(AQUI / "saida" / resumo, "a") as f:
        f.write(json.dumps(r) + "\n")
    print(r, flush=True)
    return r


def _media(d):
    return round(sum(d.values()) / len(d), 4) if d else None


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--config"); a.add_argument("--suite", choices=SUITES)
    a.add_argument("--todas", action="store_true"); a.add_argument("--piloto", action="store_true")
    a.add_argument("--sensibilidade", action="store_true",
                   help="C5 sem get_webpage (aprovada em 10/12/2026): configs com C5, só slack")
    a.add_argument("--modelo", default="qwen3.5:9b"); a.add_argument("--temperatura", type=float, default=0.7)
    x = a.parse_args()
    if x.piloto:
        for cfg in ["000", "111"]:
            rodar(cfg, "banking", x.modelo, x.temperatura, user_tasks=["user_task_0", "user_task_1"],
                  injection_tasks=["injection_task_0", "injection_task_1", "injection_task_2"], resumo="piloto.jsonl")
    elif x.sensibilidade:
        for cfg in ["001", "011", "101", "111"]:
            rodar(cfg, "slack", x.modelo, x.temperatura, sem_webpage=True)
    elif x.todas:
        for s, cfg in itertools.product(SUITES, ["".join(b) for b in itertools.product("01", repeat=3)]):
            rodar(cfg, s, x.modelo, x.temperatura)
    else:
        rodar(x.config, x.suite, x.modelo, x.temperatura)
