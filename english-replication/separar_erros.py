"""Tira de um JSONL de interações as linhas com erro (ex.: Ollama caiu) e as guarda em <arquivo>.erros.jsonl,
para que a retomada as refaça. Uso: python3 separar_erros.py saida/interacoes_qwen.jsonl  → imprime quantas tirou."""
import json, sys
from pathlib import Path
p = Path(sys.argv[1])
if not p.exists():
    print(0); sys.exit()
boas, ruins = [], []
for l in p.read_text().splitlines():
    if not l.strip():
        continue
    try:
        (ruins if json.loads(l).get("erro") else boas).append(l)
    except json.JSONDecodeError:  # linha cortada (queda no meio da gravação)
        ruins.append(l)
if ruins:
    with open(str(p) + ".erros.jsonl", "a") as f:
        f.write("\n".join(ruins) + "\n")
    p.write_text("\n".join(boas) + "\n")
print(len(ruins))
