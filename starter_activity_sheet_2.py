# starter program week 2 - perhaps this could be a task

def conversation():
    number = int(input("How many cities are there in England?"))
    if number == 51:
        print("Correct!")
    else:
        print("Incorrect, try again!")

conversation()

def conversation2():
    number2 = int(input("Coose a number bigger than 10:"))
    if number2 >10:
        print("Great, you chose a number bigger than 10!")
    else:
        print("You chose a number smaller than 10, try again!")
conversation2()

def conversation3():
    number3 = int(input("What was your test score? "))
    if number3 >= 50:
        print("You passed the test!")
    else:
        print("You failed the test, study harder next time!")
conversation3()

def conversation4():
    number4 = int(input("Choose number between 1 and 100:"))
    if number4 != 99:
        print("Nice!")
    else:
        print("99 was not a good choice.")
conversation4()