import random

OPCOES = [
    "Pedra",
    "Papel",
    "Tesoura"
]

def resultado(jogador, inimigo):
    if jogador == inimigo:
        return "empate"
    if (
        (jogador == "Pedra" and inimigo == "Tesoura")
        or
        (jogador == "Papel" and inimigo == "Pedra")
        or
        (jogador == "Tesoura" and inimigo == "Papel")
    ):
        return "vitoria"
    return "derrota"

def jogada_inimigo():
    return random.choice(OPCOES)