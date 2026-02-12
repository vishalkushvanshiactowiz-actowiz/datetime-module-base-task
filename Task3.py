
from  datetime import date

### get Days Between two Dates
start_date = date(2000,2,28 )
end_date = date(2001,2,28 )

date_difference = end_date - start_date
print(date_difference)
print(type(date_difference))

days_between = date_difference.days
print("Day between two days : ", days_between)

# get two day object --> find difference start, end --> apply .days to get between date
