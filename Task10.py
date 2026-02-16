

# Import the time module
import time

# Print a message indicating simple format of time
print("\nSimple format of time:")
# Format the current time in a specific format and store it in variable s
s = time.strftime("%a, %d %b %Y %H:%M:%S + 1010", time.gmtime())
# Print the formatted time
print(s)

# Print a message indicating full names and the representation
print("\nFull names and the representation:")
# Format the current time in a specific format and store it in variable s
s = time.strftime("%A, %D %B %Y %H:%M:%S + 0000", time.gmtime())
# Print the formatted time
print(s)

# Print a message indicating preferred date time format
print("\nPreferred date time format:")
# Format the current time in the preferred format and store it in variable s
s = time.strftime("%c")
# Print the formatted time
print(s)

# Format the current time to include date, time, year, and year in variable s
s = time.strftime("%x, %X, %y, %Y")
# Print an example message followed by the formatted time
print("Example 11:", s)



