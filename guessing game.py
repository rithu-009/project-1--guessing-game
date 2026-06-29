#Guessing Game - Project 1

import random

def difficulty():
    print("Welcome to the Guessing Saga. Please choose from the following menu:")
    print("1. Level 1: Easy (1-10, 5 attempts)")
    print("2. Level 2: Moderate (1-20, 7 attempts)")
    print("3. Level 3: Hard (1-50, 10 attempts)")
    print("4. Exit!")
    choice=int(input("Enter your choice:"))
    if choice==1:
        return 10,5
    if choice==2:
        return 20,7
    if choice==3:
        return 50,10
    if choice==4:
        return None,None

def playgame(max_no, max_attempt):
    x=random.randrange(1, max_no+1)
    attempts=0
    print(f"Guess the number between 1 and {max_no} in maximum {max_attempt} attempts")
    

    while attempts<max_attempt:
        guess=int(input("Enter the guess or press -1 to quit:"))
        attempts+=1
        if guess== -1:
            print("Game over. Thank you for playing.")
            return
        if guess==x:
            print(f"Congratulations. You won in {attempts} attempts.")
            return
        elif guess<x:
            print("Too low!")
        else:
            print("Too high!")

        if abs(guess-x)<=2:
            print("Ooh very close!!!")
        if abs(guess-x)<=5:
            print("Getting closer")

while True:
    max_no, max_attempt=difficulty()

    if max_no is None:
        print("Thanks for playing, come again later!")
        break
    playgame(max_no,max_attempt)

    again=input("Play again? (y/n):")
    if again!="y":
        print("Goodbye")
        break
