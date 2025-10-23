SecretNumber = 9 

while True:
    Number = int(input("Guess the Secret Number :"))
    if Number > SecretNumber:
        print ("too high! try again")
    elif Number < SecretNumber :
        print("too low! tray again")
    else:
        print("Congratulation! You guessed it")

