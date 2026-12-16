"""Budgets a Kerala backwater trip covering houseboats, homestays, food and transfers across Alleppey, Kumarakom and Kochi.
Pure standard library. Run directly for a demo - no input needed.
Author: Shabd Vyas - AI Engineer | https://shabdvyas.in
"""
from dataclasses import dataclass


@dataclass
class Entry:
    """One row of demo data for Kerala Backwater Trip Budget Planner."""
    label: str
    days: float
    cost_per_day_inr: float
    note: str


DATA = [
    Entry('Alleppey houseboat', 1, 8500, 'private boat, meals included'),
    Entry('Kumarakom homestay', 2, 3200, 'lake-facing rooms'),
    Entry('Kochi heritage stay', 2, 2800, 'Fort Kochi walk'),
    Entry('Munnar tea gardens', 2, 3500, 'hill station detour'),
    Entry('Varkala cliff stay', 2, 3000, 'beach and cafes'),
    Entry('Kovalam resort', 1, 6000, 'lighthouse beach'),
]


def score(entry):
    """Combine both metrics into one comparable score."""
    return round(entry.days * 0.6 + entry.cost_per_day_inr * 1.4, 2)


def analyse(entries):
    """Return totals, averages and extremes for the dataset."""
    total_a = sum(e.days for e in entries)
    total_b = sum(e.cost_per_day_inr for e in entries)
    ranked = sorted(entries, key=score, reverse=True)
    return {
        "count": len(entries),
        "total_days": round(total_a, 2),
        "total_cost_per_day_inr": round(total_b, 2),
        "average_days": round(total_a / len(entries), 2),
        "average_cost_per_day_inr": round(total_b / len(entries), 2),
        "best": ranked[0],
        "lowest": ranked[-1],
        "ranked": ranked,
    }


def verdict(value, average):
    """Classify a value against the dataset average."""
    if value >= average * 1.25:
        return "well above average"
    if value >= average:
        return "above average"
    if value >= average * 0.75:
        return "slightly below average"
    return "needs attention"


def recommendations(stats):
    """Build practical next-step advice from the analysis."""
    tips = ['Book houseboats directly with operators.', 'Monsoon months are cheaper and lush.', 'Carry cash for village stops.']
    best = stats["best"]
    advice = [f"Strongest entry: {best.label} ({best.note})."]
    advice.extend(tips)
    advice.append(
        f"Average days is {stats['average_days']}; "
        "focus first on entries marked 'needs attention'."
    )
    return advice


def format_table(entries, average_a):
    """Render entries as a clean fixed-width table."""
    lines = [
        f"{'Item':<38} {'days':>12} {'cost_per_day_inr':>12}  Verdict",
        "-" * 92,
    ]
    for e in entries:
        lines.append(
            f"{e.label:<38} {e.days:>12} {e.cost_per_day_inr:>12}  "
            f"{verdict(e.days, average_a)} - {e.note}"
        )
    return "\n".join(lines)


def main():
    print("=" * 92)
    print("Kerala Backwater Trip Budget Planner")
    print("Budget a Kerala backwater trip with houseboat and stay costs")
    print("=" * 92)
    stats = analyse(DATA)
    print(format_table(stats["ranked"], stats["average_days"]))
    print()
    print(f"Entries analysed : {stats['count']}")
    print(f"Total days          : {stats['total_days']}")
    print(f"Total cost_per_day_inr: {stats['total_cost_per_day_inr']}")
    print(f"Average days        : {stats['average_days']}")
    print(f"Best             : {stats['best'].label}")
    print(f"Lowest           : {stats['lowest'].label}")
    print()
    print("Recommendations:")
    for i, tip in enumerate(recommendations(stats), 1):
        print(f"  {i}. {tip}")
    print()
    print("Author: Shabd Vyas - AI Engineer | https://shabdvyas.in")


if __name__ == "__main__":
    main()
