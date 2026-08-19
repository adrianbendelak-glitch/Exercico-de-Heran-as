# 1. Classe Mãe
class Funcionario:
    def __init__(self, nome, cpf, salario):
        self.nome = nome
        self.cpf = cpf
        self.salario = salario

    def exibir_dados(self):
        print(f"Nome: {self.nome} | CPF: {self.cpf} | Salário: R$ {self.salario:.2f}")

    def aumentar_salario(self, percentual):
        aumento = self.salario * (percentual / 100)
        self.salario += aumento
        print(f"Salário de {self.nome} reajustado em {percentual}%! Novo salário: R$ {self.salario:.2f}")


# 2. Classe Filha
class Gerente(Funcionario):
    def __init__(self, nome, cpf, salario, setor):
        # Herda nome, cpf e salario da classe Funcionario
        super().__init__(nome, cpf, salario)
        # Atributo exclusivo
        self.setor = setor

    def receber_bonificacao(self):
        bonificacao = self.salario * 0.10
        self.salario += bonificacao
        print(f"🎉 Parabéns, Gerente {self.nome}! Você recebeu uma bonificação de 10% (R$ {bonificacao:.2f}) pelo ótimo desempenho no setor de {self.setor}!")

    # Sobrescreve exibir_dados para incluir o setor
    def exibir_dados(self):
        print(f"Nome: {self.nome} | CPF: {self.cpf} | Setor: {self.setor} | Salário: R$ {self.salario:.2f}")


# --- Demonstração de uso ---

# Instanciando um funcionário comum
f1 = Funcionario(nome="Carlos Silva", cpf="123.456.789-00", salario=3000.00)
f1.exibir_dados()
f1.aumentar_salario(percentual=10)
f1.exibir_dados()

print("-" * 50)

# Instanciando um gerente
g1 = Gerente(nome="Ana Souza", cpf="987.654.321-11", salario=8000.00, setor="Tecnologia")
g1.exibir_dados()
g1.receber_bonificacao()
g1.exibir_dados()