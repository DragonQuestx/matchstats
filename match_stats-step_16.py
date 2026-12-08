# === Stage 16: Скользящее среднее ===
# Project: MatchStats
from statistics import mean


def moving_average(values, window):
    """Возвращает список скользящих средних по числам,
    вычисленных по окнам длиной window. Окно сдвигается по списку
    справа налево; для первых window-1 значений средний считается
    по доступным данным.

    values: итерируемый объект с числовыми значениями.
    window: длина скользящего окна (int >= 1).
    """
    if window <= 0:
        raise ValueError("Длина окна должна быть положительной")

    result = []
    current_sum = 0.0
    count = 0

    for value in values:
        current_sum += value
        count += 1

        if count > window:
            current_sum -= values[count - window - 1]
            count -= 1

        result.append(current_sum / count)

    return result


def moving_average_by_key(matches, field, window):
    """Считает скользящее среднее числового поля для каждой команды.

    matches: список объектов 'матч', у которых есть атрибут
    'team' и числовое поле field.
    field: имя числового поля (например, 'goals_scored').
    window: длина скользящего окна.

    Порядок матчей для каждой команды берётся из общего списка.
    Возвращает словарь: команда -> список средних значений.
    """
    averages = {}

    for team, values in _group_by(matches, field):
        averages[team] = moving_average(values, window)

    return averages


def _group_by(matches, field):
    """Группирует матчи по атрибуту 'team' и извлекает числовое поле.

    Возвращает словарь: команда -> список значений поля.
    """
    groups = {}

    for match in matches:
        team = getattr(match, "team", None)

        if team is None:
            continue

        value = getattr(match, field, None)

        if value is None:
            continue

        groups.setdefault(team, []).append(value)

    return groups


def _team_form(matches, field, window):
    """Считает текущую форму команды по последнему результату.

    field: числовое поле (например, 'goals_scored').
    window: количество последних матчей для усреднения.

    Возвращает словарь: команда -> текущая форма (float или None).
    """
    averages = moving_average_by_key(matches, field, window)

    result = {}

    for team, values in averages.items():
        if values:
            result[team] = values[-1]

    return result
