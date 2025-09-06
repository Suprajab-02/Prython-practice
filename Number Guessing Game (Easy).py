# number guessing
import random
guesses = 0

number = input("Type a number: ")

if number.isdigit():
    number = int(number)
    if number <= 0:
        print("Type a number greater than 0")

else:
    print("Next time type a number")
    quit()

random_number = random.randrange(0,number)

while True:
    guesses += 1
    user_guess = input("Make a guess: ")
    
    
    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print("Next time type a number")

    if user_guess == random_number:
        print("You are right!")
        break
    else:
        print("You are wrong!")

print("You got it in", guesses, "guesses")