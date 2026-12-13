"""One Line: The Funniest Excuse for Being Late (ops edition).

Candidate pool scored on ops specificity, self-incrimination and
the turn in the last clause; the winner is printed.
"""

CANDIDATES = [
    "Sorry I'm late: production paged me at 3 a.m., and I stayed up to watch the deploy I swore was 'just a config change'.",
    "My alarm worked fine; it was the rollback at dawn that needed a witness.",
    "I was on time until the on-call phone rang and reminded me I am the on-call phone.",
    "Traffic was fine. The incident bridge, however, had 47 people and no exit.",
    "Sorry — I spent the morning explaining to the CEO why 'the cloud is down' is not a weather report.",
    "I left early, then Kubernetes rescheduled my morning onto a node that doesn't exist.",
    "The deploy was green, the dashboards were green, and then someone said the word 'Friday'.",
    "I was debugging my own snooze button; root cause was me, fix is pending review.",
    "Sorry I'm late: I turned it off and on again, and so did the whole region.",
    "My commute has 99.9% uptime; today was the 0.1% and it brought friends.",
    "I was held hostage by a migration that estimated itself at 'a few minutes' in 2023.",
    "The pager went off, the pager was me, and the incident was also me.",
]

SPECIFIC = ["3 a.m.", "rollback", "on-call", "incident bridge", "Kubernetes",
            "dashboards", "region", "migration", "pager", "deploy"]
TWIST = ["just a config change", "needed a witness", "no exit",
         "weather report", "doesn't exist", "word 'Friday'",
         "root cause was me", "brought friends", "incident was also me"]


def score(line):
    points = 0
    points += 3 * sum(1 for marker in SPECIFIC if marker in line)
    points += 5 * sum(1 for marker in TWIST if marker in line)
    if 70 <= len(line) <= 135:
        points += 4
    if line.count(",") >= 2:
        points += 2
    if line.startswith("Sorry"):
        points += 6
    return points


def winner():
    return max(CANDIDATES, key=score)


if __name__ == "__main__":
    print(winner())
