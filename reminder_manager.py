from datetime import datetime
from validation import valid_date, valid_time, valid_reminder


def check_alerts(events):
    if len(events) == 0:
        print("No events found.")
        return

    print("\n===== UPCOMING ALERTS =====")

    now = datetime.now()
    now = now.replace(second=0, microsecond=0)

    alert_count = 0

    for event in events:
        date = event["date"]
        time = event["time"]

        if not valid_date(date) or not valid_time(time):
            print("Invalid date or time for:", event["name"])
            continue

        if not valid_reminder(event["reminder"]):
            print("Invalid reminder for:", event["name"])
            continue

        reminder = int(event["reminder"])

        month = int(date[0:2])
        day = int(date[3:5])
        year = int(date[6:10])

        hour = int(time[0:2])
        minute = int(time[3:5])

        event_time = datetime(year, month, day, hour, minute)

        difference = event_time - now

        minutes_remaining = difference.total_seconds() / 60

        if 0 <= minutes_remaining <= reminder:
            print("ALERT:", event["name"])
            print("Date:", event["date"])
            print("Time:", event["time"])
            print("Minutes remaining:", int(minutes_remaining))
            print("Description:", event["description"])
            print("-" * 40)

            alert_count += 1

    if alert_count == 0:
        print("No upcoming alerts.")