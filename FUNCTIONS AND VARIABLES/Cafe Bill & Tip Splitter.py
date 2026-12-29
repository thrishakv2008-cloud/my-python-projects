def main():
    bill = float(input("Enter bill amount: "))
    tip_percent = float(input("Enter tip percentage: "))
    people = int(input("Enter total number of people: "))

    total = calculate_total(bill, tip_percent)
    split = split_amount(total, people)

    print(f"The total bill amount is {total:.2f}")
    print(f"The bill amount per person is {split:.2f}")


def calculate_total(bill, tip_percent):
    tip = bill * (tip_percent / 100)
    return bill + tip


def split_amount(total, people):
    return total / people


main()