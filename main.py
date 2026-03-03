import random
playing = True
#generate a random number between 0 and 20
number=str(random.randint(0,20))
print("The computer has guessed a random value between 0 and 20. Try to guess the number")
while playing: #allow thhe user to guess as many times as possible
    guess=input("Enter your guess: ")
    if number==guess:
     print("You guessed the number correctly")
     break #stop the loop from execution
    else:
        print("Incorrect, please try again!!")