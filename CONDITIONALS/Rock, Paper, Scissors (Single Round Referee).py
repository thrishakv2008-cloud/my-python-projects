def main():
    p1=input("Enter person1's move (rock, paper, scissors): ")
    p2=input("Enter person2's move (rock, paper, scissors): ")
    winner=decide_winner(p1, p2)
    print(f"The winner is {winner}")

def decide_winner(p1, p2):
    valid_moves = ("rock", "paper", "scissors")
    if p1 not in valid_moves or p2 not in valid_moves:
        return "Invalid move"
    if p1==p2:
        return "tie"
    if p1=="rock" and p2=="scissors" or p1=="paper" and p2=="rock" or p1=="scissors" and p2=="paper":
        return ("player1")
    elif  p2=="rock" and p1=="scissors" or p2=="paper" and p1=="rock" or p2=="scissors" and p1=="paper":
        return ("player2")
    else:
        return ("Invalid move")
main()