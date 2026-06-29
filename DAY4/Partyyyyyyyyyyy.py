def check_entry(day, cnt):
    day = day.upper()

    if day in ["MON", "TUE", "WED", "THU"] and 700 < cnt < 1000:
        return "YES"

    elif day in ["FRI", "SAT", "SUN"] and cnt > 1500:
        return "YES"

    else:
        return "NO"


day = input("Enter Day: ")
cnt = int(input("Enter Count: "))

print(check_entry(day, cnt))