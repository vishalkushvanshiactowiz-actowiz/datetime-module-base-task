

import datetime
from calendar import month


## Converter Unix Timestamp to human readable form
unix_timestamp_str = "1678886400" # Example timestamp for March 15, 2023
# print("1 str : ",unix_timestamp_str)

# 1. Convert the string to an integer
timestamp_int = int(unix_timestamp_str)
# print("2 str : ",timestamp_int)
# print("2 str : ",type(timestamp_int))

# 2. Create a datetime object (defaults to local time)  ---> timestamp to convert datetime object
dt_object = datetime.datetime.fromtimestamp(timestamp_int)
# print("3 str : ",dt_object)
# print("3 str : ",type(dt_object))

# 3. Format the datetime object into a readable string
readable_date = dt_object.strftime("%Y-%m-%d %H:%M:%S")
# print("4 str : ",readable_date)
# print("4 str : ",type(readable_date))

print(f"Original Unix timestamp: {unix_timestamp_str}")
print(f"Readable date (local time): {readable_date}")

## string Timestamp --> int Timestamp --> datetime object (fromtimestamp) --> readable string (strftime)


# Example output:
# Original Unix timestamp: 1678886400
# Readable date (local time): 2023-03-16 05:30:00 (Note: time zone dependent)























