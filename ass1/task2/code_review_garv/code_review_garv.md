---
title: "Task 2 Code Review COMP20008 Ass1"
author: "Garv Shah"
geometry: margin=2cm
---

# task2
## Proof of testing
![Code Review Evidence](CR_evidence_garv.png)

**Reviewer: Garv Shah**

**Task reviewed: task2**

## Strengths
### task2_1
1. I like your use of `.fillna(0)` and `.replace(0, np.nan)`. They both do a good job of making the code more robust to data with missing entries, and make sure that the code will still be able to run reliably and produce a meaningful output.
2. The use of Regex throughout the code works quite nicely and is a good way to filter and manipulate the data without using too many lines of code for simpler tasks!

### task2_2
1. I like your use of the `yes_set` and the lambda function to wrangle multiple possible input strings that are meant to have the same semantic intepretation. This approach was quite nice because the code is easy to read and logical, and it also allows for easy extensibility if we find that our data includes more strings that should have the same semantic interpretation.

## Suggestions
### task2_1
1. It would be good to add omse code to ommit the labels on each bar if they are too thin to display the count. Currently, on some of the more thin strips, the text overflows outside of the bounding box and it doesn't look the best. Perhaps set a thershold for the height when you can start including the label?
2. It is not comlpetely what the number labels for each of the bars and in each bin are meant to represent. Given that the y-axis is labelled as proportion, this could be slightly confusing. I am assuming these numbers are meant to represent the count of people in each category. I'd recommend either clarifying that these labels refer to the count somewhere on the diagram, or changing the labels to be percentages and creating a seperate visualisation for the count rather than proportions.
3. Lines such as `117` are a bit hard to interpret/read easily due to the chaining of a lot of boolean conditions together. I'd recommend either seperating the booleans into their own named variables so that it is easier to read or adding some comments throghout the code to explain sections such as this. This improves maintainability, as programmers reading the code at a later date will have an easier time navigating the logic of the code with these changes. The line also produces the following error so it may be worth finding an alternative approach as well, such as using the `len` function.
```
FutureWarning: Calling int on a single element Series is deprecated and will raise a TypeError in the future. Use int(ser.iloc[0]) instead
  count_val = int(counts[(counts["sex"] == idx[0]) & (counts["emptype"] == idx[1]) & (counts["WFH_category"] == label)]["count"])
```
4. I believe `bars` is an unused variable that could be removed to keep the code neat and clean.

### task2_2
1. The variable `expected_display` was also unused and it would be good to remove it to clean up the code.