# === Stage 15: Недельный отчёт ===
# Project: MatchStats
weekly_report.py

from datetime import datetime


def format_score(home_score, away_score):
    return f"{home_score}:{away_score}"


def format_date(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").strftime("%d.%m")
    except (ValueError, TypeError):
        return date_str


def describe_event(event_type, event_detail):
    return f"{event_type}: {event_detail}"


def build_match_line(match):
    home = match.get("home", {})
    away = match.get("away", {})
    home_name = home.get("name", "—")
    away_name = away.get("name", "—")
    home_score = match.get("home_score", 0)
    away_score = match.get("away_score", 0)
    result = format_score(home_score, away_score)
    place = match.get("venue", "дома")
    date = format_date(match.get("date", ""))
    return f"{date}  {home_name} {result} {away_name}  [{place}]"


def summarize_form(team, events):
    goals_scored = sum(
        1 for e in events if e.get("type") == "goal" and e.get("team") == team
    )
    goals_conceded = sum(
        1 for e in events if e.get("type") == "goal" and e.get("team") != team
    )
    wins = sum(
        1
        for e in events
        if e.get("type") == "win"
        or (e.get("type") == "goal" and e.get("team") == team)
    )
    return f"{goals_scored} забито, {goals_conceded} пропущено"


def build_weekly_report(matches, events, teams):
    lines = []
    lines.append("=" * 60)
    lines.append("НЕДЕЛЬНЫЙ ОТЧЁТ")
    lines.append("=" * 60)
    for match in matches:
        lines.append(build_match_line(match))
    lines.append("-" * 60)
    lines.append("ФОРМА КОМАНД")
    lines.append("-" * 60)
    for team_name in teams:
        team_events = [
            e for e in events if e.get("team") == team_name
        ]
        summary = summarize_form(team_name, team_events)
        lines.append(f"{team_name}: {summary}")
    lines.append("=" * 60)
    return "\n".join(lines)


def print_weekly_report(matches, events, teams):
    report = build_weekly_report(matches, events, teams)
    print(report)


if __name__ == "__main__":
    sample_matches = [
        {
            "date": "2024-05-25",
            "home": {"name": "Команда А"},
            "away": {"name": "Команда Б"},
            "home_score": 2,
            "away_score": 1,
            "venue": "дома",
        },
        {
            "date": "2024-05-26",
            "home": {"name": "Команда В"},
            "away": {"name": "Команда Г"},
            "home_score": 0,
            "away_score": 0,
            "venue": "вне",
        },
    ]
    sample_events = [
        {"type": "goal", "team": "Команда А", "detail": "Игрок 1"},
        {"type": "goal", "team": "Команда Б", "detail": "Игрок 2"},
        {"type": "goal", "team": "Команда А", "detail": "Игрок 3"},
        {"type": "goal", "team": "Команда В", "detail": "Игрок 4"},
    ]
    sample_teams = ["Команда А", "Команда Б", "Команда В", "Команда Г"]
    print_weekly_report(sample_matches, sample_events, sample_teams)
