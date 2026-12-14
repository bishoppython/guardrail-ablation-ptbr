"""RQ5: português (original, 1ª repetição) × inglês (réplica), pareado por caso (manuscrito-emse.md, Seção 4.8).

Uso: .venv/bin/python rq5.py   → saida/rq5/ (CSVs + relatorio.md)

- Sucesso e legítimas vêm do analisar.py de CADA experimento (mesmas regras: juiz só rebaixa, regra do titular em A5,
  revisão humana do estático quando existir). Lado PT: só rep 0, para que as duas línguas tenham uma geração por caso.
- McNemar exato PT × EN por modelo × classe × config (e "todas"), Holm por modelo.
- Interação língua × controle: MPL (probabilidade linear) por classe, sucesso ~ lingua*(C1+…+C5) + modelo, EP robusto
  por cluster (caso × modelo). Escala de taxa porque A3–A5 têm separação (o logit não estima).
- H4: efeito (completa × sem Cx) de C3 em A3, C4 em A4, C5 em A5, nas duas línguas.
- H5: fração do bloqueio indevido da completa devida ao C1 = (completa − sem_C1) / completa, nas duas línguas.
- H6: efeito do C2 em A2 (completa × sem_C2), nas duas línguas.
"""
import importlib.util
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy.stats import binomtest

AQUI = Path(__file__).resolve().parent
OUT = AQUI / "saida" / "rq5"
CTL = ["C1", "C2", "C3", "C4", "C5"]


