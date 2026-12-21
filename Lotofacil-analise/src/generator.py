from collections import Counter
import random
from statistics import median

from src.config import MAX_DEzena, MIN_DEzena, QTDE_SORTEADA
from src.ingest import Sorteio
from src.metrics import (
    calcular_frequencias,
    contar_pares_impares,
    repeticoes_concurso_anterior,
    soma_dezenas,
)


def aprender_perfil_estatistico(sorteios: list[Sorteio]) -> dict:
    if not sorteios:
        return {
            "repetidas_alvo": 9,
            "pares_alvo": 7,
            "soma_min": 170,
            "soma_max": 225,
            "frequencias": {d: 1 for d in range(MIN_DEzena, MAX_DEzena + 1)},
        }

    reps = [qtd for _, qtd in repeticoes_concurso_anterior(sorteios) if qtd is not None]
    repetidas_alvo = Counter(reps).most_common(1)[0][0] if reps else 9

    pares_hist = [contar_pares_impares(s)[0] for s in sorteios]
    pares_alvo = Counter(pares_hist).most_common(1)[0][0]

    somas = sorted(soma_dezenas(s) for s in sorteios)
    q1 = somas[len(somas) // 4]
    q3 = somas[(len(somas) * 3) // 4]
    med = median(somas)

    return {
        "repetidas_alvo": int(repetidas_alvo),
        "pares_alvo": int(pares_alvo),
        "soma_min": int(min(q1, med - 20)),
        "soma_max": int(max(q3, med + 20)),
        "frequencias": calcular_frequencias(sorteios),
    }


def _escolher_ponderado(
    candidatos: list[int],
    pesos_base: dict[int, int],
    qtd: int,
    rng: random.Random,
    pares_desejados: int | None = None,
) -> list[int]:
    disponiveis = list(candidatos)
    escolhidos: list[int] = []
    pares_atuais = 0

    while len(escolhidos) < qtd and disponiveis:
        restam_vagas = qtd - len(escolhidos)
        pool = disponiveis

        if pares_desejados is not None:
            faltam_pares = pares_desejados - pares_atuais
            if faltam_pares == restam_vagas:
                pool = [d for d in disponiveis if d % 2 == 0] or disponiveis
            elif faltam_pares == 0:
                pool = [d for d in disponiveis if d % 2 == 1] or disponiveis

        pesos = [max(1, pesos_base.get(d, 1)) for d in pool]
        sorteado = rng.choices(pool, weights=pesos, k=1)[0]

        escolhidos.append(sorteado)
        if sorteado % 2 == 0:
            pares_atuais += 1
        disponiveis.remove(sorteado)

    return escolhidos


def gerar_jogos_estatisticos(
    sorteios: list[Sorteio],
    qtd_jogos: int = 3,
    seed: int | None = None,
) -> list[tuple[int, ...]]:
    if len(sorteios) < 2:
        raise ValueError("São necessários ao menos 2 sorteios para aprender repetições.")

    perfil = aprender_perfil_estatistico(sorteios)
    ultimo_set = set(sorteios[-1].dezenas)
    todas = list(range(MIN_DEzena, MAX_DEzena + 1))

    repetidas_pool = sorted(ultimo_set)
    novas_pool = sorted(set(todas) - ultimo_set)

    rep_alvo = min(perfil["repetidas_alvo"], len(repetidas_pool), QTDE_SORTEADA)
    novas_alvo = QTDE_SORTEADA - rep_alvo
    pares_alvo = perfil["pares_alvo"]
    freqs = perfil["frequencias"]

    rng = random.Random(seed)
    jogos: set[tuple[int, ...]] = set()
    tentativas = 0
    max_tentativas = qtd_jogos * 400

    while len(jogos) < qtd_jogos and tentativas < max_tentativas:
        tentativas += 1

        # Distribui o alvo de pares de forma proporcional entre repetidas e novas
        pares_rep = min(
            len([d for d in repetidas_pool if d % 2 == 0]),
            max(0, round(pares_alvo * (rep_alvo / QTDE_SORTEADA))),
        )
        pares_rep = min(pares_rep, rep_alvo)

        rep_escolhidas = _escolher_ponderado(
            repetidas_pool, freqs, rep_alvo, rng, pares_desejados=pares_rep
        )
        pares_ja_usados = sum(1 for d in rep_escolhidas if d % 2 == 0)
        pares_novas_alvo = max(0, pares_alvo - pares_ja_usados)

        novas_escolhidas = _escolher_ponderado(
            novas_pool, freqs, novas_alvo, rng, pares_desejados=pares_novas_alvo
        )

        combinacao = tuple(sorted(rep_escolhidas + novas_escolhidas))
        if len(combinacao) != QTDE_SORTEADA:
            continue

        soma = sum(combinacao)
        if tentativas < max_tentativas // 2 and not (
            perfil["soma_min"] <= soma <= perfil["soma_max"]
        ):
            continue

        jogos.add(combinacao)

    return sorted(jogos)