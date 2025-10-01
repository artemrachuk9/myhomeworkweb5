from datetime import datetime, timedelta

def get_recent_dates(days):
    today = datetime.now()
    return [
        (today - timedelta(days=i)).strftime("%d.%m.%Y")
        for i in range(1, days + 1)
    ]