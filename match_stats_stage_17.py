# === Stage 17: Серии по дням ===
# Project: MatchStats
import datetime


class MatchSeries:
    def __init__(self, match):
        self.match = match
        self.start_date = match.date
        self.end_date = match.date
        self.events = []


def normalize_date(value):
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, str):
        for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y"):
            try:
                return datetime.datetime.strptime(value, fmt).date()
            except ValueError:
                continue
    raise ValueError("Неверный формат даты")


def build_match_series(matches):
    if not matches:
        return []
    normalized = [MatchSeries(normalize_date(m["date"])) for m in matches]
    return _merge_series(normalized)


def _merge_series(series_list):
    series_list = sorted(series_list, key=lambda s: s.start_date)
    merged = [series_list[0]]
    for series in series_list[1:]:
        if series.start_date > merged[-1].end_date:
            merged.append(series)
        else:
            merged[-1].end_date = series.end_date
            merged[-1].events.extend(series.events)
    return merged


def add_event(series, event):
    series.events.append(event)


def set_result(series, score_home, score_away, date=None):
    series.match["score"] = (score_home, score_away)
    if date is not None:
        series.end_date = normalize_date(date)
    else:
        series.end_date = series.match["date"]


def set_venue(series, place):
    series.match["venue"] = place


def set_goals(series, goals):
    if not isinstance(goals, list):
        goals = [goals]
    for goal in goals:
        series.events.append(goal)


def get_series_by_date(series_list, target_date):
    target_date = normalize_date(target_date)
    for series in series_list:
        if series.start_date <= target_date <= series.end_date:
            return series
    return None


def get_active_series(series_list):
    today = datetime.date.today()
    for series in series_list:
        if series.start_date <= today <= series.end_date:
            return series
    return None
