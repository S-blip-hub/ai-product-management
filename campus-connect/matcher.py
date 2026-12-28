"""The study-group matcher from the Campus Connect PRD, tried on invented students.   python matcher.py

Hard rules: same course, and one two-hour slot that everyone in the group has free.
Preferences, scored: close goals, a mix of people who explain and people who solve, same side of the campus.
"""
import random
from itertools import combinations

SLOTS, SIZE = 28, 4                              # seven days, four evening and weekend slots a day


def invent(n, seed):
    r = random.Random(seed)
    out = []
    for i in range(n):
        habits = [r.randrange(4) for _ in range(2)]                      # people are free at similar times each day
        free = {d * 4 + s for d in range(7) for s in range(4) if r.random() < (0.45 if s in habits else 0.08)}
        out.append({"id": i, "free": free, "goal": r.choice([1, 2, 2, 3]), "role": r.choice(["explain", "solve", "quiet"]), "zone": r.randrange(3)})
    return out


def shared(group):
    return set.intersection(*(s["free"] for s in group))


def score(group):
    """0 if the group cannot meet; otherwise 1 to 10."""
    if not shared(group):
        return 0
    goals, roles, zones = [s["goal"] for s in group], {s["role"] for s in group}, {s["zone"] for s in group}
    return 1 + 4 * (2 - (max(goals) - min(goals))) / 2 + 3 * ("explain" in roles and len(roles) > 1) + 2 * (len(zones) == 1)


def match(students, passes=4000, seed=0):
    """Start with the hardest to place, build each group greedily, then swap members while that helps."""
    left, groups = sorted(students, key=lambda s: len(s["free"])), []
    while len(left) >= SIZE:
        group = [left.pop(0)]
        while len(group) < SIZE:
            best = max(left, key=lambda s: (score(group + [s]), len(shared(group + [s]))))
            group.append(best); left.remove(best)
        groups.append(group)
    r = random.Random(seed)
    for _ in range(passes if len(groups) > 1 else 0):
        a, b = r.sample(range(len(groups)), 2)
        i, j = r.randrange(SIZE), r.randrange(SIZE)
        before = score(groups[a]) + score(groups[b])
        groups[a][i], groups[b][j] = groups[b][j], groups[a][i]
        if score(groups[a]) + score(groups[b]) < before:
            groups[a][i], groups[b][j] = groups[b][j], groups[a][i]
    return groups


def at_random(students, seed=0):
    s = students[:]; random.Random(seed).shuffle(s)
    return [s[i:i + SIZE] for i in range(0, len(s) - SIZE + 1, SIZE)]


if __name__ == "__main__":
    rows = {"At random": [], "Matcher": []}
    for seed in range(20):
        course = invent(120, seed)
        for name, groups in (("At random", at_random(course, seed)), ("Matcher", match(course, seed=seed))):
            can = [g for g in groups if shared(g)]
            rows[name].append((len(can) / len(groups), sum(max(s["goal"] for s in g) - min(s["goal"] for s in g) <= 1 for g in groups) / len(groups),
                               sum(any(s["role"] == "explain" for s in g) for g in groups) / len(groups)))
    print("20 invented courses of 120 students, groups of four\n")
    print(f"{'':12}{'can meet':>10}{'close goals':>13}{'has an explainer':>18}")
    for name, r in rows.items():
        print(f"{name:12}" + "".join(f"{100 * sum(x[k] for x in r) / len(r):>{w}.0f}%" for k, w in ((0, 9), (1, 12), (2, 17))))
