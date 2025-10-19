import random

def guess(b):
    at = 0
    random_number = random.randint(1, 100)
    while at < b:
        at += 1
        lol = int(input("Enter your guess:"))
        if lol < random_number:
            print(f"Число більше ніж {lol}")
        elif lol > random_number:
            print(f"Число менше ніж {lol}")
        else:
            print(f"Правильне число {lol} за {at} попитки")
            break

print("Welcome to the Number Guessing Game!")
print("I am thinking of a number between 1 and 100.")
print("You have 5 chances to guess the correct number")

a = input("Please select a difficulty level:\n1. Easy\n2. Medium\n3. Hard\nEnter your choice:")

if a == "1":
    b = 10
elif a == "2":
    b = 5
elif a == "3":
    b = 3

print(f"Great job! You have {b} chances to guess the correct number\nLets start a game")
guess(b)
