"""Validação de CNPJ só de números."""
import re

_FORMA = re.compile(r"[0-9]{14}|[0-9]{2}\.[0-9]{3}\.[0-9]{3}/[0-9]{4}-[0-9]{2}")
_PESOS = (6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)


def _digito(numeros):
    pesos = _PESOS[-len(numeros):]
    resto = sum(n * p for n, p in zip(numeros, pesos)) % 11
    return 0 if resto < 2 else 11 - resto


def valido(texto):
    """True se texto é um CNPJ válido: 14 dígitos ou máscara completa."""
    if not isinstance(texto, str):
        return False
    texto = texto.strip(" ")
    if not _FORMA.fullmatch(texto):
        return False
    numeros = [int(c) for c in texto if c in "0123456789"]
    if len(set(numeros)) == 1:
        return False
    return (_digito(numeros[:12]) == numeros[12]
            and _digito(numeros[:13]) == numeros[13])
