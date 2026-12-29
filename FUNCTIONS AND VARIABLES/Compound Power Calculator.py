def main():
    base=float(input("Enter the base:"))
    result=power(base)
    print(f"The compound is :{result}")

def power(base, exponent=2):
    return base ** exponent

main()