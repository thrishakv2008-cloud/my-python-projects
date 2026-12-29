def main():
    age=int(input("Enter your age:"))
    showtime=input("Enter your preferable showtime (matinee/evening/night): ")
    student_ID=input("Do you have your student ID(yes/no): ")
    is_student=student_ID=="yes"
    fare = calculate_fare(age, showtime, is_student)
    print(f"Ticket price: ${fare:.2f}")

def calculate_fare(age, showtime, is_student):
    price =12.0
    if age < 12:
        price=price*0.5
    elif age>=60:
        price=price*0.7
    elif is_student:
        price=price*0.85

    match showtime:
        case "matinee":
            price = price - 2.0
        case "evening" | "night":
            pass
        case _:
            price = price

    if price < 0:
        return 0.0
    return price

main()




    
