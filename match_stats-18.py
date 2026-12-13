# === Stage 18: Топ записей ===
# Project: MatchStats
from collections import Counter


def top_n_by_indicator(matches, key, n):
    """Return the n matches with the highest value of key(match).

    Each match is a dict with at least the fields:
        date, opponent, score, venue
        plus a numeric field named by `key` (e.g. 'goals_for').

    Comparison is done on the float value of key(match). When n >= len(matches)
    all matches are returned in descending order. The result is a new list, so
    the input is never mutated.
    """
    if n < 0:
        raise ValueError("n must be non-negative")

    scored = []
    for match in matches:
        value = float(match[key])
        scored.append((value, match))

    scored.sort(key=lambda pair: pair[0], reverse=True)

    if n >= len(scored):
        return [pair[1] for pair in scored]

    return [pair[1] for pair in scored[:n]]


def top_n_by_indicator_counts(matches, key, n):
    """Return a Counter of the top-n key values.

    Counts the occurrences of each value produced by key(match) among the
    matches, then keeps only the n most common values. This is handy for a
    summary like "top 5 scores by total goals".
    """
    if n < 0:
        raise ValueError("n must be non-negative")

    values = [float(match[key]) for match in matches]
    return Counter(values).most_common(n)


def top_n_by_indicator_indexed(matches, key, n):
    """Like top_n_by_indicator, but returns (index, value) pairs.

    Useful when callers need the position in the original list alongside the
    ranked value, e.g. for building a leaderboard with original row numbers.
    """
    if n < 0:
        raise ValueError("n must be non-negative")

    scored = [(index, float(match[key])) for index, match in enumerate(matches)]
    scored.sort(key=lambda pair: pair[1], reverse=True)

    if n >= len(scored):
        return [(pair[0], pair[1]) for pair in scored]

    return [(pair[0], pair[1]) for pair in scored[:n]]


if __name__ == "__main__":
    matches = [
        {"date": "2024-01-05", "opponent": "FC A", "score": "2-1", "venue": "home", "goals_for": 2},
        {"date": "2024-01-12", "opponent": "FC B", "score": "3-0", "venue": "away", "goals_for": 3},
        {"date": "2024-01-19", "opponent": "FC C", "score": "1-1", "venue": "home", "goals_for": 1},
        {"date": "2024-01-26", "opponent": "FC D", "score": "4-2", "venue": "away", "goals_for": 4},
    ]

    top3 = top_n_by_indicator(matches, "goals_for", 3)
    for match in top3:
        print(match["date"], match["opponent"], "goals_for =", match["goals_for"])

    summary = top_n_by_indicator_counts(matches, "goals_for", 2)
    for value, count in summary:
        print("goals_for =", value, "count =", count)

    ranked = top_n_by_indicator_indexed(matches, "goals_for", 2)
    for index, value in ranked:
        print("ranked index =", index, "value =", value)
