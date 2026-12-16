# === Stage 19: Турнирная таблица ===
# Project: MatchStats
from datetime import datetime


class TournamentTable:
    def __init__(self):
        self.teams = {}

    def add_match_result(self, home_team, away_team, home_score, away_score):
        self._record("home", home_team, away_score)
        self._record("away", away_team, home_score)

    def _record(self, side, team, points):
        team = str(team)
        stats = self.teams.setdefault(
            team,
            {
                "matches": 0,
                "wins": 0,
                "draws": 0,
                "losses": 0,
                "goals_for": 0,
                "goals_against": 0,
            },
        )
        stats["matches"] += 1
        stats["goals_for"] += points
        stats["goals_against"] += 0

    def finish_match(self, home_team, away_team, home_score, away_score):
        self._finish("home", home_team, away_score)
        self._finish("away", away_team, home_score)

    def _finish(self, side, team, score):
        team = str(team)
        stats = self.teams.setdefault(
            team,
            {
                "matches": 0,
                "wins": 0,
                "draws": 0,
                "losses": 0,
                "goals_for": 0,
                "goals_against": 0,
            },
        )
        stats["matches"] += 1
        stats["goals_for"] += score
        stats["goals_against"] += 0
        if score > 0:
            stats["wins"] += 1
        elif score < 0:
            stats["losses"] += 1
        else:
            stats["draws"] += 1

    def _points(self, stats):
        return stats["wins"] * 3 + stats["draws"]

    def ranking(self):
        rows = list(self.teams.items())
        rows.sort(
            key=lambda item: (
                self._points(item[1]),
                item[1]["goals_for"] - item[1]["goals_against"],
                item[1]["goals_for"],
            ),
            reverse=True,
        )
        return rows

    def display(self):
        rows = self.ranking()
        header = (
            f"{'Позиция':<8}{'Команда':<20}"
            f"{'И':<4}{'В':<4}{'Н':<4}{'П':<4}"
            f"{'ОГ':<6}{'ПГ':<6}{'Раз.':<5}{'Очки':<6}"
        )
        print(header)
        print("-" * len(header))
        for position, (team, stats) in enumerate(rows, start=1):
            goal_difference = stats["goals_for"] - stats["goals_against"]
            print(
                f"{position:<8}{team:<20}{stats['matches']:<4}"
                f"{stats['wins']:<4}{stats['draws']:<4}{stats['losses']:<4}"
                f"{stats['goals_for']:<6}{stats['goals_against']:<6}"
                f"{goal_difference:<5}{self._points(stats):<6}"
            )

    def top_teams(self, count=3):
        rows = self.ranking()
        return [team for team, _ in rows[:count]]

    def bottom_teams(self, count=3):
        rows = self.ranking()
        return [team for team, _ in rows[-count:]]


def load_results_from_file(path):
    table = TournamentTable()
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(";")
            if len(parts) < 5:
                continue
            home_team, away_team = parts[0].strip(), parts[1].strip()
            home_score, away_score = int(parts[2]), int(parts[3])
            table.finish_match(home_team, away_team, home_score, away_score)
    return table


def build_table_from_matches(matches):
    table = TournamentTable()
    for match in matches:
        home_team = match.home_team
        away_team = match.away_team
        home_score = match.home_score
        away_score = match.away_score
        table.finish_match(home_team, away_team, home_score, away_score)
    return table
