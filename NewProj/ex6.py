## Code smell: comentários obvious, descartáveis

class ProcessadorFinanceiro:
    def processar_pagamento_credito(self, valor):
        # Verifica se o valor é maior que zero e retorna se com o valor se é valido ou uma mensagem de erro
        if valor > 0:
            valor_com_taxa = valor + (valor * 0.05)
            print(f"Processando crédito: R$ {valor_com_taxa}")
        else:
            print("Valor inválido")

    def processar_pagamento_debito(self, valor):
        # Verifica se o valor é maior que zero e retorna se com o valor se é valido ou uma mensagem de erro
        if valor > 0:
            valor_com_taxa = valor - (valor * 0.02)
            print(f"Processando debito: R$ {valor_com_taxa}")
        else:
            print("Valor inválido")