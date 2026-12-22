from decimal import Decimal, ROUND_HALF_UP

import diautil


def total(valor, vencimento, pagamento):
    """Calcula o total do boleto após ajustar o vencimento para dia útil."""
    valor = Decimal(valor)
    atraso = (pagamento - diautil.ajusta(vencimento)).days
    if atraso > 0:
        multa = valor * Decimal("0.02")
        juros = valor * Decimal("0.01") * atraso / 30
        valor += multa + juros
    return valor.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
