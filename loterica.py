import hashlib
import secrets
import time


class SimuladorLotofacilCaotico:
    def __init__(self, semente: float | None = None, r: float = 3.9999, aquecimento: int = 120):
        if not (3.9 < r <= 4.0):
            raise ValueError("Use r bem próximo de 4.0 para regime caótico.")

        if semente is None:
            # Combina entropia do SO + relógio para cada execução ser nova
            base = hashlib.sha256(f"{secrets.token_hex(16)}:{time.time_ns()}".encode()).digest()
            semente = (int.from_bytes(base[:8], "big") % 9_999_999_999) / 10_000_000_000
            semente = min(max(semente, 1e-9), 1.0 - 1e-9)

        if not (0.0 < semente < 1.0):
            raise ValueError("A semente deve estar entre 0 e 1 (exclusivos).")

        self.x = semente
        self.r = r
        self.passo = 0
        # Salto de fase extra para não depender só do valor inicial
        self.salto = hashlib.sha256(secrets.token_bytes(16)).hexdigest()

        for _ in range(aquecimento):
            self._iterar_caos()

    def _iterar_caos(self) -> float:
        self.x = self.r * self.x * (1.0 - self.x)
        if self.x <= 1e-15 or self.x >= 1.0 - 1e-15:
            self.x = 0.3141592653589793
        return self.x

    def _mistura_caotica(self, indice: int) -> int:
        for _ in range(11):
            self._iterar_caos()
        self.passo += 1
        carga = f"{self.x:.17g}:{self.passo}:{indice}:{self.salto}".encode("utf-8")
        digest = hashlib.sha256(carga).digest()
        return int.from_bytes(digest[:8], "big")

    def sortear(self, qtd: int = 15, universo: int = 25) -> list[int]:
        bolas = list(range(1, universo + 1))
        for i in range(universo - 1, 0, -1):
            j = self._mistura_caotica(i) % (i + 1)
            bolas[i], bolas[j] = bolas[j], bolas[i]
        return sorted(bolas[:qtd])


def formatar_dezenas(dezenas: list[int]) -> str:
    return " - ".join(f"{d:02d}" for d in dezenas)


def imprimir_concursos(total_concursos: int = 5, semente: float | None = None) -> None:
    sim = SimuladorLotofacilCaotico(semente=semente)
    largura = 70

    print("=" * largura)
    print("SIMULADOR LOTOFÁCIL (MOTOR DO CAOS + ENTROPIA)".center(largura))
    print("=" * largura)

    anterior: set[int] | None = None
    for concurso in range(1, total_concursos + 1):
        dezenas = sim.sortear()
        atual = set(dezenas)
        linha = formatar_dezenas(dezenas)

        if anterior is None:
            info = "base"
        else:
            comuns = len(atual & anterior)
            info = f"repetidas do anterior: {comuns:02d}"

        print(f"Concurso {concurso:02d}:  {linha}   | {info}")
        anterior = atual

    print("=" * largura)


if __name__ == "__main__":
    imprimir_concursos(total_concursos=5)