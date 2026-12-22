"""Dias úteis pelo calendário de feriados nacionais (vigência: 2026 a 2035)."""
from datetime import date, timedelta

FERIADOS_FIXOS = {
    (1, 1), (4, 21), (5, 1), (9, 7), (10, 12),
    (11, 2), (11, 15), (11, 20), (12, 25),
}  # (mês, dia)


def pascoa(ano: int) -> date:
    """Domingo de Páscoa no calendário gregoriano (Meeus/Jones/Butcher)."""
    a = ano % 19
    b, c = divmod(ano, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mes, dia = divmod(h + l - 7 * m + 114, 31)
    return date(ano, mes, dia + 1)


def eh_util(data: date) -> bool:
    """Carnaval e Corpus Christi contam como dia útil."""
    return (
        data.weekday() < 5
        and (data.month, data.day) not in FERIADOS_FIXOS
        and data != pascoa(data.year) - timedelta(days=2)  # Sexta-feira Santa
    )


def ajusta(data: date) -> date:
    """Devolve a própria data, se for dia útil, ou o próximo dia útil."""
    while not eh_util(data):
        data += timedelta(days=1)
    return data
