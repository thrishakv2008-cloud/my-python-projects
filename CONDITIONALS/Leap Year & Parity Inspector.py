def main():
    year = int(input("Enter a year: "))

    parity = "Even" if is_even(year) else "Odd"
    leap_status = "a leap year" if is_leap_year(year) else "not a leap year"

    print(f"{year} is {parity} and is {leap_status}.")


def is_even(n):
    return n % 2 == 0


def is_leap_year(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


main()