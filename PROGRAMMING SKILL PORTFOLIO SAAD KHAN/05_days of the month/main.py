days_in_months = {
    1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30,
    7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31
}

month = int(input("Enter a month number (1-12): "))

if 1 <= month <= 12:
    if month == 2:
        year = int(input("Enter the year to check for leap year: "))
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            print("February has 29 days (Leap Year).")
        else:
            print("February has 28 days.")
    else:
        print(f"Month {month} has {days_in_months[month]} days.")
else:
    print("Invalid month number!")