def main():
    text=input("Enter a sentence: ")
    len_us=len_sentence(text)
    type_us=type_sentence(text)
    print(f"The length of the sentence is {len_us}")
    print(f"The type of the sentence is {type_us}")

def len_sentence(text):
    return len(text)
    

def type_sentence(text):
    return type(text)

main()