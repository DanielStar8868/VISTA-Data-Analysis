import pandas as pd
import re
def task1_1():
    df = pd.read_csv("/course/household.csv")
    df['hhinc_group'] = df['hhinc_group'].apply(calculate_group_mean)
    mean_income = df['hhinc_group'].mean()
    df['hhinc_group'].fillna(mean_income, inplace = True)
    df['aveagegroup_5'] = df['aveagegroup_5'].apply(regroup_in_age)
    df.to_csv("task1.csv", index = False)
    return

def calculate_group_mean(group):
    if pd.isna(group):
        return None
    
    match = re.search(r'\(\$(\d+),?(\d*)-\$(\d+),?(\d*)\)', group)
    if match:
        low_str = ''.join([match.group(1), match.group(2)])
        high_str = ''.join([match.group(3), match.group(4)])

        low = int(low_str)
        high = int(high_str)

        return (low + high) / 2
    return None


def regroup_in_age(group):
    if pd.isna(group):
        return None
    
    match = re.search(r'(\d+)->', group)
    if match:
        start_age = int(match.group(1))
        new_start = (start_age // 10) * 10
        new_end = new_start + 10
        return f'{new_start}->{new_end}'                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           
    
    return None