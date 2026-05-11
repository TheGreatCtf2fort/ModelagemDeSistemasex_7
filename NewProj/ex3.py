##Code smell: Bloater metodo longo

def criar_reserva(nome_hospede, cpf_hospede, email_hospede,
                   numero_quarto, tipo_quarto,
                   data_checkin, data_checkout,
                   valor_diaria, possui_cafe_da_manha):

    exibir_reserva(nome_hospede, cpf_hospede,
                   numero_quarto, tipo_quarto,
                   data_checkin, data_checkout)

    total = calcular_total(data_checkin, data_checkout,
                            valor_diaria, possui_cafe_da_manha)

    print(f"Total da hospedagem: R$ {total:.2f}")


def exibir_reserva(nome, cpf, quarto, tipo, checkin, checkout):
    print(f"Reserva criada para {nome} (CPF: {cpf})")
    print(f"Quarto: {quarto} ({tipo})")
    print(f"De {checkin} até {checkout}")


def calcular_total(checkin, checkout, valor_diaria, cafe):
    dias = (checkout - checkin).days
    total = dias * valor_diaria

    if cafe:
        total += 50 * dias

    return total
