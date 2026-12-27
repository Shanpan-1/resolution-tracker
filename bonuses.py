from datetime import date


def print_friendly_report(rows):
    if not rows:
        print("No resolutions to report yet.")
        return

    for resolution, days, longest, current, unit in rows:
        day_word = "day" if days == 1 else "days"
        longest_unit = unit[:-1] if longest == 1 else unit
        current_unit = unit[:-1] if current == 1 else unit
        print(
            f"{resolution}: {days} {day_word} done, longest streak "
            f"{longest} {longest_unit}, current streak {current} {current_unit}."
        )