date = input().strip()
day = int(date[:2])
month = int(date[3:])

month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

if month < 1 or month > 12 or day < 1 or day > month_days[month - 1]:
    print("Invalid Date")
else:
    day_number = day

    for i in range(month - 1):
        day_number += month_days[i]

    weekdays = ["Thursday", "Friday", "Saturday", "Sunday",
                "Monday", "Tuesday", "Wednesday"]
    weekday = weekdays[(day_number - 1) % 7]

    if weekday == "Saturday" or weekday == "Sunday":
        status = "Holiday"
    else:
        status = "Working"

    print(weekday, "Day", day_number, status)
