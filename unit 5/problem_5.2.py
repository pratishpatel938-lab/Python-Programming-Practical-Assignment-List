# Pratish patel (RU-25-11002)
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Create reproducible dataset of 24 students across 5 subjects
rng = np.random.default_rng(2026)
subjects = ["Math", "Physics", "Chemistry", "Computer Sci", "English"]
student_names = [f"Student_{i:02d}" for i in range(1, 25)]

base_means = [76, 72, 70, 82, 78]
data = {
    subj: np.clip(np.round(rng.normal(mu, 14, size=24)), 25, 100).astype(int)
    for subj, mu in zip(subjects, base_means)
}

df = pd.DataFrame(data, index=student_names)
df.index.name = "Student"

# 2. Compute total scores, percentages, and letter grades
df["Total_Score"] = df[subjects].sum(axis=1)
df["Percentage"] = (df["Total_Score"] / (len(subjects) * 100)) * 100


def assign_grade(pct: float) -> str:
    if pct >= 90:
        return "A"
    if pct >= 80:
        return "B"
    if pct >= 70:
        return "C"
    if pct >= 60:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(assign_grade)

subject_means = df[subjects].mean().sort_values(ascending=False)
grade_order = ["A", "B", "C", "D", "F"]
grade_counts = df["Grade"].value_counts().reindex(grade_order, fill_value=0)
grade_counts_nonzero = grade_counts[grade_counts > 0]

plt.style.use("seaborn-v0_8-whitegrid")

# (a) Bar Chart: Subject averages with value labels & legend
fig, ax = plt.subplots(figsize=(9, 5.2))
colors_bar = ["#1f4e78", "#2e75b6", "#5b9bd5", "#2a9d8f", "#e9c46a"]
bars = ax.bar(
    subject_means.index,
    subject_means.values,
    color=colors_bar[: len(subject_means)],
    edgecolor="#1f2937",
    linewidth=0.8,
    width=0.6,
    label="Subject Mean Score",
)
overall_avg = df[subjects].values.mean()
ax.axhline(
    overall_avg,
    color="#c0392b",
    linestyle="--",
    linewidth=1.5,
    label=f"Overall Mean ({overall_avg:.1f})",
)
for bar, val in zip(bars, subject_means.values):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        val + 1.5,
        f"{val:.1f}",
        ha="center",
        va="bottom",
        fontsize=10,
        fontweight="bold",
    )
ax.set_title("Average Marks per Subject (n = 24 Students)", fontsize=13, fontweight="bold", pad=12)
ax.set_xlabel("Subject", fontsize=11)
ax.set_ylabel("Average Score (out of 100)", fontsize=11)
ax.set_ylim(0, 105)
ax.grid(axis="y", linestyle=":", alpha=0.7)
ax.set_axisbelow(True)
ax.legend(loc="lower right", frameon=True, facecolor="white")
plt.tight_layout()
plt.savefig("subject_averages_bar.png", dpi=300)
plt.close()

# (b) Pie Chart: Grade distribution with exploded top slice
fig, ax = plt.subplots(figsize=(8, 5.5))
palette_map = {"A": "#2a9d8f", "B": "#3b82f6", "C": "#f59e0b", "D": "#f97316", "F": "#ef4444"}
pie_colors = [palette_map[g] for g in grade_counts_nonzero.index]
top_idx = int(np.argmax(grade_counts_nonzero.values))
explode = [0.10 if i == top_idx else 0.02 for i in range(len(grade_counts_nonzero))]

wedges, _, autotexts = ax.pie(
    grade_counts_nonzero.values,
    labels=[f"Grade {g} (n={c})" for g, c in grade_counts_nonzero.items()],
    explode=explode,
    autopct="%1.1f%%",
    startangle=140,
    colors=pie_colors,
    shadow=True,
    wedgeprops={"edgecolor": "white", "linewidth": 1.2},
)
for at in autotexts:
    at.set_color("white")
    at.set_fontweight("bold")
ax.set_title("Student Grade Distribution (Exploded Top Grade)", fontsize=13, fontweight="bold", pad=14)
ax.legend(
    wedges,
    [f"Grade {g}" for g in grade_counts_nonzero.index],
    title="Grades",
    loc="center left",
    bbox_to_anchor=(1.02, 0.5),
    frameon=True,
)
plt.tight_layout()
plt.savefig("grade_distribution_pie.png", dpi=300, bbox_inches="tight")
plt.close()

# (c) Histogram: Distribution of overall percentages
fig, ax = plt.subplots(figsize=(9, 5.2))
pct = df["Percentage"]
bins = np.arange(45, 105, 5)
ax.hist(pct, bins=bins, color="#3b82f6", edgecolor="#1e3a8a", linewidth=0.9, alpha=0.85, label="Student Count")
ax.axvline(pct.mean(), color="#dc2626", linestyle="--", linewidth=1.8, label=f"Mean ({pct.mean():.1f}%)")
ax.axvline(pct.median(), color="#059669", linestyle="-.", linewidth=1.8, label=f"Median ({pct.median():.1f}%)")
ax.set_title("Distribution of Overall Student Percentages", fontsize=13, fontweight="bold", pad=12)
ax.set_xlabel("Overall Percentage (%)", fontsize=11)
ax.set_ylabel("Number of Students", fontsize=11)
ax.set_xticks(bins)
ax.grid(True, linestyle=":", alpha=0.7)
ax.set_axisbelow(True)
ax.legend(loc="upper left", frameon=True, facecolor="white")
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()