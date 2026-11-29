# === Stage 12: Статусы записей ===
# Project: MatchStats
MATCH_STATUSES = (
    "not_played",
    "scheduled",
    "in_progress",
    "finished",
    "cancelled",
    "abandoned",
)

STATUS_ORDER = {
    "not_played": 0,
    "scheduled": 1,
    "in_progress": 2,
    "finished": 3,
    "cancelled": 4,
    "abandoned": 5,
}

TRANSITIONS = {
    "not_played": {"scheduled", "cancelled"},
    "scheduled": {"not_played", "in_progress", "cancelled"},
    "in_progress": {"finished", "abandoned", "cancelled"},
    "finished": set(),
    "cancelled": set(),
    "abandoned": {"cancelled"},
}


def normalize_status(status):
    return status if status in MATCH_STATUSES else "not_played"


def is_terminal(status):
    return status in ("finished", "cancelled", "abandoned")


def can_transition(from_status, to_status):
    return from_status in TRANSITIONS and to_status in TRANSITIONS[from_status]


def transition(from_status, to_status):
    from_status = normalize_status(from_status)
    to_status = normalize_status(to_status)
    if from_status == to_status:
        return from_status
    if not can_transition(from_status, to_status):
        raise ValueError(
            f"Нельзя перейти из статуса {from_status!r} в статус {to_status!r}"
        )
    return to_status


def status_rank(status):
    return STATUS_ORDER.get(normalize_status(status), len(STATUS_ORDER))


def progress_ratio(from_status, to_status):
    return (status_rank(to_status) - status_rank(from_status)) / (
        status_rank("finished") - status_rank("not_played")
    )
