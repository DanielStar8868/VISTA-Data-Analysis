"""
File: task4_2.py
Author: Garv Shah
Date: 3rd of September 2025
Description: Task 4 Part 2 for COMP20008 Project 1

Declaration of AI Use:
I acknowledge the use of ChatGPT (https://chatgpt.com/) in the creation of this code.

Prompts:
 - "How to put legend underneath all subplots in seaborn"

Usage:
I used the code output to help identify the relevant Pandas and Seaborn functions and explore
methods to categorise and visualise the data. I've modified and adapted the output for the project
and reviewed the code to ensure correctness.
"""

import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import colorsys

sns.set_theme(style="whitegrid", context="talk")

# Category orders and bins
TT_LABELS = ['< 4 am', '4-5 am', '5-7 am', '7-9 am', '> 9 am']
TT_BINS = [-np.inf, 240, 300, 420, 540, np.inf]  # minutes since midnight

JTW = 'Journey to Work'
JTE = 'Journey to Education'
DATASET_LABELS = [JTW, JTE]


def darken(color, factor=0.55):
    """Darkens colour for the labels, factor in (0,1) where lower is darker."""
    r, g, b, a = mcolors.to_rgba(color)
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    l = max(0.0, l * factor)
    r2, g2, b2 = colorsys.hls_to_rgb(h, l, s)
    return r2, g2, b2, a


def prepare_pct_table(csv_path, dataset_label):
    """
    Loads CSV, bins travel times, and computes population weighted shares
    using `journey_weight`.
    """
    df = pd.read_csv(csv_path)

    # Normalise dayType and create time bins
    df['dayType'] = df['dayType'].astype(str).str.strip().str.title()
    df['start_time'] = pd.to_numeric(df['start_time'])
    df['journey_weight'] = pd.to_numeric(df['journey_weight'])
    df['tt_bin'] = pd.cut(df['start_time'], bins=TT_BINS, labels=TT_LABELS, right=False)

    # Weighted sums by day type and bin
    weighted = (
        df.groupby(['dayType', 'tt_bin'], observed=True)['journey_weight']
          .sum()
          .unstack()
          .reindex(columns=TT_LABELS)
          .fillna(0)
    )

    # Convert to percentages within each day type
    pct = weighted.div(weighted.sum(axis=1), axis=0) * 100

    # Unpivot table back to long format from wide format for seaborn
    out = (
        pct.reset_index()
           .melt(id_vars='dayType', var_name='tt_bin', value_name='pct')
    )
    out['dataset'] = dataset_label
    return out


def task4_2():
    """
    Reads Journey to Work and Journey to Education datasets, categorises
    journey start times (weekday vs weekend), and generates grouped bar charts
    using population weighted percentages.
    """
    jtw_pct = prepare_pct_table('journey_to_work_vista_2023_2024.csv', JTW)
    # jtw_pct = prepare_pct_table('/course/journey_to_work.csv', JTW)
    jtw_pct.to_csv('jtw_task4_2.csv')

    jte_pct = prepare_pct_table('journey_to_education_vista_2023_2024.csv', JTE)
    # jte_pct = prepare_pct_table('/course/journey_to_education.csv', JTE)
    jte_pct.to_csv('jte_task4_2.csv')

    plot_df = pd.concat([jtw_pct, jte_pct], ignore_index=True)

    g = sns.catplot(
        data=plot_df,
        x='tt_bin',
        y='pct',
        hue='dayType',
        col='dataset',
        kind='bar',
        order=TT_LABELS,
        col_order=DATASET_LABELS,
        height=6,
        aspect=1.1,
        palette='Set2',
        legend='auto',
        sharey=False
    )

    g.set_xlabels('Start Time', labelpad=15)
    g.set_titles('{col_name}')
    g.figure.suptitle('Journey Start Time Distributions')

    # Single legend at bottom
    sns.move_legend(
        g,
        "lower center",
        bbox_to_anchor=(0.5, -0.08),
        ncol=2,
        title='Day Type',
        frameon=False,
    )
    g.figure.subplots_adjust(bottom=0.20)

    # Get axes by known column order
    jtw_ax = g.axes[0, DATASET_LABELS.index(JTW)]
    jte_ax = g.axes[0, DATASET_LABELS.index(JTE)]

    # Set y-lims to 10% above the tallest bar
    jtw_max = plot_df.loc[plot_df['dataset'] == JTW, 'pct'].max()
    jte_max = plot_df.loc[plot_df['dataset'] == JTE, 'pct'].max()
    jtw_ax.set_ylim(0, jtw_max * 1.10)
    jte_ax.set_ylim(0, jte_max * 1.10)

    # Create y-labels and move right plot's y-axis to right
    jtw_ax.set_ylabel('Share of Journeys (%)', labelpad=15)
    jtw_ax.yaxis.set_label_position('left')
    jtw_ax.tick_params(axis='y', labelleft=True, labelright=False)
    jte_ax.set_ylabel('Share of Journeys (%)', labelpad=15)
    jte_ax.yaxis.set_label_position('right')
    jte_ax.tick_params(axis='y', labelleft=False, labelright=True)

    # Add percentage labels to non-zero bars
    for ax in (jtw_ax, jte_ax):
        for container in ax.containers:
            labels = []
            label_colors = []
            for rect in container:
                h = rect.get_height()
                labels.append(f"{h:.0f}%" if h > 0 else "")
                label_colors.append(darken(rect.get_facecolor()))
            texts = ax.bar_label(
                container,
                labels=labels,
                label_type='edge',
                backgroundcolor='white',
                fontsize=10,
                padding=2.5
            )
            for txt, c in zip(texts, label_colors):
                txt.set_color(c)

    plt.tight_layout()
    g.figure.savefig('task4_2.png', dpi=600, bbox_inches='tight', pad_inches=0.2)
    plt.close(g.figure)
