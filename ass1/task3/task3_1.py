# Declaration of AI use
# I acknowledge the use of ChatGPT (https://chat.openai.com/) in preparing this code.
#
# Prompts:
# - “generate Python code to categorise wasted time and number of stops 
#    in a dataset using pandas.”
# - “Show me how to plot a series of 100% stacked horizontal bar chart with matplotlib 
#    grouped by travel mode and number of stops.”
# - “Explain how to normalise groupby counts row by row in pandas.”
#
# Use:
# I used the output to identify relevant pandas and matplotlib functions
# and refine plotting logic and aesthetics. I've modified the output for the
# analysed dataset and reviewed code to ensure correctness.

import pandas as pd
import matplotlib.pyplot as plt  

def task3_1():
    df = pd.read_csv("journey_to_work_vista_2023_2024.csv")
    
    # Grab columns needed for analysis
    columns_needed = ["main_journey_mode",
                      "journey_elapsed_time",
                      "journey_travel_time"]
    stop_cols = [col for col in df.columns if col.startswith("destpurp1_desc")]
    columns_needed += stop_cols
    df = df[columns_needed]
    
    # Calculate wasted time and categorize by labels
    df["wasted_time_category"] = pd.cut(df["journey_elapsed_time"] - df["journey_travel_time"],
                               bins=[-1, 0, 5, 10, 30, float("inf")],
                               labels=["0", "1-5", "5-10", "10-30", "30+"])
    
    # Calculate number of (intermediate) stops and categorize by labels
    intermediary_stops = df[stop_cols].notna().sum(axis=1) - 1
    df["stops_category"] = pd.cut(intermediary_stops, 
                                  bins=[-1, 0, 1, 2, float("inf")],
                                  labels=["0", "1", "2", "3+"])
    
    # Categorize main travel mode 
    mode_map = {
        "Train": "Public",
        "Tram": "Public",
        "Public Bus": "Public",
        "School Bus": "Public",
        "Vehicle Driver": "Private",
        "Vehicle Passenger": "Private",
        "Taxi / Rideshare": "Private",
        "Motorcycle": "Private",
        "Walking": "Active",
        "Bicycle": "Active",
        "Scooter": "Active",
        "eScooter": "Active"
        }
    df["journey_mode_category"] = df["main_journey_mode"].map(mode_map)
    
    
    
    # Create figure and subplots for three horizontal graphs
    fig, axes = plt.subplots(1, 3, figsize=(15, 5), sharey=True)
    
    # Set colors for different wasted time categories
    colors = {
        "30+": "#a00028",
        "10-30":"#b73f47",
        "5-10":"#cc6768",
        "1-5":"#df8c8a",
        "0":"#f0b2af"
        }
    
    # Loop over each subplot with corresponding journey_mode_category
    for ax, mode in zip(axes, ["Public", "Private", "Active"]):
        # Aggregate count for each `stops, wasted_time` combination and
        # turns `wasted_time_category` into columns, creating a 2-D matrix for plotting
        d = df[df["journey_mode_category"] == mode]
        tab = (d.groupby(["stops_category", "wasted_time_category"]).size().unstack(fill_value=0))
    
        # Normalize values row by row
        tab = tab.apply(lambda row: (row / row.sum()) * 100, axis=1).fillna(0)
    
        # Plot a 100% stacked bar chart on subplot with colors
        ax.set_xlim(0, 100)
        tab.plot(kind="barh", stacked=True, ax=ax,
                 color=[colors[c] for c in tab.columns], legend=False)
        ax.set_title(mode)
        ax.set_xlabel("Cumulative percentage")
        ax.set_ylabel("Number of intermediate stops")
    
        # Label section of bars with rough percentage if exceeding a % threshold
        threshold = 7
        for i in range(tab.shape[0]):
            cum = 0.0
            for j in range(tab.shape[1]):
                val = tab.iat[i, j]
                if val >= threshold:
                    ax.text(cum + val/2, i, f"{val:.0f}%", va="center", ha="center", fontsize=8.5, color="#101820")
                cum += val
    
    # Get handles and labels from one subplot and create overall legend
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, title="Wasted Minutes", ncol=5, loc="upper center", bbox_to_anchor=(0.5, 0))
    
    fig.suptitle("Distribution of Wasted Time in Journey to Work by Main Mode of Transport and Number of Intermediate Stops", y=1)
    fig.tight_layout()
    plt.savefig("task3_1.png", dpi=500, bbox_inches="tight")
    return
