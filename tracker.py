# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    days = set()
    for checkin_date, checked_resolution in checkins:
        if checked_resolution == resolution:
            days.add(checkin_date)
    return len(days)


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    dates = set()
    for checkin_date, checked_resolution in checkins:
        if checked_resolution == resolution:
            dates.add(date.fromisoformat(checkin_date))

    if not dates:
        return (0, 0)

    longest = 0
    run = 0
    previous_date = None

    for checkin_date in sorted(dates):
        if (previous_date is not None
                and checkin_date == previous_date + timedelta(days=1)):
            run += 1
        else:
            run = 1

        if run > longest:
            longest = run

        previous_date = checkin_date

    today_date = date.fromisoformat(today)
    if today_date not in dates:
        today_date -= timedelta(days=1)

    current = 0
    while today_date in dates:
        current += 1
        today_date -= timedelta(days=1)

    return (longest, current)


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    dates = set()
    for checkin_date, checked_resolution in checkins:
        if checked_resolution == resolution:
            dates.add(date.fromisoformat(checkin_date))

    if not dates:
        return (0, 0)

    today_date = date.fromisoformat(today)
    checkin_date = min(dates)
    longest = 0
    current = 0
    frozen_months = set()

    while checkin_date <= today_date:
        if checkin_date in dates:
            current += 1
            if current > longest:
                longest = current
        elif checkin_date != today_date:
            month = (checkin_date.year, checkin_date.month)
            if month not in frozen_months:
                frozen_months.add(month)
            else:
                current = 0

        checkin_date += timedelta(days=1)

    return (longest, current)


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    return None


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
