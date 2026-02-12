import calendar

# Define the year and month
year = 2025  # Example year
month = 2    # Example month (February)

# Create a TextCalendar object and specify Sunday (6) as the first day of the week
cal = calendar.TextCalendar(firstweekday=calendar.SUNDAY)

# Generate and print the formatted calendar for the specified month and year
print(f"Calendar for {calendar.month_name[month]} {year}:")
formatted_calendar = cal.formatmonth(year, month)
print(formatted_calendar)
