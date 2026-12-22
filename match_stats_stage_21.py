# === Stage 21: Прогноз сроков ===
# Project: MatchStats
import datetime
from typing import List, Dict, Tuple


def _normalize_date(value: str) -> datetime.date:
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%Y/%m/%d"):
        try:
            return datetime.datetime.strptime(value, fmt).date()
        except (ValueError, TypeError):
            continue
    raise ValueError(f"Неверный формат даты: {value!r}")


def _interval_from_result(home_score: int, away_score: int) -> str:
    diff = home_score - away_score
    if diff > 0:
        return "Победа"
    if diff < 0:
        return "Поражение"
    return "Ничья"


def _interval_from_minutes(start: int, end: int) -> str:
    if start is None or end is None or end < start:
        return "Неизвестно"
    if end - start <= 45:
        return "1-й тайм"
    if end - start > 45:
        return "2-й тайм"
    return "Полный матч"


class IntervalPrediction:
    def __init__(self, intervals: List[Dict], home_goals: int = 0, away_goals: int = 0):
        self.intervals = intervals
        self.home_goals = home_goals
        self.away_goals = away_goals

    @classmethod
    def from_matches(cls, matches: List[Dict]) -> "IntervalPrediction":
        intervals: List[Dict] = []
        for match in matches:
            intervals.append({
                "date": match.get("date"),
                "opponent": match.get("opponent"),
                "home_score": match.get("home_score"),
                "away_score": match.get("away_score"),
                "place": match.get("place"),
            })
        return cls(intervals)

    @property
    def win_rate(self) -> float:
        if not self.intervals:
            return 0.0
        wins = sum(1 for i in self.intervals if i.get("home_score", 0) > i.get("away_score", 0))
        return wins / len(self.intervals) * 100

    @property
    def average_home_goals(self) -> float:
        scored = [i for i in self.intervals if i.get("home_score") is not None]
        if not scored:
            return 0.0
        return sum(i["home_score"] for i in scored) / len(scored)

    @property
    def average_away_goals(self) -> float:
        scored = [i for i in self.intervals if i.get("away_score") is not None]
        if not scored:
            return 0.0
        return sum(i["away_score"] for i in scored) / len(scored)

    def predict_next(self) -> Dict[str, int]:
        home = max(0, round(self.average_home_goals))
        away = max(0, round(self.average_away_goals))
        return {"home": home, "away": away}

    def format_report(self) -> str:
        prediction = self.predict_next()
        lines = [
            f"Прогноз ближайших матчей",
            f"Процент побед: {self.win_rate:.1f}%",
            f"Средний гол на дом: {self.average_home_goals:.2f}",
            f"Средний гол на вых: {self.average_away_goals:.2f}",
            f"Прогноз счёта: {prediction['home']}-{prediction['away']}",
        ]
        return "\n".join(lines)


def forecast_upcoming(matches: List[Dict]) -> IntervalPrediction:
    return IntervalPrediction.from_matches(matches)
