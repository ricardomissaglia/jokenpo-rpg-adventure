class Player:

    def __init__(self, nome, classe):
        self.nome = nome
        self.classe = classe
        self.nivel = 1
        self.xp = 0
        self.ouro = 0
        self.cooldown = 0

        if classe == "Guerreiro":
            self.hp_max = 140

        elif classe == "Arqueiro":
            self.hp_max = 120

        else:
            self.hp_max = 110

        self.hp = self.hp_max
        self.pocoes = 3

    def ganhar_xp(self, valor):

        self.xp += valor

        while self.xp >= 100:
            self.xp -= 100
            self.nivel += 1

            self.hp_max += 20

            # Recupera totalmente a vida ao subir de nível
            self.hp = self.hp_max

    def usar_pocao(self):

        if self.pocoes <= 0:
            return False

        if self.hp >= self.hp_max:
            return False

        self.hp += 30

        if self.hp > self.hp_max:
            self.hp = self.hp_max

        self.pocoes -= 1

        return True