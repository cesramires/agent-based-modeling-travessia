"""Referência determinística para uma fila comum, com tempos relativos à entrada."""

from collections.abc import Iterable


def espera_minutos(carros_a_frente: int, lotes: Iterable[tuple[int, int]]) -> int | None:
    """Retorna o minuto do embarque, ou None se faltar acompanhamento.

    Cada par contém minuto desde a entrada e vagas liberadas para carros comuns.
    O carro de referência permanece na fila. Ninguém da frente desiste.
    As vagas já descontam outras classes. Não se modela o instante de partida.
    """
    if type(carros_a_frente) is not int or carros_a_frente < 0:
        raise ValueError("A quantidade de carros à frente deve ser inteira e não negativa.")
    posicao = carros_a_frente + 1
    anterior = 0
    embarque = None
    for minuto, vagas in lotes:
        if type(minuto) is not int or minuto < anterior:
            raise ValueError("Use minutos inteiros não negativos em ordem cronológica.")
        if type(vagas) is not int or vagas < 0:
            raise ValueError("Use vagas inteiras não negativas.")
        anterior = minuto
        posicao -= vagas
        if posicao <= 0 and embarque is None:
            embarque = minuto
    return embarque


if __name__ == "__main__":
    print("Exemplo sintético. Sem dados operacionais.")
    for vagas in (18, 17):
        espera = espera_minutos(37, [(4, 20), (14, vagas), (24, 20)])
        print(f"Segundo lote com {vagas} vagas comuns -> espera de {espera} min")
