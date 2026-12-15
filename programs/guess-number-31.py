import random

secret = random.randint(1, 100)
tries = 0
while True:
    try:
        guess = int(input("guess (1-100): "))
    except (EOFError, ValueError):
        break
    tries += 1
    if guess < secret:
        print("too low")
    elif guess > secret:
        print("too high")
    else:
        print(f"correct in {tries} tries!")
        break
