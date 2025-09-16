"""
File: task2_2.py
Author: Yuzheng Li
Date: 5th of September 2025
Description: Task 2 Part 2 for COMP20008 Project 1

Declaration of AI Use:
I acknowledge the use of ChatGPT (https://chatgpt.com/) in the creation of this code.

Prompts:
 - "Using primarily pandas and matplotlib, how could I represent a dataset with multiple x-axis sub-groups, y-axis average number of trips per category"
 - "Would a stacked bar chart or a grouped bar chart be better for this task?"
 - "How do I display the actual counts of each individual category and the total counts on the graph columns?"
 - "Is it relevant to display the hidden column 'Unpaid Work from Family Business'? The task specification doesn't mention it
    this time and Pandas seems to automatically filter it out."
 - "Debug my code, consider edge cases:"

Usage:
I used the outputs to guide my graph and function design process, particularly in helping
me discover useful functions and learn about certain function parameters. I have also used the tool to help
debug and identify edge cases that my code would not have handled. I have modified and adapted my code based on suggestions
for the project and reviewed it to ensure correctness.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def task2_2():
    """
    Produce task2_2.png showing the relationship between WFH frequency and average trip frequency
    across sex and employment type, with average values annotated above each bar.
    """

    person_file = "person_vista_2023_2024.csv"
    df = pd.read_csv(person_file, dtype=str)

    def norm(series):
        return (
            series.astype(str)
                  .str.strip()
                  .str.replace(r"\s+", " ", regex=True)
                  .str.lower()
        )

    wfh_cols = ["wfhmon","wfhtue","wfhwed","wfhthu","wfhfri","wfhsat","wfhsun"]

    expected_emptype_lower = [
        "paid employee",
        "self-employed",
        "employer",
        "work in family business",
        "unpaid work in family business"
    ]
    expected_display = [s.title() for s in expected_emptype_lower]

    if "emptype" in df.columns:
        emptype_norm = norm(df["emptype"])
        is_not_in_work_force = emptype_norm.str.fullmatch(r"not in (work force|force work)")
        df = df[~is_not_in_work_force].copy()
        df["emptype"] = emptype_norm.str.title()
    else:
        df["emptype"] = "Unknown"

    if "sex" in df.columns:
        sex_norm = norm(df["sex"]).replace({"m": "male", "f": "female"})
        df["sex"] = sex_norm.str.title()
    else:
        df["sex"] = "Unknown"

    yes_set = {"yes", "y", "1", "true", "t"}
    for c in wfh_cols:
        if c in df.columns:
            col_norm = norm(df[c])
            df[c] = col_norm.apply(lambda v: 1 if v in yes_set else 0).astype(int)
        else:
            df[c] = 0

    df["total_wfh"] = df[wfh_cols].astype(int).sum(axis=1).clip(0, 7).astype(int)

    labels = ["Never", "Occasional", "Frequent", "Always"]
    df["WFH_category"] = pd.cut(
        df["total_wfh"],
        bins=[-0.5, 0.5, 2.5, 5.5, 7.5],
        labels=labels,
        include_lowest=True
    )

    df = df.dropna(subset=["sex", "emptype", "WFH_category"])

    trips_file = "trips_vista_2023_2024.csv"
    trips_df = pd.read_csv(trips_file, dtype=str)

    trip_counts = trips_df.groupby("persid").size().reset_index(name="total_trips")

    merged_df = df.merge(trip_counts, on="persid", how="left")
    merged_df["total_trips"] = merged_df["total_trips"].fillna(0).astype(int)

    grouped = merged_df.groupby(["sex", "emptype", "WFH_category"], observed=True)["total_trips"].mean().reset_index()

    pivot = grouped.pivot_table(index=["sex", "emptype"], columns="WFH_category", values="total_trips", fill_value=0)
    pivot = pivot.reindex(columns=labels, fill_value=0).sort_index()

    fig, ax = plt.subplots(figsize=(12, 7))

    x = np.arange(pivot.shape[0])
    bottoms = np.zeros(pivot.shape[0])

    for label in labels:
        bars = ax.bar(x, pivot[label], bottom=bottoms, label=label)
        for rect, val in zip(bars, pivot[label]):
            if val > 0:
                ax.text(rect.get_x() + rect.get_width()/2,
                        rect.get_y() + rect.get_height()/2,
                        f"{val:.1f}", ha="center", va="center", fontsize=10, color="white", fontweight="semibold")
        bottoms += pivot[label].values

    ax.set_xticks(x)
    ax.set_xticklabels([f"{sex}\n{emptype}" for sex, emptype in pivot.index], rotation=45, ha="right")

    ax.set_ylabel("Average Number of Trips")
    ax.set_xlabel("Sex, Employment Type")
    ax.set_title("Average Trips per Person by WFH Frequency, Sex, and Employment Type (Stacked)")
    ax.legend(title="WFH Category", bbox_to_anchor=(1.02, 1), loc="upper left")

    plt.tight_layout()
    plt.savefig("task2_2.png")
    plt.close()

if __name__ == "__main__":
    task2_2()
