
import time

# #### convert current Time in Milliseconds
time_in_seconds = time.time()
# print("3 time in milliseconds : ", time_in_seconds)
# print("3 time in milliseconds : ", type(time_in_seconds))

time_in_milliseconds = int(time_in_seconds * 1000)
# print("3 time in milliseconds : ", type(time_in_milliseconds))

print(f"Current time in seconds: {time_in_seconds}")
print(f"Current time in milliseconds: {time_in_milliseconds}")


# get current time in second (time.time())--> multiplay 10000 (get time in millisecond (float)) --> apply int() for get convert int value
