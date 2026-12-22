"""Dias úteis pelo calendário de feriados nacionais (2026 a 2035)."""
from datetime import date, timedelta

_FIXOS = {(1, 1), (21, 4), (1, 5), (7, 9), (12, 10), (2, 11), (15, 11), (20, 11), (25, 12)}


def _pascoa(ano):
    """Domingo de Páscoa (algoritmo gregoriano de Meeus/Jones/Butcher)."""
    a, (b, c) = ano % 19, divmod(ano, 100)
    d, e = divmod(b, 4)
    g = (8 * b + 13) // 25
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    j = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * j) // 451
    mes, dia = divmod(h + j - 7 * m + 114, 31)
    return date(ano, mes, dia + 1)


def _util(data):
    return (data.weekday() < 5
            and (data.day, data.month) not in _FIXOS
            and data != _pascoa(data.year) - timedelta(days=2))


def ajusta(data):
    if not 2026 <= data.year <= 2035:
        raise ValueError("data fora do período de 2026 a 2035")
    while not _util(data):
        data += timedelta(days=1)
    return data
