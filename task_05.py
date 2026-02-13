from datetime import datetime, timedelta


def date_in_future(days):
    if not isinstance(days, int):
        days = 0

    future_date = datetime.now() + timedelta(days=days)
    return future_date.strftime('%d-%m-%Y %H:%M:%S')

print(date_in_future([]))
print(date_in_future(2))
