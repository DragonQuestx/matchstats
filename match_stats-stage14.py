# === Stage 14: Просмотр истории ===
# Project: MatchStats
def format_match(match):
    if not match:
        return "—"
    date = match.get("date", "")
    home = match.get("home", "")
    away = match.get("away", "")
    home_score = match.get("home_score", "")
    away_score = match.get("away_score", "")
    venue = match.get("venue", "")
    result = f"{home_score}:{away_score}"
    line = f"{date} {home} {result} {away}"
    if venue:
        line += f" [{venue}]"
    return line


def format_match_history(matches):
    if not matches:
        return "История пуста."
    lines = []
    for m in matches:
        lines.append(format_match(m))
    return "\n".join(lines)
