"""Escrita de valores monetários em português brasileiro."""

from decimal import Decimal

_PEQUENOS = (
    "zero", "um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito",
    "nove", "dez", "onze", "doze", "treze", "quatorze", "quinze", "dezesseis",
    "dezessete", "dezoito", "dezenove",
)
_DEZENAS = (
    "", "", "vinte", "trinta", "quarenta", "cinquenta", "sessenta", "setenta",
    "oitenta", "noventa",
)
_CENTENAS = (
    "", "cento", "duzentos", "trezentos", "quatrocentos", "quinhentos",
    "seiscentos", "setecentos", "oitocentos", "novecentos",
)


def _grupo(n):
    if n < 20:
        return _PEQUENOS[n]
    if n == 100:
        return "cem"
    if n < 100:
        indice, resto = divmod(n, 10)
        inicio = _DEZENAS[indice]
    else:
        indice, resto = divmod(n, 100)
        inicio = _CENTENAS[indice]
    return inicio + " e " + _grupo(resto) if resto else inicio


def _reais(n):
    milhoes, resto = divmod(n, 1_000_000)
    milhares, unidades = divmod(resto, 1000)
    grupos = []
    if milhoes:
        grupos.append("um milhão" if milhoes == 1 else _grupo(milhoes) + " milhões")
        if not resto:
            return grupos[0] + " de reais"
    if milhares:
        grupos.append("mil" if milhares == 1 else _grupo(milhares) + " mil")
    if unidades or not n:
        grupos.append(_grupo(unidades))

    ultimo = unidades or milhares
    if len(grupos) > 1 and (ultimo < 100 or ultimo % 100 == 0):
        grupos[-1] = "e " + grupos[-1]
    return " ".join(grupos) + (" real" if n == 1 else " reais")


def extenso(valor):
    """Converte um valor em reais de até duas casas decimais em texto."""
    total = Decimal(valor) * 100
    if not 0 <= total <= 99_999_999_999 or total != int(total):
        raise ValueError("Valor fora da faixa ou com fração de centavo")
    reais, centavos = divmod(int(total), 100)
    partes = []
    if reais or not centavos:
        partes.append(_reais(reais))
    if centavos:
        partes.append(_grupo(centavos) + (" centavo" if centavos == 1 else " centavos"))
    return " e ".join(partes)
