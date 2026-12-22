"""Validação de CNPJ numérico."""
import re

_FORMA = re.compile(r"[0-9]{14}|[0-9]{2}\.[0-9]{3}\.[0-9]{3}/[0-9]{4}-[0-9]{2}")
_PESOS = (6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)


def _digito(numeros):
    resto = sum(n * p for n, p in zip(numeros, _PESOS[-len(numeros):])) % 11
    return 0 if resto < 2 else 11 - resto


def valido(texto):
    if not isinstance(texto, str):
        return False
    texto = texto.strip(" ")
    if not _FORMA.fullmatch(texto):
        return False
    numeros = [int(c) for c in texto if c.isdigit()]
    if len(set(numeros)) == 1:
        return False
    return numeros[12] == _digito(numeros[:12]) and numeros[13] == _digito(numeros[:13])
