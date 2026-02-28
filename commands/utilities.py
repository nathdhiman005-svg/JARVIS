"""
Utility commands — time, date, and general queries.
"""

import datetime
import time

from core.speech import Speak


def handle_how_are_you():
    """Responds to 'how are you' queries."""
    Speak("I am doing well sir, thank you for asking.")
    time.sleep(1)


def handle_time():
    """Tells the current time in 12-hour format."""
    now = datetime.datetime.now()
    hour = now.hour
    minute = now.minute
    period = "AM" if hour < 12 else "PM"
    hour_12 = hour % 12
    if hour_12 == 0:
        hour_12 = 12
    strTime = f"{hour_12}:{minute:02d} {period}"
    Speak(f"the time is {strTime}")
    time.sleep(1)


def handle_day():
    """Tells the current day of the week."""
    day = datetime.datetime.today().weekday()
    Day_dict = {
        0: 'Monday', 1: 'Tuesday', 2: 'Wednesday',
        3: 'Thursday', 4: 'Friday', 5: 'Saturday',
        6: 'Sunday'
    }
    day_of_the_week = Day_dict.get(day, "Unknown")
    Speak("The day is " + day_of_the_week)
    time.sleep(1)


def handle_date():
    """Tells the current date with ordinal suffix."""
    now = datetime.datetime.now()
    month_name = now.strftime("%B")
    year = now.year
    day_num = now.day

    if 11 <= day_num <= 13:
        suffix = 'th'
    else:
        last_digit = day_num % 10
        if last_digit == 1:
            suffix = 'st'
        elif last_digit == 2:
            suffix = 'nd'
        elif last_digit == 3:
            suffix = 'rd'
        else:
            suffix = 'th'

    strDate = f"Today's date is {month_name} {day_num}{suffix}, {year}"
    Speak(strDate)
    time.sleep(1)
