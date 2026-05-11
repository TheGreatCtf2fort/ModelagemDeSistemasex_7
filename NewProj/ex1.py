## Esse código tem um code smell bloater (metodo longo)

class GerenciadorDeVendas:

    def processar_venda_e_gerar_relatorio(self, itens, cliente, metodo_pagamento):
        total = self.calcular_total(itens)
        total = self.aplicar_desconto(total, cliente)

        self.processar_pagamento(total, metodo_pagamento)

        print("Venda processada com sucesso!")

    def calcular_total(self, itens):
        total = 0
        for item in itens:
            total += item['preco'] * item['quantidade']
        return total

    def aplicar_desconto(self, total, cliente):
        if cliente['tipo'] == 'VIP':
            return total * 0.9
        return total

    def processar_pagamento(self, total, metodo_pagamento):
        if metodo_pagamento == 'CARTAO':
            print(f"Cobrando R$ {total:.2f} no cartão de crédito...")
        elif metodo_pagamento == 'BOLETO':
            print(f"Gerando boleto no valor de R$ {total:.2f}...")