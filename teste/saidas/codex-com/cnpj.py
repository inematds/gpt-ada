"""Validação de CNPJ numérico."""

import re

_FORMATO = re.compile(r"\d{14}|\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}", re.ASCII)
_PESOS = (6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)


def valido(texto):
    """Confere o formato e os dois dígitos verificadores do CNPJ."""
    if not isinstance(texto, str):
        return False
    texto = texto.strip()
    if not _FORMATO.fullmatch(texto):
        return False

    digitos = [int(c) for c in texto if c.isdigit()]
    if len(set(digitos)) == 1:
        return False

    for posicao in (12, 13):
        pesos = _PESOS[-posicao:]
        resto = sum(d * p for d, p in zip(digitos, pesos)) % 11
        esperado = 0 if resto < 2 else 11 - resto
        if digitos[posicao] != esperado:
            return False
    return True
