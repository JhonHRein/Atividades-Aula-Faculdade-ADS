from dataclasses import dataclass
from pathlib import Path
import re

from src.config import MAX_DEzena, MIN_DEzena, QTDE_SORTEADA, RAW_FILE


@dataclass(frozen=True)
class Sorteio:
    concurso: int
    data: str
    dezenas: tuple[int, ...]


def parse_linha(linha: str) -> Sorteio | None:
    partes = [p.strip() for p in linha.split("|")]
    if len(partes) != 3:
        return None

    concurso_txt, data_txt, dezenas_txt = partes

    m_concurso = re.search(r"\d+", concurso_txt)
    m_data = re.search(r"\d{2}/\d{2}/\d{4}", data_txt)
    if not m_concurso or not m_data:
        return None

    dezenas = [int(n) for n in re.findall(r"\b\d{1,2}\b", dezenas_txt)]
    if len(dezenas) != QTDE_SORTEADA:
        return None
    if len(set(dezenas)) != QTDE_SORTEADA:
        return None
    if not all(MIN_DEzena <= d <= MAX_DEzena for d in dezenas):
        return None

    return Sorteio(
        concurso=int(m_concurso.group(0)),
        data=m_data.group(0),
        dezenas=tuple(sorted(dezenas)),
    )


def carregar_sorteios(caminho: Path = RAW_FILE) -> tuple[list[Sorteio], list[tuple[int, str]]]:
    validos: list[Sorteio] = []
    invalidos: list[tuple[int, str]] = []

    linhas = caminho.read_text(encoding="utf-8", errors="replace").splitlines()
    for numero_linha, raw in enumerate(linhas, start=1):
        linha = raw.strip()
        if not linha:
            continue
        sorteio = parse_linha(linha)
        if sorteio is None:
            invalidos.append((numero_linha, linha))
        else:
            validos.append(sorteio)

    return validos, invalidos