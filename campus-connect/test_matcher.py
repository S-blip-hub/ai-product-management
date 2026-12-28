from matcher import SIZE, at_random, invent, match, score, shared


def test_everyone_is_placed_once():
    course = invent(120, seed=1)
    ids = [s["id"] for g in match(course) for s in g]
    assert sorted(ids) == list(range(120))


def test_every_group_can_meet():
    for seed in range(5):
        assert all(shared(g) for g in match(invent(120, seed), seed=seed))


def test_better_than_random_groups():
    course = invent(120, seed=2)
    assert sum(map(score, match(course))) > 2 * sum(map(score, at_random(course)))


def test_no_common_hour_scores_zero():
    group = [{"free": {i}, "goal": 2, "role": "solve", "zone": 0} for i in range(SIZE)]
    assert score(group) == 0


def test_too_few_students_gives_no_group():
    assert match(invent(SIZE - 1, seed=0)) == []
