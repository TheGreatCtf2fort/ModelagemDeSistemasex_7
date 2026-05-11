## Abusador de OO, algumas classes contem dados que poderiam estar na mesma classe.

class Endereco:
    def __init__(self, rua, estado, pais, ):
        self.rua = rua
        self.pais = pais
        self.estado = estado

class Cliente:
    def __init__(self, nome, endereco, pedido):
        self.nome = nome
        self.endereco = endereco
        self.pedido = pedido

class Pedido:
    def __init__(self, valor):
        self.valor = valor

def verificar_frete_internacional(pedido):
    pais_destino = pedido.cliente.endereco.estado.pais.nome

    if pais_destino == "Brasil":
        print("Sujeito a taxa de importação.")
    else:
        print("Frete nacional padrão.")