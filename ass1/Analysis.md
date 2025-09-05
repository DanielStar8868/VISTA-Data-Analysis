# Discussion for COMP20008 Assignment 1

## Task 1 Analytical Questions

1. **To what extent was the use of mean imputation in Task 1.1 appropriate? What other options might have been better?**

2. **What relationship between age and household income is shown in the data? You should reference the heatmap included in Task 1.2 in your response, but you are encouraged to offer other evidence in support of your conclusion.**  

3. **What relationship between household location and household income is shown in the data? You should reference the pie charts included in Task 1.2 in your response, but you are encouraged to offer other evidence in support of your conclusion.**  


---

## Task 2 Analytical Questions

1. **Based on your visualisation, compare and contrast how different travel modes and the number of stops are associated with wasted time. Consider both frequency and variability in your comparison.** 

2. **Based on the plot you created in Task 2.1.A, reflect on one potential bias or limitation in the dataset that might affect your analysis of WFH trends.**

3. **Based on the plot you created in Task 2.2.A, do any particular (sex, emptype) groups behave differently from the general trend? Analyse your plot.**  
   

---

## Task 3 Analytical Questions

1. **Based on your visualisation in Task 3.1.A, compare and contrast how different travel modes and the number of stops are associated with wasted time. Consider both frequency and variability in your comparison.**  
   *Note: To reduce word clutter, “stops” is taken to mean “intermediary stops” in the response below.*

   - The visualization suggests that as the number of intermediate stops in a journey increases, the wasted time – or ‘travel efficiency’ – of a trip decreases. This highlights the cumulative effect of delays/interruptions between stops for different records of journeys to work.  
     - When the number of stops is 0, all trips uniformly have 0 minutes of wasted time. This is logical as no time can elapse between stops if the 1st stop is the destination. Trips with 1 or more stops contrast in that they exhibit higher variance than those with 0, as more trips distribute across different wasted time categories, and are consequently less efficient.  
     - Wasted time is most frequent in 3+ stop trips compared to the three previous categories, with more than 65% of private 3+ stop trips wasting over 10 minutes, compared to only ~50% of private 2-stop trips and roughly 20% of private 1-stop trips. This presents a trend which positively correlates number of stops with wasted time.  
   - Interestingly, across travel modes, private trips tend to waste more time than public trips, while active trips display a different pattern that do not follow either trend.  
     - Comparing public and private 2-stop trips, over 80% of private journeys waste more than 5 minutes, while only ~45% of public journeys do the same. Despite this, both private and public 2-stop trips have a low proportion of trips with no wasted time (<= 10%).  
     - Comparing active and private 1-stop trips, private journeys exhibit higher variance as trips distribute across all 5 wasted-time categories, while active journeys distribute only into 3 categories. 
   - In all, wasted time is most frequent in private transport with 3+ stops, with over 99% of trips showing some wasted time.
   - Across modes of transport, some interesting details can be observed. For example, no journeys that are classified as public have only 1 stop, reflecting the fact that taking public transport to work generally involves more than 1 interchange. Meanwhile, active journeys never take more than 1 intermediary stop, this being consistent with walking and cycling trips being more direct.

2. **Based on your results in Task 3.2.A, identify and describe any patterns or trends in how wasted time varies across different travel distance groups. Consider whether longer trips are more or less likely to be efficient.**  

   - The task 3.2 visualization suggests a clear correlation: as the distance of journey to work trips increases, travel efficiency – as measured by ‘wasted time’ – decreases.  
     - Shorter journey to work trips (0–10 km) are the most efficient in the grouped categories, with 83% having 0 minutes of wasted time. Efficiency falls with 10–20 km trips, 70% of which have no wasted time. This falls even more with longer journeys (20–40 km), with just 62% having no wasted time.  
     - Interestingly, with the longest trips (40+ km), a slight reversal in trend can be seen, with 66% of trips reporting no wasted time, a 4% improvement from the 20–40 km group. We suspect this improvement might be explained by the fact that 40+ km journeys are often undertaken via more direct travel modes like the V-Line train or long-distance buses, which provide less interruption during travel.
     - One reason that efficiency decreases with increased travel distance can be attributed to the mere reality that as the duration of a journey increases, there are more opportunities for uncertainties (traffic, disruptions, delays) to arise and affect travel time. Additionally, longer trips are more likely to involve several intermediary stops/interchanges, contributing to further wasted time during time between transfers. The opposite holds true for shorter journeys, which are thereby more efficient. 

