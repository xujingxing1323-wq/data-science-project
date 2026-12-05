"""Reproduce the school-type resource indicators for Macao formal education."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

SNAPSHOT = (
    "https://raw.githubusercontent.com/aungminnkhant94/cisc7204-team05-macao-education/"
    "a6e1828c86734d4ab60e1acfc83b2af6e8b4dd5b/data/"
    "9.%20DSEDJ_school_types_2021_2025.csv"
)
OUTPUT = Path(__file__).resolve().parent
STAGES = ["Pre-primary", "Primary", "Secondary"]
COLORS = ["#006659", "#365d9d", "#a85023"]
FREE_PRIVATE = "free_private"


def plot(series, value, ylabel, title, filename, minimum=None, maximum=None):
    fig, ax = plt.subplots(figsize=(8.8, 4.8), layout="constrained")
    fig.set_facecolor("#f6faf7")
    ax.set_facecolor("#f6faf7")
    for stage, color in zip(STAGES, COLORS):
        rows = series.loc[series["stage"].eq(stage)].sort_values("school_year_start")
        ax.plot(rows["school_year_start"], rows[value], marker="o", lw=2.2,
                color=color, label=stage)
    ax.set(title=title, ylabel=ylabel, xlabel="Academic year", ylim=(minimum, maximum))
    ax.set_xticks(range(2021, 2026), [f"{year}/{(year + 1) % 100:02d}" for year in range(2021, 2026)])
    ax.grid(axis="y", alpha=.22)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="best", frameon=False)
    fig.savefig(OUTPUT / filename, dpi=160)
    plt.close(fig)


def main():
    panel = pd.read_csv(SNAPSHOT)
    keys = ["school_year_start", "stage", "school_type"]
    measures = ["students", "classes", "teacher_headcount"]
    if len(panel) != 60 or panel.duplicated(keys).any() or panel[measures].isna().any().any():
        raise ValueError("Expected 60 complete, unique year-stage-school type records.")
    groups = panel.groupby(keys[:2])
    if not groups.size().eq(4).all() or (panel[measures] < 0).any().any():
        raise ValueError("Expected four school types per group and non-negative counts.")
    shares = panel[measures].div(groups[measures].transform("sum"))
    hhi = (shares.pow(2)
           .groupby([panel[c] for c in keys[:2]]).sum().mul(10_000).reset_index())
    hhi.to_csv(OUTPUT / "school-type-hhi.csv", index=False)
    private = panel.loc[panel["school_type"].eq(FREE_PRIVATE)].copy()
    if not private["teacher_headcount"].gt(0).all():
        raise ValueError("Free-private pupil–teacher ratios require positive teacher headcounts.")
    private["pupils_per_teacher"] = private["students"] / private["teacher_headcount"]
    private[keys[:2] + ["pupils_per_teacher"]].to_csv(OUTPUT / "pupils-per-teacher.csv", index=False)
    plot(hhi, "students", "Pupil HHI (points, 0–10,000)",
         "Pupil concentration across four school types",
         "school-type-hhi.png", 2500, 10000)
    plot(private, "pupils_per_teacher", "Pupils per teacher",
         "Free-private schools: pupils per teacher by stage",
         "pupils-per-teacher.png", 0)
    print(hhi.loc[hhi["stage"].eq("Pre-primary")].to_string(index=False))


if __name__ == "__main__":
    main()
