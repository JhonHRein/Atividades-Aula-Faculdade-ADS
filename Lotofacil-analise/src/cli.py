import argparse
from statistics import mean

from src.config import MAX_DEzena, MIN_DEzena, QTDE_SORTEADA, RAW_FILE
from src.generator import aprender_perfil_estatistico, gerar_jogos_estatisticos
from src.ingest import carregar_sorteios
from src.metrics import calcular_frequencias, contar_pares_impares, soma_dezenas
from src.simulation import conferir_jogo


def comando_resumo() -> None:
    validos, invalidos = carregar_sorteios()
    freqs = calcular_frequencias(validos)
    top_5 = sorted(freqs.items(), key=lambda item: item[1], reverse=True)[:5]

    somas = [soma_dezenas(s) for s in validos]
    pares_media = mean(contar_pares_impares(s)[0] for s in validos) if validos else 0.0

    print(f"Sorteios válidos: {len(validos)} | Linhas inválidas/ignoradas: {len(invalidos)}")
    if validos:
        perfil = aprender_perfil_estatistico(validos)
        print(f"Intervalo: concurso {validos[0].concurso} até {validos[-1].concurso}")
        print(f"Soma média: {mean(somas):.1f} | Média de pares: {pares_media:.2f}")
        print("Top 5 dezenas:", ", ".join(f"{d:02d} ({qtd}x)" for d, qtd in top_5))
        print(
            "Base do gerador -> "
            f"repetições alvo: {perfil['repetidas_alvo']} | "
            f"pares alvo: {perfil['pares_alvo']} | "
            f"soma alvo: {perfil['soma_min']}..{perfil['soma_max']}"
        )


def comando_conferir(dezenas: list[int]) -> None:
    validos, _ = carregar_sorteios()
    resultado = conferir_jogo(dezenas, validos)
    print(f"Jogo conferido em {len(validos)} concursos:")
    for faixa, qtd in resultado.items():
        print(f"  {faixa} acertos: {qtd}x")


def comando_gerar(qtd: int, seed: int | None) -> None:
    validos, _ = carregar_sorteios()
    jogos = gerar_jogos_estatisticos(validos, qtd_jogos=qtd, seed=seed)
    for jogo in jogos:
        print(" ".join(f"{d:02d}" for d in jogo))


def _ler_dezenas_interativas() -> list[int] | None:
    raw = input("Digite 15 dezenas (1 a 25) separadas por espaço: ").strip()
    try:
        dezenas = [int(item) for item in raw.split()]
    except ValueError:
        print("Entrada inválida: use apenas números inteiros.")
        return None

    if len(dezenas) != QTDE_SORTEADA:
        print(f"Informe exatamente {QTDE_SORTEADA} dezenas.")
        return None
    if len(set(dezenas)) != QTDE_SORTEADA:
        print("Não repita dezenas no mesmo jogo.")
        return None
    if not all(MIN_DEzena <= d <= MAX_DEzena for d in dezenas):
        print(f"As dezenas devem estar entre {MIN_DEzena} e {MAX_DEzena}.")
        return None
    return sorted(dezenas)


def _adicionar_concurso_interativo() -> None:
    validos, _ = carregar_sorteios()
    concursos_existentes = {s.concurso for s in validos}

    concurso_raw = input("Número do concurso: ").strip()
    if not concurso_raw.isdigit():
        print("Concurso inválido: use apenas números.")
        return
    concurso = int(concurso_raw)
    if concurso in concursos_existentes:
        print(f"O concurso {concurso} já existe na base.")
        return

    data = input("Data (DD/MM/AAAA): ").strip()
    if len(data) != 10 or data[2] != "/" or data[5] != "/":
        print("Data inválida: use o formato DD/MM/AAAA.")
        return

    dezenas = _ler_dezenas_interativas()
    if dezenas is None:
        return

    dezenas_fmt = " ".join(f"{d:02d}" for d in dezenas)
    linha = f"Concurso: {concurso} | Data: {data} | Números: {dezenas_fmt}"

    conteudo_atual = RAW_FILE.read_text(encoding="utf-8", errors="replace")
    prefixo = "" if not conteudo_atual or conteudo_atual.endswith("\n") else "\n"
    RAW_FILE.write_text(conteudo_atual + prefixo + linha + "\n", encoding="utf-8")
    print(f"Concurso {concurso} adicionado com sucesso.")


def menu_interativo() -> None:
    while True:
        print("\n=== LOTOFÁCIL CLI ===")
        print("1 - Gerar dezenas (3 jogos)")
        print("2 - Estatísticas gerais e base do gerador")
        print("3 - Simulador (conferir meu jogo)")
        print("4 - Adicionar novo concurso")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            print()
            comando_gerar(qtd=3, seed=None)
        elif opcao == "2":
            comando_resumo()
        elif opcao == "3":
            dezenas = _ler_dezenas_interativas()
            if dezenas is not None:
                comando_conferir(dezenas)
        elif opcao == "4":
            _adicionar_concurso_interativo()
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")


def main() -> None:
    parser = argparse.ArgumentParser(description="CLI do pipeline Lotofácil")
    subparsers = parser.add_subparsers(dest="comando", required=False)

    subparsers.add_parser("resumo", help="Exibe resumo estatístico da base")

    p_conferir = subparsers.add_parser("conferir", help="Confere um jogo de 15 dezenas")
    p_conferir.add_argument(
        "dezenas",
        nargs=QTDE_SORTEADA,
        type=int,
        help="15 dezenas entre 1 e 25",
    )

    p_gerar = subparsers.add_parser("gerar", help="Gera jogos baseados no histórico")
    p_gerar.add_argument("--qtd", type=int, default=3, help="Quantidade de jogos")
    p_gerar.add_argument("--seed", type=int, default=None, help="Semente opcional")

    args = parser.parse_args()
    if args.comando is None:
        menu_interativo()
    elif args.comando == "resumo":
        comando_resumo()
    elif args.comando == "conferir":
        comando_conferir(args.dezenas)
    elif args.comando == "gerar":
        comando_gerar(args.qtd, args.seed)


if __name__ == "__main__":
    main()