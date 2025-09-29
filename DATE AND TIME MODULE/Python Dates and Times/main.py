import datetime   # Import the datetime module (for working with dates and times)

# Create a specific date object (January 2, 2025)
date = datetime.date(2025, 1, 2)

# Get today’s current date from the system
today = datetime.date.today()

# Create a specific time object (12:30:00)
time = datetime.time(12, 30, 0)

# Get the current date and time (full datetime object)
now = datetime.datetime.now()

# Format 'now' as a string in the format HH:MM:SS MM-DD-YYYY
now = now.strftime("%H:%M:%S %m-%d-%Y")

# Create a target datetime (January 2, 2024, at 12:30:01)
target_datetime = datetime.datetime(2024, 1, 2, 12, 30, 1)

# Get the current date and time again for comparison
current_datetime = datetime.datetime.now()

# Print outputs
print(date)   # 2025-01-02
print(today)  # e.g., 2025-09-19 (depends on today’s date)
print(time)   # 12:30:00
print(now)    # e.g., "20:05:45 09-19-2025" (depends on system time)

# Compare the target date with the current date
if target_datetime < current_datetime:
    print("Target date has passed")       # If target is in the past
else:
    print("Target date has NOT passed")   # If target is in the future
