import random
jackpot=random.randint(1,100)
count=1
guess=int(input("Guess a number (1-100):"))
while guess!=jackpot:
    if guess<jackpot:
        print("Guess Higher")
    else:
        print("Guess lower")
    guess=int(input("Guess a number (1-100):"))
    count+=1
print("Congratulation's You Win ")
print("Did Conquer in",count,"attempts")

