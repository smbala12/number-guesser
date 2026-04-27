import random
secret_num = random.randint(1 ,100)
guess = None
while guess != secret_num:
    try:
        guess = int(input("Guess a number: "))
        if guess < secret_num:
            print ("You guessed too low")
        elif guess > secret_num:
            print ("You guessed too high")
        else:
            print (f"The correct number is {secret_num}")
    except ValueError:
        print ("Please enter a number")