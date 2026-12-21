from collections import Counter

from src.config import MAX_DEzena, MIN_DEzena
from src.ingest import Sorteio


def calcular_frequencias(sorteios: list[Sorteio]) -> dict[int, int]:
    contagem = Counter({dezena: 0 for dezena in range(MIN_DEzena, MAX_DEzena + 1)})
    for sorteio in sorteios:
        contagem.update(sorteio.dezenas)
    return dict(contagem)


def contar_pares_impares(sorteio: Sorteio) -> tuple[int, int]:
    pares = sum(1 for dezena in sorteio.dezenas if dezena % 2 == 0)
    impares = len(sorteio.dezenas) - pares
    return pares, impares


def soma_dezenas(sorteio: Sorteio) -> int:
    return sum(sorteio.dezenas)


def repeticoes_concurso_anterior(sorteios: list[Sorteio]) -> list[tuple[int, int | None]]:
    resultado: list[tuple[int, int | None]] = []
    anterior: set[int] | None = None

    for sorteio in sorteios:
        atual = set(sorteio.dezenas)
        if anterior is None:
            resultado.append((sorteio.concurso, None))
        else:
            resultado.append((sorteio.concurso, len(atual & anterior)))
        anterior = atual

    return resultado