#!/usr/bin/env python3
"""Simulador do projeto fim-emprego (ARCKHÉ AI).

Refaz, com as contas abertas, as tabelas da análise "O Fórum está errado?".
Os números do Fórum Econômico Mundial vêm do Future of Jobs Report 2027.
Todo o resto é SIMULAÇÃO da ARCKHÉ AI: hipótese para testar planos, não previsão.

Uso:
  python3 simular.py --tudo
  python3 simular.py --forum | --escritorio | --demanda | --multiplicador |
                     --humanoide [--horas-robo 400] | --startup
  python3 simular.py --demanda --trabalhadores 100 --producao 50 --ganhos 20,50,100
"""
from __future__ import annotations

import argparse

# --- Fórum Econômico Mundial, Future of Jobs Report 2027 (fonte: fontes/wef) ---
FORUM = {
    "empresas": 1568,
    "porte_minimo": 500,
    "economias": 55,
    "setores": 28,
    "trabalhadores_representados_mi": 24,
    "empregos_cobertos_bi": 1.48,
    "cobertura_emprego_mundial_pct": 48,  # "approximately 48% of global employment" (OIT)
    "criados_mi": 217,
    "eliminados_mi": 128,
    "ia_criados_mi": 19,
    "ia_eliminados_mi": 18,
    "robotica_criados_mi": 10,
    "robotica_eliminados_mi": 9,
}

# --- SIMULAÇÃO ARCKHÉ AI: empresa de 100 pessoas, mesmo volume de produção ---
ESCRITORIO = {
    "Atendimento": (20, 10, 4, 1),
    "Financeiro": (10, 6, 3, 1),
    "Marketing": (15, 7, 3, 1),
    "Vendas": (15, 10, 5, 2),
    "Programação": (15, 7, 3, 1),
    "Recursos humanos": (8, 5, 2, 1),
    "Administrativo": (12, 6, 2, 1),
    "Direção": (5, 5, 4, 3),
}
NIVEIS = ("Tradicional", "AL3", "AL4", "AL5")

# --- SIMULAÇÃO ARCKHÉ AI: empresas que crescem até a mesma capacidade ---
STARTUP = {
    "1º ano": (10, 5, 1),
    "2º ano": (50, 15, 3),
    "3º ano": (100, 25, 5),
    "5º ano": (500, 100, 10),
}


def saldo(criados: float, eliminados: float) -> float:
    return criados - eliminados


def escritorio_totais() -> list[int]:
    return [sum(linha[i] for linha in ESCRITORIO.values()) for i in range(4)]


def reducao_pct(base: int, novo: int) -> int:
    return round((1 - novo / base) * 100)


def trabalhadores_necessarios(trabalhadores: float, crescimento_producao_pct: float,
                              ganho_produtividade_pct: float) -> float:
    """Pessoas necessárias com a mesma jornada: base x (1+producao) / (1+produtividade)."""
    return trabalhadores * (1 + crescimento_producao_pct / 100) / (1 + ganho_produtividade_pct / 100)


def producao_para_manter_horas(multiplicador: float) -> float:
    """Quanto a produção precisa crescer (%) para manter as mesmas horas de trabalho."""
    return (multiplicador - 1) * 100


def custo_hora(total_mensal: float, horas: float) -> float:
    return total_mensal / horas


HUMANO = {"Salário": 3000, "Encargos e benefícios": 1800}
ROBO = {"Amortização do equipamento": 2000, "Energia": 300, "Manutenção": 700, "Software e IA": 500}


def humanoide(horas_robo: float = 400, horas_humano: float = 176) -> dict:
    h_total, r_total = sum(HUMANO.values()), sum(ROBO.values())
    h_hora, r_hora = custo_hora(h_total, horas_humano), custo_hora(r_total, horas_robo)
    return {
        "humano_total": h_total, "robo_total": r_total,
        "humano_hora": round(h_hora, 2), "robo_hora": round(r_hora, 2),
        "diferenca_pct": round((1 - r_hora / h_hora) * 100),
    }


# ---------------------------------------------------------------- impressão
def _tabela(cab: list[str], linhas: list[list]) -> str:
    larg = [max(len(str(x)) for x in col) for col in zip(cab, *linhas)]
    fmt = "  ".join("{:<%d}" % w for w in larg)
    out = [fmt.format(*cab), fmt.format(*["-" * w for w in larg])]
    out += [fmt.format(*[str(x) for x in l]) for l in linhas]
    return "\n".join(out)


