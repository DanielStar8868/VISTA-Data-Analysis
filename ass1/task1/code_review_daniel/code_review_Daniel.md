# task1_2
## Proof of testing
![Evidence](task1_review_Daniel.png)

**Reviewer: Daniel Zhang**

**Task reviewed: task1_2**

### Summary
Steven's code reads in the households csv dataset, homogenizes household incomes into single average values, and plots its relationship with the average age group of a household using a heatmap. 
Two pie charts are also visualized to compare household income distribution between cities and shires.

### Strengths
1. I liked how you kept the pie chart uncluttered by aligning the labels with the pie segments evenly around the outside, instead of cluttering the inside of the pie with percentage values. This decision works really well to prevent text from overlapping in smaller pie segments (especially in a graph like yours which has many smaller segments), enhancing the readability of the visualization.
2. I like how your heatmap is clearly labelled with all necessary presentation details such that a stakeholder can immediately glance what is happening. The title, axis, and formatted currency on the income groups, and count annotations on the heatmap blocks make your visuals clear and professional.

### Suggestions
1. One suggestion is to add more comments to the code to explain the processes you do in a high-level way, which would improve readability and maintainability of the code, especially in a team setting. For example, in lines 14-16 of task1_2, you can add a comment to explain the logic of reformatting the indexes before plotting, making it easier to review and edit the code in the future.
2. Another suggestion is to chain operations more often when possible (but still keeping the code readable). For example, on line 13 you could consider crosstabing and sorting indexes in a single operation. This helps remove intermediate frames, potentially reducing the opportunity for accidental state bugs when editing.
