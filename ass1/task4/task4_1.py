"""
File: task4_1.py
Author: Garv Shah
Date: 3rd of September 2025
Description: Task 4 Part 1 for COMP20008 Project 1

Declaration of AI Use:
I acknowledge the use of ChatGPT (https://chatgpt.com/) in the creation of this code.

Prompts:
 - "Using Python, generate code to categorise travel times into groups of 0-15, 15-30, 30-60 and 60+
   in a CSV dataset using pandas."
 - "How can I create 100% stacked bar charts using Seaborn, grouped by home suburb region (inner,
   middle, outer, and other)?"
 - "How can I add percentage labels to my 100% stacked bar charts inside the bars themselves?"
 - "ax.annotate set horizontal text wrap length"

Usage:
I used the code output to help identify the relevant Pandas and Seaborn functions and explore
methods to categorise and visualise the data. I've modified and adapted the output for the project
and reviewed the code to ensure correctness.
"""

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from textwrap import fill
import matplotlib.colors as mcolors
import colorsys

sns.set_theme(style="whitegrid", context="talk")

# Category orders and bins
TT_LABELS = ['0-15', '15-30', '30-60', '60+']
TT_BINS = [-np.inf, 15, 30, 60, np.inf]
REGION_ORDER = ['Inner', 'Middle', 'Outer', 'Other']


def darken(color, factor=0.55):
    """Darkens colour for the labels, factor in (0,1) where lower is darker."""
    r, g, b, a = mcolors.to_rgba(color)
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    l = max(0.0, l * factor)
    r2, g2, b2 = colorsys.hls_to_rgb(h, l, s)
    return r2, g2, b2, a


def map_subregion(val):
    """Maps homesubregion_ASGS strings into suburb region buckets."""
    if pd.isna(val):
        return 'Other'
    s = str(val)
    if 'Inner' in s:
        return 'Inner'
    if 'Middle' in s:
        return 'Middle'
    if 'Outer' in s:
        return 'Outer'
    if 'Other' in s:
        return 'Other'
    return 'Other'


def prepare_pct_table(csv_path):
    """
    Loads CSV, filters to weekday, bins travel times, and computes population weighted shares
    using `journey_weight`.
    """
    df = pd.read_csv(csv_path)

    # Filter to weekday rows, parse numeric travel times (minutes), and map regions
    wk = df[df['dayType'].astype(str).str.strip().str.lower() == 'weekday'].copy()
    wk['journey_travel_time'] = pd.to_numeric(wk['journey_travel_time'])
    wk['journey_weight'] = pd.to_numeric(wk['journey_weight'])
    wk['home_region'] = wk['homesubregion_ASGS'].apply(map_subregion)

    # Bin travel times
    wk['tt_bin'] = pd.cut(wk['journey_travel_time'], bins=TT_BINS, labels=TT_LABELS)

    # Weighted sums by region and bin
    weighted = (
        wk.groupby(['home_region', 'tt_bin'], observed=True)['journey_weight']
        .sum()
        .unstack()
        .reindex(index=REGION_ORDER, columns=TT_LABELS)
    )
    
    # Convert to percentages for 100% stacked bar chart
    pct = weighted.div(weighted.sum(axis=1), axis=0) * 100
    return pct


def plot_100_stacked(pct_df, title, filename):
    """Plots a 100% stacked bar chart using seaborn."""
    
    colours = sns.color_palette("Set2", n_colors=pct_df.shape[1])

    ax = pct_df.plot(
        kind='bar',
        stacked=True,
        color=colours,
        figsize=(11, 6.5),
        width=0.8,
        edgecolor='white',
        linewidth=0.6
    )

    # Add percentage labels for segments >= 4%
    for container in ax.containers:
        labels = []
        label_colors = []
        for rect in container:
            h = rect.get_height()
            labels.append(f"{h:.0f}%" if h >= 4 else "")
            label_colors.append(darken(rect.get_facecolor()))
        texts = ax.bar_label(
            container,
            labels=labels,
            label_type='center',
            fontsize=10,
            padding=0
        )
        for txt, c in zip(texts, label_colors):
            txt.set_color(c)

    ax.set_ylim(0, 100)
    ax.set_ylabel('Share of Weekday Journeys (%)', labelpad=15)
    ax.set_xlabel('Home Suburb Region', labelpad=15)
    ax.set_title(title, pad=20)
    ax.tick_params(axis='x', labelrotation=0)
    ax.legend(title='Travel time (min)', bbox_to_anchor=(1.02, 1), loc='upper left')

    annotation = 'Note that percentage labels less than 4% have been omitted for readability.'
    ax.annotate(
        fill(annotation, width=20),
        xy=(1.02, 1),
        xycoords="axes fraction",
        xytext=(5, -145),
        textcoords="offset points",
        ha="left",
        va="top",
        wrap=True,
        fontsize=16
    )

    plt.tight_layout()
    plt.savefig(filename, dpi=600)
    plt.close()


def task4_1():
    """
    Reads Journey to Work and Journey to Education datasets, categorises
    weekday journey travel times into 0-15, 15-30, 30-60, and 60+ minute bins,
    and generates 100% stacked bar charts by Home Suburb Region (Inner, Middle,
    Outer, Other) using journey_weight to weight all shares.
    """
    # Journey to Work
    jtw_pct = prepare_pct_table('journey_to_work_vista_2023_2024.csv')
    # jtw_pct = prepare_pct_table('/course/journey_to_work.csv')
    jtw_pct.to_csv('jtw_task4_1.csv')
    plot_100_stacked(
        jtw_pct,
        title='Journey to Work - Weekday Travel Time Distribution',
        filename='task4_1_JTW.png'
    )

    # Journey to Education
    jte_pct = prepare_pct_table('journey_to_education_vista_2023_2024.csv')
    # jte_pct = prepare_pct_table('/course/journey_to_education.csv')
    jte_pct.to_csv('jte_task4_1.csv')
    plot_100_stacked(
        jte_pct,
        title='Journey to Education - Weekday Travel Time Distribution',
        filename='task4_1_JTE.png'
    )