---

## Task 4 Analytical Questions

1. **Based on your visualisation in Task 4.1.A, discuss any disparities in commuting burdens between education and work journeys for residents of the different regions. Reflect on how these observed patterns might reflect structural inequalities in urban planning.**  

   - Across all suburbs, the plots indicate that the commuting burdens for journeys to education are lower than those for journeys to work. This is particularly true for the Inner, Middle, and Outer suburbs, where approximately only 21% of journeys to work take 0 to 15 minutes, compared to the approximate 56% of journeys to education that have the same short travel time. This is likely largely influenced by the large number of students who attend primary and secondary schools in the dataset who typically attend schools that are geographically close to them, probably due to Victorian zoning rules that guarantee enrolment in local designated neighbourhood government schools. Additionally, the age demographic for the journey to education dataset is likely lower than that for journey to work, meaning that the average student does not have the transport means to travel for very long, as many students have to rely on family or public transport to get to their place of education. Nonetheless, this does show that the geographical spread of education facilities throughout Victoria is likely better than work facilities, as a majority of Victorians do not have to travel too far (15+ minutes) to get to their place of education. Interestingly, residents of the inner suburbs tend to travel slightly longer than residents of the middle suburbs. This may be because they have more choices when it comes to schools, as better public transport facilitates them being able to realistically travel further, which may reflect slight inequalities in urban planning. However, the difference does not seem to be extremely significant, so the urban planning for schools is generally done well in Victoria.
   - Meanwhile, the journeys to work across the Inner, Middle, and Outer suburbs consistently had a high commuting burden, and surprisingly, the visualisation indicated that travel times took the longest for Victorians who have homes in the inner suburbs. The key exception to this was the 'Other' suburb category, where a large majority of journeys to work had travel times between 0 to 15 minutes. This likely reflects the structural inequalities in urban planning for residents of regional Victoria; residents of inner suburbs likely have much better public transport that allows them to feasibly have the choice to undertake work with realistic travel times in any direction. Along with this, employers may even be happy to compensate for travel time for these residents, meaning they are happy to use public transport to commute larger distances for work. Meanwhile, for residents of regional Victoria, no realistic public transport options exist to go to work outside of their own town, and because it would likely take 3+ hours to get to hotspots such as the CBD, the residents only have the option to work in their own town or nearby, limiting their choices for work due to urban planning differences. This highlights a possible structural inequality across the geography of Victoria. This being said, an analysis of the data source shows that all residents of the 'Other' suburb region are from the town of Shepparton. Though this is meant to be representative of all regional Victorians by the weighting factors, sampling from only one town likely skews the data and largely biases the results towards the experiences of residents of Shepparton alone. To explore these potential structural inequalities in urban planning for regional Victorians, it would be advisable to survey people from a greater variety of 'Other' suburbs so as not to bias the data.

2. **Based on your results in Task 4.2.A, what differences can you observe in journey start time patterns between work and education travel across weekdays and weekends? What might these patterns suggest about commuter behaviour, and how could they inform transport planning? Justify your analysis with reference to specific patterns, anomalies, or time windows revealed in the data.**  
   
   - For journeys on weekdays, though both work and education travel start times have a mode of 7am to 9am, the spread for the journeys to work is much higher. This suggests that most people start their education/work days during this time, so it would be suggested not to run roadworks between these hours to avoid disruptions. Additionally, since a slight majority of Victorians start their journeys to work outside of 7-9 am, it makes sense from a transport planning perspective to add extra precautions for the 88% of journeys to education that occur during this time. This may look like school zones for speed limits or additional traffic control/lollipop officers between 7-9am for the safety of students, many of which are likely younger than the commuters going to work. In terms of public transport, it would also make sense to increase bus/train frequencies proportional to these distributions.
   - For journeys on weekends, the journey to work distribution seems to be almost linearly increasing, and the education journeys also start later in the day. This suggests that commuters with journeys for both education and work tend to start their journeys later in the day if they choose to travel on the weekends. It is worth noting that the actual number of journeys is far fewer than during weekdays, but that is to be expected since work/education are typically "weekday activities" and we are focusing more on the distribution rather than the count, but this may inform decisions such as not running school zone speed limits during the weekend, etc. The linearly increasing trend for work also may inform the decision to run roadworks on weekends earlier in the morning, before 6/7am, to disrupt fewer commuters.
