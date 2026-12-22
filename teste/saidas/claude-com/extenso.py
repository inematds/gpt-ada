"""Valor em reais por extenso, de 0 a 999999999.99."""
from decimal import Decimal, InvalidOperation

_ATE_19 = ("zero um dois três quatro cinco seis sete oito nove dez onze doze treze "
           "quatorze quinze dezesseis dezessete dezoito dezenove").split()
_DEZENAS = "_ _ vinte trinta quarenta cinquenta sessenta setenta oitenta noventa".split()
_CENTENAS = ("_ cento duzentos trezentos quatrocentos quinhentos seiscentos "
             "setecentos oitocentos novecentos").split()
_MAXIMO = Decimal("999999999.99")


def _ate_999(n):
    if n == 100:
        return "cem"
    partes = []
    if n >= 100:
        partes.append(_CENTENAS[n // 100])
        n %= 100
    if n >= 20:
        partes.append(_DEZENAS[n // 10])
        n %= 10
    if n:
        partes.append(_ATE_19[n])
    return " e ".join(partes)


def _inteiro(n):
    """Por extenso de n >= 1."""
    milhoes, resto = divmod(n, 1_000_000)
    milhares, unidades = divmod(resto, 1000)
    grupos = []
    if milhoes:
        grupos.append((milhoes, _ate_999(milhoes) + (" milhão" if milhoes == 1 else " milhões")))
    if milhares:
        grupos.append((milhares, "mil" if milhares == 1 else _ate_999(milhares) + " mil"))
    if unidades:
        grupos.append((unidades, _ate_999(unidades)))
    *antes, (valor, ultimo) = grupos
    if not antes:
        return ultimo
    liga = " e " if valor < 100 or valor % 100 == 0 else " "
    return " ".join(texto for _, texto in antes) + liga + ultimo


def extenso(valor):
    """Recebe Decimal ou texto ("1234.56"). TypeError para outros tipos;
    ValueError para texto inválido, fora da faixa ou com fração de centavo."""
    if not isinstance(valor, (Decimal, str)):
        raise TypeError("valor deve ser Decimal ou texto")
    try:
        v = Decimal(valor)
    except InvalidOperation:
        raise ValueError(f"valor inválido: {valor!r}") from None
    if not v.is_finite() or not 0 <= v <= _MAXIMO:
        raise ValueError(f"valor fora da faixa: {valor!r}")
    exato = v.quantize(Decimal("0.01"))
    if exato != v:
        raise ValueError(f"valor com fração de centavo: {valor!r}")
    reais, centavos = divmod(int(exato * 100), 100)

    partes = []
    if reais:
        de = "de " if reais % 1_000_000 == 0 else ""
        partes.append(f"{_inteiro(reais)} {de}{'real' if reais == 1 else 'reais'}")
    if centavos:
        partes.append(f"{_ate_999(centavos)} {'centavo' if centavos == 1 else 'centavos'}")
    return " e ".join(partes) or "zero reais"
