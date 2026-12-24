# === Stage 22: Календарная сетка ===
# Project: MatchStats
from calendar import monthcalendar
from datetime import date, timedelta


MONTH_NAMES = (
    "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
    "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь",
)


def _format_match(match):
    if match is None:
        return ""
    return f"{match['date'][:10]} {match['score']}"


class CalendarGrid:
    def __init__(self, year, month):
        self.year = year
        self.month = month
        self.events = {}

    def add_event(self, match):
        day = match["date"].day
        self.events.setdefault(day, []).append(match)

    def _build_weeks(self):
        grid = monthcalendar(self.year, self.month)
        return [week for week in grid if any(day for day in week)]

    def render(self):
        lines = []
        lines.append(f"Календарь {MONTH_NAMES[self.month - 1]} {self.year}")
        lines.append("-" * 30)
        for week in self._build_weeks():
            lines.append(" | ".join(f"{day:2}" for day in week))
            lines.append("-" * 30)
        return "\n".join(lines)


def print_calendar(year, month, matches):
    grid = CalendarGrid(year, month)
    for match in matches:
        grid.add_event(match)
    print(grid.render())
