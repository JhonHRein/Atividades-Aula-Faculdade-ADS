from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class AnaliseFaixas:
    qtd_repetidas: int
    dezenas: set[int]
    faixa_01_09: int
    faixa_10_20: int
    faixa_21_25: int


@dataclass(frozen=True)
class RelatorioHistorico:
    concursos: list[set[int]]
    transicoes: list[tuple[int, int, AnaliseFaixas]]
    media_repetidas: float
    total_repetidas_por_faixa: Counter[str]
    frequencia_geral: Counter[int]


def parsear_concurso(texto: str, qtd: int = 15, minimo: int = 1, maximo: int = 25) -> set[int]:
    partes = [p.strip() for p in texto.replace(",", " ").replace("-", " ").split() if p.strip()]
    if len(partes) != qtd:
        raise ValueError(f"Esperadas {qtd} dezenas, mas recebi {len(partes)}.")

    dezenas: set[int] = set()
    for p in partes:
        if not p.isdigit():
            raise ValueError(f"Valor inválido: '{p}'.")
        num = int(p)
        if not (minimo <= num <= maximo):
            raise ValueError(f"Dezena fora do intervalo {minimo:02d}..{maximo:02d}: {num:02d}.")
        dezenas.add(num)

    if len(dezenas) != qtd:
        raise ValueError("Existem dezenas duplicadas no mesmo concurso.")
    return dezenas


def classificar_faixa(dezena: int) -> str:
    if 1 <= dezena <= 9:
        return "01-09"
    if 10 <= dezena <= 20:
        return "10-20"
    return "21-25"


def analisar_historico(resultados: list[set[int]]) -> RelatorioHistorico:
    if len(resultados) < 2:
        raise ValueError("Informe pelo menos 2 concursos.")

    transicoes: list[tuple[int, int, AnaliseFaixas]] = []
    totais_faixa: Counter[str] = Counter()
    frequencia: Counter[int] = Counter()

    for jogo in resultados:
        frequencia.update(jogo)

    for i in range(1, len(resultados)):
        inter = resultados[i] & resultados[i - 1]
        f_baixa = sum(1 for d in inter if 1 <= d <= 9)
        f_meio = sum(1 for d in inter if 10 <= d <= 20)
        f_alta = sum(1 for d in inter if 21 <= d <= 25)

        totais_faixa["01-09"] += f_baixa
        totais_faixa["10-20"] += f_meio
        totais_faixa["21-25"] += f_alta

        analise = AnaliseFaixas(
            qtd_repetidas=len(inter),
            dezenas=inter,
            faixa_01_09=f_baixa,
            faixa_10_20=f_meio,
            faixa_21_25=f_alta,
        )
        transicoes.append((i, i + 1, analise))

    media_repetidas = sum(a.qtd_repetidas for _, _, a in transicoes) / len(transicoes)

    return RelatorioHistorico(
        concursos=resultados,
        transicoes=transicoes,
        media_repetidas=media_repetidas,
        total_repetidas_por_faixa=totais_faixa,
        frequencia_geral=frequencia,
    )


def formatar_dezenas(numeros: set[int] | list[int]) -> str:
    if not numeros:
        return "nenhuma"
    return " - ".join(f"{n:02d}" for n in sorted(numeros))


def ler_concursos(total: int = 10) -> list[set[int]]:
    resultados: list[set[int]] = []
    print(f"Digite {total} resultados reais (15 dezenas de 01 a 25 por linha):\n")
    for i in range(1, total + 1):
        while True:
            entrada = input(f"Concurso {i:02d}: ")
            try:
                resultados.append(parsear_concurso(entrada))
                break
            except ValueError as erro:
                print(f"  [!] {erro} Tente novamente.")
    return resultados


def imprimir_relatorio(rel: RelatorioHistorico) -> None:
    print("\n" + "=" * 78)
    print("ANÁLISE HISTÓRICA DE REPETIDAS — LOTOFÁCIL".center(78))
    print("=" * 78)

    for ant, atual, a in rel.transicoes:
        print(
            f"C{atual:02d} vs C{ant:02d} | rep: {a.qtd_repetidas:02d} "
            f"(01-09: {a.faixa_01_09}, 10-20: {a.faixa_10_20}, 21-25: {a.faixa_21_25}) | "
            f"{formatar_dezenas(a.dezenas)}"
        )

    soma_rep = sum(rel.total_repetidas_por_faixa.values())
    print("-" * 78)
    print(f"Média de repetidas por transição: {rel.media_repetidas:.2f} (referência teórica ~9,00)")
    print("Concentração das repetidas por faixa (na amostra):")
    for faixa in ("01-09", "10-20", "21-25"):
        qtd = rel.total_repetidas_por_faixa[faixa]
        pct = (qtd / soma_rep * 100) if soma_rep else 0.0
        print(f"  Faixa {faixa}: {qtd:2d} ({pct:5.1f}%)")
    print("=" * 78)


if __name__ == "__main__":
    dados = ler_concursos(total=10)
    relatorio = analisar_historico(dados)
    imprimir_relatorio(relatorio)