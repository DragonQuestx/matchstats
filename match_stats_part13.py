# === Stage 13: История изменений ===
# Project: MatchStats
MATCH_HISTORY = []


def log_match_event(match_id, event, timestamp):
    """Добавляет запись об изменении матча в историю."""
    MATCH_HISTORY.append({
        "match_id": match_id,
        "event": event,
        "timestamp": timestamp,
    })


def get_match_history(match_id):
    """Возвращает список изменений для конкретного матча."""
    return [entry for entry in MATCH_HISTORY if entry["match_id"] == match_id]


def get_last_change(match_id):
    """Возвращает последнее изменение для матча или None."""
    history = get_match_history(match_id)
    return history[-1] if history else None


def add_goal(match_id, scorer, minute):
    """Фиксирует гол в истории изменений матча."""
    log_match_event(match_id, {"type": "goal", "scorer": scorer, "minute": minute},
                   datetime.now().isoformat())


def update_score(match_id, home_score, away_score):
    """Фиксирует изменение счёта в истории матча."""
    log_match_event(match_id, {"type": "score_update", "home": home_score, "away": away_score},
                   datetime.now().isoformat())


def set_result(match_id, status):
    """Фиксирует изменение статуса матча в истории."""
    log_match_event(match_id, {"type": "result", "status": status},
                   datetime.now().isoformat())


def get_change_events(match_id):
    """Возвращает список событий изменений с детализацией."""
    return get_match_history(match_id)
