from src.ingest import parse_linha


def test_parse_linha_valida():
    linha = "Concurso: 1 | Data: 29/09/2003 | Números: 02 03 05 06 09 10 11 13 14 16 18 20 23 24 25"
    sorteio = parse_linha(linha)

    assert sorteio is not None
    assert sorteio.concurso == 1
    assert sorteio.data == "29/09/2003"
    assert len(sorteio.dezenas) == 15
    assert sorteio.dezenas[0] == 2


def test_parse_linha_truncada_retorna_none():
    linha_incompleta = "Concurso: 1714 | Data: 01/09/2018 | Números: 01 04 07"
    assert parse_linha(linha_incompleta) is None