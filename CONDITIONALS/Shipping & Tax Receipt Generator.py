def main():
    item_name=input("Enter the item name: ")
    price=int(input("Enter the unit price: "))
    quantity=int(input("Enter the quantity: "))
    amount=subtotal(price, quantity)
    cost=shipping_cost(amount)
    final_total=total(amount,cost)
    print("\n\t===========================")
    print(f"\n\t The Item name is {item_name} ")
    print(f"\n\t The subtotal is {amount} ")
    print(f"\n\t The shipping cost is {cost} ")
    print(f"\n\t The total  is {final_total} ")
    print("\n\t===========================")

def subtotal(price, quantity):
    return price* quantity

def shipping_cost(amount):
    match amount:
        case "amount >= 100":
            return 0
        case "50 <= amount < 100":
            return 5
        case _:
            return 10
def total(amount,cost):
    return amount+cost
    
main()

        






