from collections import Counter

from src.config import MAX_DEzena, MIN_DEzena, QTDE_SORTEADA
from src.ingest import Sorteio


def validar_jogo(jogo: set[int] | list[int] | tuple[int, ...]) -> set[int]:
    dezenas = set(jogo)
    if len(dezenas) != QTDE_SORTEADA:
        raise ValueError(f"O jogo deve ter exatamente {QTDE_SORTEADA} dezenas distintas.")
    if not all(MIN_DEzena <= d <= MAX_DEzena for d in dezenas):
        raise ValueError(f"As dezenas devem estar entre {MIN_DEzena} e {MAX_DEzena}.")
    return dezenas


def conferir_jogo(
    jogo: set[int] | list[int] | tuple[int, ...],
    sorteios: list[Sorteio],
) -> dict[int, int]:
    jogo_set = validar_jogo(jogo)
    acertos_contagem: Counter[int] = Counter()

    for sorteio in sorteios:
        acertos = len(jogo_set & set(sorteio.dezenas))
        if acertos >= 11:
            acertos_contagem[acertos] += 1

    return {faixa: acertos_contagem.get(faixa, 0) for faixa in (11, 12, 13, 14, 15)}