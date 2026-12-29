def main():
    minutes=int(input("Enter the minutes:"))
    hours=hours_part(minutes)
    remainder=remainder_minutes(minutes)
    decimal_hours=round(minutes/60,2)
    print(f"The time is {hours}hr and {remainder}min")
    print(f"The decimal hours is {decimal_hours}")

def hours_part(minutes):
    hours=minutes//60
    return hours

def remainder_minutes(minutes):
    remainder=minutes % 60
    return remainder

main()




