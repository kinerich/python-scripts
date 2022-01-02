import random

choices = ["rock", "paper", "scissors"]
try:
    player = input("rock/paper/scissors: ").lower()
except EOFError:
    player = "rock"
pc = random.choice(choices)
print(f"cpu: {pc}, you: {player}")
if player == pc:
    print("draw")
elif (player == "rock" and pc == "scissors") or (player == "paper" and pc == "rock") or (player == "scissors" and pc == "paper"):
    print("you win")
else:
    print("cpu wins")
