from cnpj import valido
from extenso import extenso
from multa import total


def recibo(cnpj, valor, vencimento, pagamento):
    if not valido(cnpj):
        raise ValueError("CNPJ inválido")

    pago = total(valor, vencimento, pagamento)
    moeda = f"{pago:,.2f}".translate(str.maketrans(",.", ".,"))
    return f"Recebido em {pagamento:%d/%m/%Y} o total de R$ {moeda} ({extenso(pago)})."
