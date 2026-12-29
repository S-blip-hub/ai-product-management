"""A/B test: should a mobile game put its first gate at level 30 or level 40?

Public Cookie Cats data: 90,189 players split at random between the two versions.
The main measure, chosen before looking at the result, is 7-day retention.
"""
import json, sys
import numpy as np, pandas as pd
from scipy import stats
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import confint_proportions_2indep, proportion_effectsize, proportions_ztest

URL = "https://raw.githubusercontent.com/ryanschaub/Mobile-Games-A-B-Testing-with-Cookie-Cats/master/cookie_cats.csv"


def compare(d, column):
    """Gate 40 minus gate 30: difference, 95% interval and two-sided p-value."""
    a, b = d[d.version == "gate_30"][column], d[d.version == "gate_40"][column]
    p = proportions_ztest([b.sum(), a.sum()], [len(b), len(a)])[1]
    low, high = confint_proportions_2indep(b.sum(), len(b), a.sum(), len(a), method="newcomb")
    return dict(gate_30=a.mean(), gate_40=b.mean(), difference=b.mean() - a.mean(), low=low, high=high, p=p)


def bootstrap(d, column, runs=5000, seed=0):
    """Share of resamples in which gate 30 keeps more players."""
    rng = np.random.default_rng(seed)
    a, b = (d[d.version == v][column] for v in ("gate_30", "gate_40"))
    diff = rng.binomial(len(b), b.mean(), runs) / len(b) - rng.binomial(len(a), a.mean(), runs) / len(a)
    return float((diff < 0).mean())


def main(source=URL):
    d = pd.read_csv(source)
    assert d.userid.is_unique
    n = d.version.value_counts()
    out = {"players": len(d), "gate_30": int(n["gate_30"]), "gate_40": int(n["gate_40"]),
           "split_check_p": float(stats.chisquare(n.values).pvalue)}
    for c in ("retention_1", "retention_7"):
        out[c] = {k: float(v) for k, v in compare(d, c).items()}
    out["adjusted_p"] = [float(x) for x in multipletests([out[c]["p"] for c in ("retention_1", "retention_7")], method="holm")[1]]
    out["gate_30_better_day_7"] = bootstrap(d, "retention_7")
    clean = d[d.sum_gamerounds < d.sum_gamerounds.max()]                      # one player logged 49,854 rounds
    out["rounds_mann_whitney_p"] = float(stats.mannwhitneyu(*(clean[clean.version == v].sum_gamerounds for v in ("gate_30", "gate_40"))).pvalue)
    base = out["retention_7"]["gate_30"]
    size = NormalIndPower().solve_power(proportion_effectsize(base, base - 0.01), power=0.8, alpha=0.05)
    out["players_per_version_to_see_1_point"] = int(np.ceil(size))
    return out


if __name__ == "__main__":
    r = main(*sys.argv[1:2]); print(json.dumps(r, indent=2)); json.dump(r, open("result.json", "w"), indent=2)
