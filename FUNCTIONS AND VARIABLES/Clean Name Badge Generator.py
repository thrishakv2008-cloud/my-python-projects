

def main():
    first = input("Enter your first name: ")
    last = input("Enter your last name: ")
    full_name = format_name(first, last)

    print("\n\t==================")
    print(f"\tName: {full_name}")
    print("\t==================\n")


def format_name(first, last):
    cleaned_first = first.strip().title()
    cleaned_last = last.strip().title()
    return f"{cleaned_first} {cleaned_last}"


main()