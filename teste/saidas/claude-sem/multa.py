"""Total a pagar de um boleto, com multa e juros por atraso."""
from decimal import ROUND_HALF_UP, Decimal, localcontext

from diautil import ajusta


def total(valor, vencimento, pagamento):
    if isinstance(valor, float):
        raise TypeError("use Decimal ou texto para dinheiro, não float")
    valor = Decimal(valor)
    if not valor.is_finite() or valor < 0:
        raise ValueError("valor inválido")
    dias = (pagamento - ajusta(vencimento)).days
    with localcontext() as ctx:
        ctx.prec = 60
        if dias > 0:
            # 1 + 2% + 1% * dias/30 = (3060 + dias) / 3000; dividir por último
            # evita que a dízima de 1/30 estrague os casos de meio centavo.
            valor = valor * (3060 + dias) / 3000
        return valor.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
