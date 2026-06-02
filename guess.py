import random
count = 1
print("Welcome to number guessing game.\n")
lower_number = int(input("Enter your lower number limit :"))
higher_number = int(input("Enter your higher number limit :"))
right_number = random.randint(lower_number, higher_number)

print("I've picked a number for you to guess.")
print("The number is between", lower_number, "and", higher_number)

guessed_number = int(input("Guess a number: "))

while guessed_number != right_number:
    if guessed_number < lower_number or guessed_number > higher_number:
        print("Invalid guess. Please enter a number between ",lower_number, " and ",higher_number)

    elif guessed_number > right_number:
        print("\nYour guess is not correct.")
        print("Give it another shot.")
        print("Choose a lower number.\n")
        count = count + 1
    else:
        print("\nYour guess is not correct.")
        print("Give it another shot.")
        print("Choose a higher number.\n")
        count = count + 1

    guessed_number = int(input("Enter guess number again: "))
print("\nCorrect guess.")
score = 105 - 5 * count
print("Your scored ",score," points out of 100")
print("You won. Thank you for playing.")
