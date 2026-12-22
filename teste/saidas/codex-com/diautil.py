from datetime import date, timedelta


_FERIADOS_FIXOS = {
    (1, 1), (4, 21), (5, 1), (9, 7), (10, 12),
    (11, 2), (11, 15), (11, 20), (12, 25),
}


def _sexta_santa(ano):
    # Cálculo gregoriano da Páscoa com constantes para 1900–2099.
    ciclo = ano % 19
    lua = (19 * ciclo + 24) % 30
    semana = (2 * (ano % 4) + 4 * (ano % 7) + 6 * lua + 5) % 7
    correcao = (ciclo + 11 * lua + 22 * semana) // 451
    pascoa = date(ano, 3, 22) + timedelta(days=lua + semana - 7 * correcao)
    return pascoa - timedelta(days=2)


def ajusta(data):
    """Retorna o primeiro dia útil a partir da data, inclusive."""
    while (
        data.weekday() >= 5
        or (data.month, data.day) in _FERIADOS_FIXOS
        or data == _sexta_santa(data.year)
    ):
        data += timedelta(days=1)
    return data
