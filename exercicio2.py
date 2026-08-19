# 1. Classe Mãe
class Carro:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        self.combustivel = 100

    def acelerar(self):
        if self.combustivel >= 10:
            self.combustivel -= 10
            print(f"O carro acelerou! Combustível restante: {self.combustivel}%")
        else:
            print("Sem combustível suficiente para acelerar!")

    def painel(self):
        print(f"[{self.marca} {self.modelo}] Combustível: {self.combustivel}%")


# 2. Classe Filha
class CarroEletrico(Carro):
    def __init__(self, marca, modelo):
        # Inicializa os atributos da classe base
        super().__init__(marca, modelo)
        # Substitui a necessidade do combustível tradicional pela bateria
        self.bateria = 100

    # Sobrescreve o método acelerar()
    def acelerar(self):
        if self.bateria >= 5:
            self.bateria -= 5
            print(f"O carro elétrico acelerou silenciosamente! Bateria restante: {self.bateria}%")
        else:
            print("Bateria insuficiente! Por favor, recarregue o veículo.")

    # Método para restaurar a bateria
    def recarregar(self):
        self.bateria = 100
        print("Bateria recarregada com sucesso para 100%!")

    # Sobrescreve o método painel()
    def painel(self):
        print(f"[{self.marca} {self.modelo}] Bateria: {self.bateria}%")


# --- Demonstração de uso ---

meu_eletrico = CarroEletrico(marca="Tesla", modelo="Model 3")

# Exibe o painel inicial
meu_eletrico.painel()

# Acelera algumas vezes
meu_eletrico.acelerar()
meu_eletrico.acelerar()

# Verifica o painel atualizado
meu_eletrico.painel()

# Recarrega o veículo
meu_eletrico.recarregar()
meu_eletrico.painel()