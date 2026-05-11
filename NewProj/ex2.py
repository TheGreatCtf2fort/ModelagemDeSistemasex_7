## Code smell identificado: Bloater, lista longa de parametros

class Funcionario:
    def __init__(self, nome, cargo, salario):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario

    def Contato(self, ddd, telefone_numero):
        self.ddd = ddd
        self.telefone_numero = telefone_numero

    def Endereco(self, rua, numero, bairro, cidade, estado, cep):
        self.rua = rua
        self.numero = numero
        self.bairro = bairro
        self.cidade = cidade
        self.estado = estado
        self.cep = cep

    def exibir_dados(self):
        print(f"Funcionario: {self.nome} - {self.cargo}")
        print(f"Contato ({self.ddd}) {self.telefone_numero}")
        print(f"Endereço {self.rua}, {self.numero}, {self.bairro}, {self.cidade}, {self.estado}/{self.estado} - CEP: {self.cep}")