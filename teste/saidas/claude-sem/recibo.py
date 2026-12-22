"""Recibo de boleto pago, com multa e juros se houve atraso.

Uso: python3 recibo.py CNPJ VALOR VENCIMENTO PAGAMENTO
Ex.: python3 recibo.py 11.222.333/0001-81 1234.56 10/12/2026 22/12/2026
"""
import sys
from datetime import datetime

from cnpj import valido
from extenso import extenso
from multa import total


def recibo(cnpj, valor, vencimento, pagamento):
    if not valido(cnpj):
        raise ValueError("CNPJ inválido")
    pago = total(valor, vencimento, pagamento)
    numero = f"{pago:,.2f}".translate(str.maketrans(",.", ".,"))
    data = f"{pagamento.day:02}/{pagamento.month:02}/{pagamento.year:04}"
    return f"Recebido em {data} o total de R$ {numero} ({extenso(pago)})."


def _main(args):
    if len(args) != 4:
        sys.exit(__doc__.strip())
    try:
        vencimento, pagamento = (datetime.strptime(a, "%d/%m/%Y").date() for a in args[2:])
        print(recibo(args[0], args[1], vencimento, pagamento))
    except (ValueError, ArithmeticError) as erro:
        sys.exit(f"Erro: {erro}")


if __name__ == "__main__":
    _main(sys.argv[1:])
