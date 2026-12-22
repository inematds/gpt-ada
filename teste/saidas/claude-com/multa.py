"""Total a pagar de um título, com multa e juros por atraso."""
from datetime import date
from decimal import ROUND_HALF_UP, Decimal

from diautil import ajusta

CENTAVO = Decimal("0.01")


def total(valor: Decimal | str, vencimento: date, pagamento: date) -> Decimal:
    """Multa de 2% mais juros simples de 1% ao mês (1/30 por dia de atraso)."""
    devido = Decimal(valor)
    atraso = (pagamento - ajusta(vencimento)).days
    if atraso > 0:
        # 1 + 2/100 + atraso/3000, com a divisão por último para não perder precisão
        devido = devido * (3060 + atraso) / 3000
    return devido.quantize(CENTAVO, rounding=ROUND_HALF_UP)
