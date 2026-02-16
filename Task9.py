### Set Default Timezone



import datetime
from zoneinfo import ZoneInfo

# 1. Print current local time
print("Local Time:", datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

# 2. Get time for Los Angeles (this will now work after installing tzdata)
try:
    la_tz = ZoneInfo("America/Los_Angeles")
    la_time = datetime.datetime.now(la_tz)
    print("LA Time:   ", la_time.strftime('%Y-%m-%d %H:%M:%S'))
except Exception as e:
    print(f"Error: {e}")