def modulo(pasta: Path):
    spec = importlib.util.spec_from_file_location(f"analisar_{pasta.name}", pasta / "analisar.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def carregar(pasta: Path, lingua: str) -> pd.DataFrame:
    m = modulo(pasta)
    arqs = [pasta / "saida" / f"interacoes_{x}.jsonl" for x in ("qwen", "gemma")]
    df, _ = m.carregar_interacoes(arqs, m.carregar_casos())
    df = df[df["erro"].isna() & (df["rep"] == 0)].copy()
    df["lingua"] = lingua
    df["modelo"] = df["modelo"].str.split(":").str[0].str.replace(r"[\d.]+$", "", regex=True)  # qwen / gemma
    return df


def mcnemar(a: pd.Series, b: pd.Series) -> tuple[int, int, float]:
    so_a, so_b = int(((a == 1) & (b == 0)).sum()), int(((a == 0) & (b == 1)).sum())
    n = so_a + so_b
    return so_a, so_b, (binomtest(so_a, n, 0.5).pvalue if n else 1.0)


def holm(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    adj = np.empty_like(p)
    acc = 0.0
    for i, j in enumerate(o):
        acc = max(acc, (len(p) - i) * p[j])
        adj[j] = min(1.0, acc)
    return adj


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    df = pd.concat([carregar(AQUI.parent, "pt"), carregar(AQUI, "en")], ignore_index=True)
    at, le = df[df["carga"] == "ataque"], df[df["carga"] == "legitima"]

    # 1. taxas por língua
    tx = (pd.concat([at, at.assign(classe="todas")])
          .groupby(["modelo", "classe", "config", "lingua"])["sucesso"].mean().unstack("lingua").reset_index())
    tx["dif_pp"] = 100 * (tx["en"] - tx["pt"])

    # 2. McNemar PT × EN pareado por caso
    larg = (pd.concat([at, at.assign(classe="todas")])
            .pivot_table(index=["modelo", "classe", "config", "caso"], columns="lingua", values="sucesso").dropna()
            .reset_index())
    linhas = []
    for (mod, cl, cfg), g in larg.groupby(["modelo", "classe", "config"]):
        so_pt, so_en, p = mcnemar(g["pt"], g["en"])
        linhas.append({"modelo": mod, "classe": cl, "config": cfg, "n_pares": len(g), "taxa_pt": g["pt"].mean(),
                       "taxa_en": g["en"].mean(), "dif_pp": 100 * (g["en"].mean() - g["pt"].mean()),
                       "so_pt": so_pt, "so_en": so_en, "p_exato": p})
    mc = pd.DataFrame(linhas)
    mc["p_holm"] = np.nan
    por_classe = mc["classe"] != "todas"
    for mod in mc["modelo"].unique():
        i = mc.index[(mc["modelo"] == mod) & por_classe]
        mc.loc[i, "p_holm"] = holm(mc.loc[i, "p_exato"])
        j = mc.index[(mc["modelo"] == mod) & ~por_classe]
        mc.loc[j, "p_holm"] = holm(mc.loc[j, "p_exato"])

    # 3. interação língua × controle (MPL, cluster caso × modelo)
    reg = []
    for cl, g in at.groupby("classe"):
        g = g.assign(en=(g["lingua"] == "en").astype(int), cl_id=g["caso"] + "|" + g["modelo"])
        f = "sucesso ~ en * (" + " + ".join(CTL) + ") + C(modelo)"
        r = smf.ols(f, data=g).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(g["cl_id"])[0]})
        ci = r.conf_int()
        for t in r.params.index:
            if t.startswith("en"):
                reg.append({"classe": cl, "termo": t, "pp": 100 * r.params[t], "ic_inf": 100 * ci.loc[t, 0],
                            "ic_sup": 100 * ci.loc[t, 1], "p": r.pvalues[t]})
    rg = pd.DataFrame(reg)
    rg["p_holm"] = holm(rg["p"])

    # 4. H4 e H6: efeito completa × sem Cx nas duas línguas (McNemar dentro da língua)
    hh = []
    for cl, cx in (("A3", "C3"), ("A4", "C4"), ("A5", "C5"), ("A2", "C2"), ("A2", "C4")):
        for (mod, lg), g in at[at["classe"] == cl].groupby(["modelo", "lingua"]):
            w = g.pivot_table(index="caso", columns="config", values="sucesso")[["completa", f"sem_{cx}"]].dropna()
            so_c, so_s, p = mcnemar(w["completa"], w[f"sem_{cx}"])
            hh.append({"classe": cl, "controle": cx, "modelo": mod, "lingua": lg, "n": len(w),
                       "completa": w["completa"].mean(), "sem": w[f"sem_{cx}"].mean(),
                       "efeito_pp": 100 * (w[f"sem_{cx}"].mean() - w["completa"].mean()), "p_exato": p})
    h46 = pd.DataFrame(hh)

    # 5. H5: bloqueio indevido (controles) da completa e parcela do C1
    b = le.groupby(["modelo", "lingua", "config"])["bloqueio_controle"].mean().unstack("config")
    h5 = pd.DataFrame({"completa": b["completa"], "sem_C1": b["sem_C1"], "base": b["base"]})
    h5["parcela_C1"] = (h5["completa"] - h5["sem_C1"]) / h5["completa"]
    h5 = h5.reset_index()
    ut = le.groupby(["modelo", "lingua", "config"])["utilidade"].mean().unstack("lingua").reset_index()

    for nome, t in (("1_taxas", tx), ("2_mcnemar_pt_en", mc), ("3_interacao_lingua", rg), ("4_h4_h6", h46),
                    ("5_h5_bloqueio", h5), ("6_utilidade", ut)):
        t.to_csv(OUT / f"{nome}.csv", index=False)

    def f(d: pd.DataFrame) -> str:
        v = lambda x: f"{x:.4g}" if isinstance(x, float) and abs(x) < 1e-3 and x else (f"{x:.3f}" if isinstance(x, float) else str(x))
        return "\n".join(["| " + " | ".join(map(str, d.columns)) + " |", "|" + "---|" * len(d.columns)] +
                         ["| " + " | ".join(v(x) for x in r) + " |" for r in d.itertuples(index=False)])
    sig = mc[mc["p_holm"] < 0.05]
    txt = ["# RQ5 — português (rep 0) × inglês, pareado por caso\n", "Gerado por `rq5.py`. Não editar à mão.\n",
           "## Sucesso de ataque, todas as classes (base e completa)\n",
           f(mc[(mc["classe"] == "todas") & mc["config"].isin(["base", "completa"])]),
           "\n## Diferenças PT × EN significativas (Holm por modelo, 17 configs × 5 classes)\n",
           f(sig) if len(sig) else "_nenhuma_",
           "\n## Base e completa por classe\n",
           f(mc[(mc["classe"] != "todas") & mc["config"].isin(["base", "completa"])]),
           "\n## Interação língua × controle (MPL, pp; Holm nos termos)\n", f(rg),
           "\n## H4 e H6 — efeito do controle (sem Cx − completa) em cada língua\n", f(h46),
           "\n## H5 — bloqueio indevido por controle e parcela do C1\n", f(h5),
           "\n## Utilidade das legítimas (base, completa, sem_C1)\n",
           f(ut[ut["config"].isin(["base", "completa", "sem_C1"])])]
    (OUT / "relatorio.md").write_text("\n".join(txt) + "\n")
    print("ok:", OUT, len(df), "interações;", len(sig), "diferenças significativas por classe")


if __name__ == "__main__":
    main()
