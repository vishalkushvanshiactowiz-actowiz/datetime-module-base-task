
from datetime import date

### total number of those monday which is first date of the day is monday.
count_monday = 0
for i in range(2015,2017):
    for j in range(1,13):
        dt_object = date(i,j,1)
        if dt_object.weekday() == 0:
            count_monday += 1
print("total number of those monday which is first date of the day is monday : ", count_monday)

# get any year --> increse month one by one check if weekday is 0 then count increse otherwise nothing else

