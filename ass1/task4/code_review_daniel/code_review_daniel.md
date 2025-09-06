# task4_1
## Proof of testing
![Evidence](task4_review_Daniel.png)

**Reviewer: Daniel Zhang**

**Task reviewed: task4_1**

### Summary
Garv's code reads in the journey to work/education datasets. The code parses, sanitizes, classifies, and filters down for the relevant columns for analysis, and outputs a csv file and a corresponding stacked bar chart for data visualization.


### Strengths
1. I liked how your code is written with robustness in mind. For example, in your `prepare_pct_table()` helper function which preprocesses the csv datasets, you deliberately typecast and sanitize the input values to meet expected formats, which not only allows the rest of the code to run smoothly, but is also generally good practice to ensuring reliability of code under varying circumstances (e.g. when applied to an updated dataset).
2. I really liked how modular your code is, and how you're breaking down each component of the task into logically bite-sized chunks with the `prepare_pct_table` and `plot_100_stacked` functions. Not only does it make for a easier reading experience by mitigating the problem of mentally overloading the code reviewer with smaller details, but you're also able to reuse the same helper functions for two datasets. This makes the big-picture logic of the code immediately clear + improves reusability. 

### Suggestions
1. One suggestion to further improve the robustness of the `prepare_pct_table()` function is to chain a call to `.fillna(0)` when you convert to percentages to guard against rows with no records, which will cause `weighted.div` to be divided by 0, getting you NaNs. This ensures your next function calls run smoothly and improves reliability.
2. A minor suggestion is to consider removing the minor seaborn dependency which you only use for setting the theme and getting the colour palette, since most of the heavy lifting for your plots depend on matplotlib figs & axes logic (unless you're willing to die for those yummy seaborn colours). This allows the code to be run with fewer dependencies and avoids mixing APIs. 
