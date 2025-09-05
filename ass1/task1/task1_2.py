from task1_1 import task1_1
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import locale

locale.setlocale( locale.LC_ALL, '' )

def task1_2():
    #read task1.1
    df = pd.read_csv("task1.csv")

    #round decimal
    df['hhinc_group_rounded'] = df['hhinc_group'].round(2)
    #heat map
    heatmap_data = pd.crosstab(df['hhinc_group_rounded'], df['aveagegroup_5'])
    heatmap_data = heatmap_data.sort_index(ascending=False)
    heatmap_data.index = '$' + heatmap_data.index.astype(str)
    plt.figure(figsize=(12, 8))
    hm = sns.heatmap(heatmap_data, annot=True, fmt="d", linewidths=.5)

    cbar = hm.collections[0].colorbar
    cbar.set_label('Count(People)', fontsize = 12)

    plt.title('Relationship between Average Age Group and Household Income', fontsize=16)
    plt.ylabel('Household Income Group(AUD)')
    plt.xlabel('Average Age Group')

    plt.tight_layout()
    plt.savefig('task1_heatmap.png')
    plt.close()

    #pie chart
    C_df = df[df['homelga'].str.contains('(C)', na=False)]
    S_df = df[df['homelga'].str.contains('(S)', na=False)]

    C_income = C_df['hhinc_group_rounded'].value_counts()
    S_income = S_df['hhinc_group_rounded'].value_counts()

    C_lables = [f'${x:,.2f}' for x in C_income.index]
    S_lables = [f'${x:,.2f}' for x in S_income.index]

    fig, axes = plt.subplots(1, 2, figsize=(26, 13))
    axes[0].pie(C_income, labels=C_lables, autopct='%1.1f%%')
    axes[0].set_title('Income Distribution in Cities')

    axes[1].pie(S_income, labels=S_lables, autopct='%1.1f%%')
    axes[1].set_title('Income Distribution in Shires')

    plt.tight_layout()
    plt.savefig('task1_pie.png')
    plt.close()
    return