def mostra_forum() -> None:
    f = FORUM
    print("\n== Fórum Econômico Mundial — Future of Jobs Report 2027 (até 2032)")
    print(_tabela(["Abrangência", "Criados (mi)", "Eliminados (mi)", "Saldo (mi)"], [
        ["Todas as tendências", f["criados_mi"], f["eliminados_mi"], saldo(f["criados_mi"], f["eliminados_mi"])],
        ["Inteligência artificial", f["ia_criados_mi"], f["ia_eliminados_mi"], saldo(f["ia_criados_mi"], f["ia_eliminados_mi"])],
        ["Robótica e automação física", f["robotica_criados_mi"], f["robotica_eliminados_mi"],
         saldo(f["robotica_criados_mi"], f["robotica_eliminados_mi"])],
    ]))
    print(f"Quem respondeu: {f['empresas']} empresas, com {f["porte_minimo"]}+ funcionários, "
          f"{f['economias']} economias. Base: {f['empregos_cobertos_bi']} bilhão de empregos formais "
          f"(~{f['cobertura_emprego_mundial_pct']}% do emprego mundial).")


def mostra_escritorio() -> None:
    print("\n== SIMULAÇÃO ARCKHÉ AI — empresa de 100 pessoas, mesmo volume de produção")
    linhas = [[d, *v] for d, v in ESCRITORIO.items()]
    tot = escritorio_totais()
    linhas.append(["Total", *tot])
    linhas.append(["Redução", "—", *[f"{reducao_pct(tot[0], t)}%" for t in tot[1:]]])
    print(_tabela(["Departamento", *NIVEIS], linhas))


def mostra_demanda(trab: float = 100, prod: float = 50, ganhos=(20, 50, 100, 200, 500, 900)) -> None:
    print(f"\n== SIMULAÇÃO — {trab:g} milhões de trabalhadores, produção +{prod:g}% em 5 anos, mesma jornada")
    linhas = []
    for g in ganhos:
        n = trabalhadores_necessarios(trab, prod, g)
        linhas.append([f"{g:g}%", f"{n:g} mi", f"{(n / trab - 1) * 100:+.0f}%"])
    print(_tabela(["Ganho de produtividade", "Necessários", "Variação"], linhas))


def mostra_multiplicador() -> None:
    print("\n== Para manter as mesmas horas, a produção precisa crescer:")
    print(_tabela(["Produtividade por hora", "Aumento da produção"],
                  [[f"{m:g} vezes", f"{producao_para_manter_horas(m):,.0f}%".replace(",", ".")]
                   for m in (2, 5, 10, 20, 100)]))


def mostra_humanoide(horas_robo: float = 400) -> None:
    r = humanoide(horas_robo)
    print(f"\n== SIMULAÇÃO — custo mensal hipotético, humano × humanoide ({horas_robo:g} h úteis do robô)")
    print(_tabela(["", "Trabalhador", "Humanoide"], [
        ["Total mensal", f"R$ {r['humano_total']:,}".replace(",", "."), f"R$ {r['robo_total']:,}".replace(",", ".")],
        ["Custo por hora", f"R$ {r['humano_hora']:.2f}".replace(".", ","), f"R$ {r['robo_hora']:.2f}".replace(".", ",")],
    ]))
    sinal = "mais barato" if r["diferenca_pct"] > 0 else "mais caro"
    print(f"O robô sai {abs(r['diferenca_pct'])}% {sinal} por hora. (Exclui integração, seguro e outros custos.)")


def mostra_startup() -> None:
    print("\n== SIMULAÇÃO — pessoas para a mesma capacidade produtiva")
    print(_tabela(["Ano", "Tradicional", "AL3", "AL5"], [[a, *v] for a, v in STARTUP.items()]))
    t, _, a5 = STARTUP["5º ano"]
    print(f"No 5º ano: {t - a5} vagas que nunca foram criadas. Ninguém foi demitido.")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for nome in ("tudo", "forum", "escritorio", "demanda", "multiplicador", "humanoide", "startup"):
        p.add_argument(f"--{nome}", action="store_true")
    p.add_argument("--horas-robo", type=float, default=400)
    p.add_argument("--trabalhadores", type=float, default=100)
    p.add_argument("--producao", type=float, default=50)
    p.add_argument("--ganhos", default="20,50,100,200,500,900")
    a = p.parse_args()
    ganhos = [float(x) for x in a.ganhos.split(",")]
    algum = any(getattr(a, n) for n in ("forum", "escritorio", "demanda", "multiplicador", "humanoide", "startup"))
    if a.tudo or not algum:
        a.forum = a.escritorio = a.demanda = a.multiplicador = a.humanoide = a.startup = True
    if a.forum: mostra_forum()
    if a.escritorio: mostra_escritorio()
    if a.demanda: mostra_demanda(a.trabalhadores, a.producao, ganhos)
    if a.multiplicador: mostra_multiplicador()
    if a.humanoide: mostra_humanoide(a.horas_robo)
    if a.startup: mostra_startup()


if __name__ == "__main__":
    main()
