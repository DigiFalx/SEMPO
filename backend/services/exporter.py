import csv
from datetime import datetime, timedelta

def export_calendar_to_csv(calendar_text, filename="calendar.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Day", "Idea"])
        for i, line in enumerate(calendar_text.split("\n"), start=1):
            if line.strip():
                writer.writerow([i, line.strip()])

def export_calendar_to_ics(calendar_text, filename="calendar.ics"):
    now = datetime.now()
    with open(filename, "w", encoding="utf-8") as f:
        f.write("BEGIN:VCALENDAR\nVERSION:2.0\n")
        for i, line in enumerate(calendar_text.split("\n"), start=1):
            if line.strip():
                dt = now + timedelta(days=i)
                f.write("BEGIN:VEVENT\n")
                f.write(f"DTSTART:{dt.strftime('%Y%m%dT090000Z')}\n")
                f.write(f"DTEND:{dt.strftime('%Y%m%dT100000Z')}\n")
                f.write(f"SUMMARY:{line.strip()}\n")
                f.write("END:VEVENT\n")
        f.write("END:VCALENDAR")
