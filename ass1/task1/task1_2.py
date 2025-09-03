from task1_1 import task1_1
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def task1_2():
    #read task1.1
    df = pd.read_csv("task1.csv")

    #heat map
    heatmap_data = pd.crosstab(df['aveagegroup_5'], df['hhinc_group'])
    plt.figure(figsize=(12, 8))
    sns.heatmap(heatmap_data, annot=True, fmt="d", linewidths=.5)

    plt.title('Relationship between Average Age Group and Household Income', fontsize=16)
    plt.xlabel('Household Income Group')
    plt.ylabel('Average Age Group')

    plt.tight_layout()
    plt.savefig('task1_heatmap.png')
    plt.close()

    #pie chart
    C_df = df[df['homelga'].str.contains('(C)', na=False)]
    S_df = df[df['homelga'].str.contains('(S)', na=False)]

    C_income = C_df['hhinc_group'].value_counts()
    S_income = S_df['hhinc_group'].value_counts()

    fig, axes = plt.subplots(1, 2, figsize=(26, 13))
    axes[0].pie(C_income, labels=C_income.index, autopct='%1.1f%%', startangle=90)
    axes[0].set_title('Income Distribution in Cities')

    axes[1].pie(S_income, labels=S_income.index, autopct='%1.1f%%', startangle=90)
    axes[1].set_title('Income Distribution in Shires')

    plt.tight_layout()
    plt.savefig('task1_pie.png')
    plt.close()
    return
