
# convert Date to Timestamp  --> it convert current date to in second

import  datetime

current_datetime = datetime.datetime.now()
unix_timestamp = current_datetime.timestamp()

print("current time : ",current_datetime)
print("unix time : ",unix_timestamp)
