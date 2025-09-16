---
title: "Task 3 Code Review COMP20008 Ass1"
author: "Garv Shah"
geometry: margin=2cm
---

# task3
## Proof of testing
![Code Review Evidence](CR_evidence_garv.png)

**Reviewer: Garv Shah**

**Task reviewed: task3**

## Strengths
### task3_1
1. I quite like your code for calculating the number of stops. The combination of list comprehension to select only the necessary columns along with the Pandas sum function is not only good for efficiency as it reduces memory usage for a larger dataset, but is also clear and logical as it is easy to read.
2. I like how you have a threshold for the displaying the percentage label so that is does not display on bars that are too thin. This makes the final plot look much cleaner.

### task3_2
1. I like your use of the `.fillna(0)` on line 32. This does a good job of making sure that even if your data does has entries with missing data, the code will still be able to run reliably and create a meaningful output instead of NaNs.

## Suggestions
### task3_1
1. I think some of the colours can be improved. Namely, the percentage labels on the bars can be hard to read on the dark red backgrounds since the contrast with black is very low. This could be done by varying the label colour based on the background colour. Additionally, it may be more efficient code-wise to simply use a built-in Matplotlib style rather than manually specifying colours. (reason mentioned below)
2. Could be good to have the bins and bin labels defined as constants above the function, and use these to avoid magic numbers throughout the code. For example, on line 101, `ncol=5` is likely just the length of the labels list for the wasted time category and it would be good to not have this hardcoded. This would be useful to easily change the number of bins we want to have more granularity. This is also why not manually hardcoding the colours is beneficial, because if another bin were to be added then the colours would be adjusted automatically.

### task3_2
1. When running the code, I get the following warning. It would be good to update your code to specify the `observed` parameter so that your code's behaviour does not unintentionally change in the future, aiding maintainability.
```
FutureWarning: The default of observed=False is deprecated and will be changed to True in a future version of pandas. Pass observed=False to retain current behavior or observed=True to adopt the future default and silence this warning.
  df = df.groupby(["distance_category", "wasted_time_category"]).size().unstack()
```