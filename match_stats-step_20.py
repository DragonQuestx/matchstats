# === Stage 20: Текстовая гистограмма ===
# Project: MatchStats
from collections import Counter


def render_goals_histogram(matches, width=40):
    counts = Counter()
    for match in matches:
        counts[match["score"]] += 1

    if not counts:
        return ""

    total = sum(counts.values())
    max_count = max(counts.values())
    min_score = min(counts)
    max_score = max(counts)

    blocks = []
    for score in range(min_score, max_score + 1):
        count = counts.get(score, 0)
        if count == 0:
            blocks.append(" ")
            continue

        full = count // width
        remainder = count % width
        length = full * width + min(remainder, width)

        bar = "#" * length
        label = " {:>2}: {}".format(score, bar)
        blocks.append(label)

    legend = " {:>2}: {} ({} матчей)".format(
        max_score, "#" * width, counts[max_score]
    )
    blocks.append(legend)

    return "\n".join(blocks)


def format_goals_distribution(matches):
    lines = ["Распределение счёта:", ""]
    distribution = render_goals_histogram(matches)
    if distribution:
        lines.append(distribution)
    return "\n".join(lines)
