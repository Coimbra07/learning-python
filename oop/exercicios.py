# Exercício 1 — Classe e objetos
class Carro:
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano

    def apresentar(self):
        return f"O carro da marca {self.marca}, modelo {self.modelo} de ano {self.ano}, pode ser seu"

kwid = Carro("Renault", "Kwid", 2020)
kicks = Carro("Nissan", "Kicks", 2025)

print(kwid.apresentar())
print(kicks.apresentar())


# Exercício 2 — Herança e super()
class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

class Gerente(Funcionario):
    def __init__(self, nome, salario, departamento):
        super().__init__(nome, salario)
        self.departamento = departamento

    def apresentar(self):
        return f"O gerente {self.nome}, do departamento {self.departamento} tem o salário de {self.salario}"

pedro = Gerente("Pedro", "R$100000", "Desenvolvedor de software")
print(pedro.apresentar())


# Exercício 3 — Polimorfismo
class Pagamento:
    def pagar(self):
        return "Pagou no dinheiro"

class PagamentoCartao(Pagamento):
    def pagar(self):
        return "Pagou no cartão"

class PagamentoPix(Pagamento):
    def pagar(self):
        return "Pagou no pix"

pagamentos = [Pagamento(), PagamentoCartao(), PagamentoPix()]

for p in pagamentos:
    print(p.pagar())