from datetime import datetime

def get_days_from_today(date):
    try:
        date_obj = datetime.strptime(date, "%Y-%m-%d")
        today = datetime.today()
        delta = today - date_obj
        return delta.days
    except ValueError:
        print("invalid date format, use YYYY-MM-DD")
        return

print(get_days_from_today("2026-08-01"))