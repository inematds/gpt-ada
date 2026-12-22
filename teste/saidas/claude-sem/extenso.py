"""Valor em reais por extenso."""
from decimal import Decimal

_ATE_19 = ("zero um dois três quatro cinco seis sete oito nove dez onze doze treze "
           "quatorze quinze dezesseis dezessete dezoito dezenove").split()
_DEZENAS = "_ _ vinte trinta quarenta cinquenta sessenta setenta oitenta noventa".split()
_CENTENAS = ("_ cento duzentos trezentos quatrocentos quinhentos seiscentos "
             "setecentos oitocentos novecentos").split()


def _grupo(n):
    """Número de 1 a 999 por extenso."""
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
    """Número de 1 a 999999999 por extenso."""
    milhoes, milhares, unidades = n // 1_000_000, n // 1000 % 1000, n % 1000
    grupos = []
    if milhoes:
        grupos.append((milhoes, _grupo(milhoes) + (" milhão" if milhoes == 1 else " milhões")))
    if milhares:
        grupos.append((milhares, "mil" if milhares == 1 else _grupo(milhares) + " mil"))
    if unidades:
        grupos.append((unidades, _grupo(unidades)))
    texto = " ".join(t for _, t in grupos[:-1])
    ultimo, texto_ultimo = grupos[-1]
    if not texto:
        return texto_ultimo
    liga = " e " if ultimo < 100 or ultimo % 100 == 0 else " "
    return texto + liga + texto_ultimo


def extenso(valor):
    if isinstance(valor, float):
        raise TypeError("use Decimal ou texto para dinheiro, não float")
    valor = Decimal(valor)
    if not valor.is_finite() or not 0 <= valor <= Decimal("999999999.99"):
        raise ValueError("valor fora da faixa de 0 a 999999999.99")
    if valor != valor.quantize(Decimal("0.01")):
        raise ValueError("valor com mais de duas casas decimais")
    reais, centavos = divmod(int(valor * 100), 100)

    partes = []
    if reais or not centavos:
        if reais == 0:
            partes.append("zero reais")
        elif reais == 1:
            partes.append("um real")
        else:
            de = " de" if reais % 1_000_000 == 0 else ""
            partes.append(f"{_inteiro(reais)}{de} reais")
    if centavos:
        partes.append(_grupo(centavos) + (" centavo" if centavos == 1 else " centavos"))
    return " e ".join(partes)
