# Declaration of AI use
# I acknowledge the use of ChatGPT (https://chat.openai.com/) in preparing this code.
#
# Prompts:
# - "Options to export JSON from multivalued pandas DataFrame in a clear and reusable format?"
#
# Use:
# I used ChatGPT for guidance on JSON export formatting and minor plotting improvements.
# I modified the output to fit the analysed dataset.

import pandas as pd
import matplotlib.pyplot as plt

def task3_2():
    df = pd.read_csv("journey_to_work_vista_2023_2024.csv")

    # Categorize journey distances
    df["distance_category"] = pd.cut(df["journey_distance"],
                                     bins=[0, 10, 20, 40, float("inf")],
                                     labels=["0-10", "10-20", "20-40", "40+"])

    # Calculate wasted time and categorize by labels
    df["wasted_time_category"] = pd.cut(df["journey_elapsed_time"] - df["journey_travel_time"],
                                        bins=[-1, 0, 5, 10, 30, float("inf")],
                                        labels=["0", "1-5", "5-10", "10-30", "30+"])

    # Grab the columns needed for analysis 
    df = df[["distance_category", "wasted_time_category"]]
    df = df.groupby(["distance_category", "wasted_time_category"]).size().unstack()

    # Normalize values row by row
    df_percent = df.apply(lambda row: (row / row.sum()) * 100, axis=1).fillna(0)


    ### Export JSON file of Wasted time by Travel Distance Categories ###
    # Align indexes of two DataFrame and concatenate
    df_percent = df_percent.reindex_like(df)
    out = pd.concat({'freq': df, 'percent': df_percent.round(2)}, axis=1)

    # Saves multivalued-columned DataFrame in index-oriented format for easy re-loading
    out.to_json("task3_2.json", orient="index")


    ### PLOT visualization of Wasted time by Travel Distance Categories ###
    # Set color gradient
    colors = {"30+": "#a00028", 
    "10-30":"#b73f47",
    "5-10":"#cc6768",
    "1-5":"#df8c8a",
    "0":"#f0b2af"}

    # Plot 100% stacked bar chart with attributes
    ax = df_percent.plot(kind="barh", stacked=True, color=[colors[c] for c in df_percent.columns], figsize=(10,6))
    ax.set_xlim(0, 100)
    ax.set_ylabel("Distance (km)")
    ax.set_xlabel("Percentage of journeys")
    ax.legend(title="Wasted Minutes", loc= "upper left", bbox_to_anchor=(1, 1))

    # Label sections of bars with rough percentage if at least exceeding a % threshold
    threshold = 6
    for i in range(df_percent.shape[0]):
        cum = 0.0
        for j in range(df_percent.shape[1]):
            val = df_percent.iat[i, j]
            if val >= threshold:
                ax.text(cum + val/2, i, f"{val:.0f}%", va="center", ha="center", color="#101820")
            cum += val

    # Save graph as figure
    fig = ax.get_figure()
    fig.suptitle("Distribution of Wasted Time in Journey to Work by Travel Distance Categories")
    fig.tight_layout()
    fig.savefig("task3_2.png", dpi=300, bbox_inches="tight")

    return 0
