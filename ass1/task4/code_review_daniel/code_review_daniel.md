# Proof of testing
![Evidence](task4_review_Daniel.png)

# task4_1
### Strengths
1. I quite like your code for calculating the number of stops. The combination of list comprehension to select only the necessary columns along with the Pandas sum function is not only good for efficiency as it reduces memory usage for a larger dataset, but is also clear and logical as it is easy to read.
2. I like how you have a threshold for the displaying the percentage label so that is does not display on bars that are too thin. This makes the final plot look much cleaner.

### Suggestions
1. I think some of the colours can be improved. Namely, the percentage labels on the bars can be hard to read on the dark red backgrounds since the contrast with black is very low. This could be done by varying the label colour based on the background colour. Additionally, it may be more efficient code-wise to simply use a built-in Matplotlib style rather than manually specifying colours. (reason mentioned below)
2. Could be good to have the bins and bin labels defined as constants above the function, and use these to avoid magic numbers throughout the code. For example, on line 101, `ncol=5` is likely just the length of the labels list for the wasted time category and it would be good to not have this hardcoded. This would be useful to easily change the number of bins we want to have more granularity. This is also why not manually hardcoding the colours is beneficial, because if another bin were to be added then the colours would be adjusted automatically.

# task4_2
### Strengths
1. I like
2. asda

### Suggestions
1. asd
2. asd
