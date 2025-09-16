"""
File: task2_1.py
Author: Yuzheng Li
Date: 5th of September 2025
Description: Task 2 Part 1 for COMP20008 Project 1

Declaration of AI Use:
I acknowledge the use of ChatGPT (https://chatgpt.com/) in the creation of this code.

Prompts:
 - "Using primarily pandas and matplotlib, how could I represent a dataset with x-axis groups, y-axis frequency (with proportions recognised)
    for a dataset that has a thousands in one category and less than ten in others? I am focused on analysing proportions."
 - "How do I modify the font size, colour and boldness (on a scale between normoal and bold) for the following code:"
 - "How can I create 100% stacked bar charts that only show proportion?"
 - "How do I display the actual counts of each individual category and the total counts on the graph columns?"
 - "How can I display the hidden column 'Unpaid Work from Family Business'? Pandas seems to automatically filter it out."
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

def task2_1():
    df = pd.read_csv("person_vista_2023_2024.csv", dtype=str)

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

    observed_emptypes = set(df["emptype"].unique())
    emptype_axis = sorted(observed_emptypes.union(expected_display))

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

    counts = (
        df.groupby(["sex", "emptype", "WFH_category"], observed=True)
          .size()
          .reset_index(name="count")
    )

    sex_axis = sorted(df["sex"].unique())
    full_idx = pd.MultiIndex.from_product([sex_axis, emptype_axis, labels],
                                          names=["sex", "emptype", "WFH_category"])

    counts = counts.set_index(["sex", "emptype", "WFH_category"]).reindex(full_idx, fill_value=0).reset_index()

    totals = counts.groupby(["sex", "emptype"])["count"].transform("sum").replace(0, np.nan)
    counts["proportion"] = (counts["count"] / totals).fillna(0)

    pivot = counts.pivot_table(index=["sex", "emptype"], columns="WFH_category", values="proportion", fill_value=0)
    pivot = pivot.reindex(columns=labels, fill_value=0).sort_index()

    total_counts = counts.groupby(["sex", "emptype"])["count"].sum().reindex(pivot.index, fill_value=0)

    fig, ax = plt.subplots(figsize=(12, 7))
    bars = pivot.plot(kind="bar", stacked=True, ax=ax)

    for i, (idx, row) in enumerate(pivot.iterrows()):
        bottom = 0
        for label in labels:
            height = row[label]
            if height > 0:
                count_val = int(counts[(counts["sex"] == idx[0]) & (counts["emptype"] == idx[1]) & (counts["WFH_category"] == label)]["count"])
                ax.text(i, bottom + height/2, str(count_val), ha="center", va="center", fontsize=8, fontweight="medium", color="black")
            bottom += height
        ax.text(i, 1.01, str(total_counts[idx]), ha="center", va="bottom", fontsize=10, fontweight="bold", color="black")

    ax.set_ylabel("Proportion")
    ax.set_xlabel("Sex, Employment Type")
    ax.set_title("Work from Home Frequency by Gender and Employment Type")
    ax.set_xticklabels([f"{sex}\n{emptype}" for sex, emptype in pivot.index], rotation=45, ha="right")

    handles, labels_ = ax.get_legend_handles_labels()
    by_label = dict(zip(labels_, handles))
    ax.legend(by_label.values(), by_label.keys(), title="WFH Category", bbox_to_anchor=(1.02, 1), loc="upper left")

    plt.tight_layout()
    plt.savefig("task2_1.png")
    plt.close()

    return
