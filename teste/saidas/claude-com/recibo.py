"""Texto do recibo de pagamento de um título."""
from datetime import date
from decimal import Decimal

from cnpj import valido
from extenso import extenso
from multa import total


def _reais(valor: Decimal) -> str:
    """Decimal("1234.56") -> "1.234,56"."""
    return f"{valor:,.2f}".translate(str.maketrans(",.", ".,"))


def recibo(cnpj: str, valor: Decimal | str, vencimento: date, pagamento: date) -> str:
    """Recibo com o total devido na data do pagamento. ValueError se o CNPJ for inválido."""
    if not valido(cnpj):
        raise ValueError(f"CNPJ inválido: {cnpj!r}")
    pago = total(valor, vencimento, pagamento)
    dia = f"{pagamento.day:02d}/{pagamento.month:02d}/{pagamento.year:04d}"
    return f"Recebido em {dia} o total de R$ {_reais(pago)} ({extenso(pago)})."
