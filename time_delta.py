import  datetime

from datetime import datetime, timedelta
##### timedelta use for prefome arithmetic operation on date time  day, week , second ...

t = datetime.now()
print(t)
res = t + timedelta(days=1)
res = t + timedelta(weeks=1)
print(res)