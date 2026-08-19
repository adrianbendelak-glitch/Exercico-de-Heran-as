# 1. Classe Mãe
class Animal:
    def __init__(self, nome, especie):
        self.nome = nome
        self.especie = especie

    def fazer_som(self):
        print(f"{self.nome} faz um som genérico.")


# 2. Classes Filhas
class Cachorro(Animal):
    def __init__(self, nome, raca):
        super().__init__(nome, especie="Canino")
        self.raca = raca

    def fazer_som(self):
        print(f"{self.nome} ({self.raca}): Au Au!")


class Gato(Animal):
    def __init__(self, nome, raca):
        super().__init__(nome, especie="Felino")
        self.raca = raca

    def fazer_som(self):
        print(f"{self.nome} ({self.raca}): Miau!")


class Vaca(Animal):
    def __init__(self, nome, raca):
        super().__init__(nome, especie="Bovino")
        self.raca = raca

    def fazer_som(self):
        print(f"{self.nome} ({self.raca}): Mooo!")


# 3. Instanciação dos objetos
dog = Cachorro(nome="Ronaldo", raca="PitBull")
cat = Gato(nome="Nica", raca="Persan")
cow = Vaca(nome="Sigma Boy", raca="Americana")

# 4. Demonstração do Polimorfismo
animais = [dog, cat, cow]

print("--- Sons dos Animais ---")
for animal in animais:
    # Mesmo chamando o mesmo método 'fazer_som()',
    # cada classe filha responde de forma diferente.
    animal.fazer_som()