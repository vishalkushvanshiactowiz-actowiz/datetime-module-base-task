from datetime import datetime

###  find difference between two days in second

start_date_in_second = datetime(2026, 2, 9).timestamp()
end_date_in_second = datetime(2026, 2, 13).timestamp()

date_difference_in_second = end_date_in_second - start_date_in_second
print("Date different in second : ", date_difference_in_second)