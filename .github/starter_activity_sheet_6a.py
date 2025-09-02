from turtle import *

## What would you expect the computer to do? Write the output exactly as you think it will appear.

def starter():
  number = 0
  while number <= 99:
    print ("Today is Monday")
    number = number + 1


def starter2():
   answer = "Doris"
   answer = input("What is the name of the storm recently happened? ")
   while answer != "Doris":
     answer = input("What is the name of the storm recently happened? ")
   print("You are correct! The storm is Doris.")


def question():
  Answer = 99
  Answer = int(input("Enter a number ..."))
  while Answer != 99:
    Answer = int(input("Enter a number ..."))
  print("Thanks you - 99 was the number I was looking for.")


def bored():
  answer = "yes"
  answer = input("Are you bored? (yes/no) ")
  while answer != "yes":
    answer = input("Are you bored? (yes/no) ")
  print("Got to you in the end!")


def excercise5():
  number = 1
  while number <= 10:
    print(number)
    number = number + 1


def excercise6():
  number = 10
  while number >= 1:
    print(number)
    number = number - 1


def logging_in():
  print("Enter your password on the next line ")
  password = input()
  while password!= "secret":
    print("That passwaord is not the one stored ")
    print("Try again")
    password = input()
  print("Yes that's the one I was looking for")


def question2():
  answer = int(input("How many cities are there in the England?"))
  while answer != 51:
    print("No,that's not correct")
    answer = int(input("Try again"))
  print("That's correct")



' program starts here'
starter()
starter2()
question()
bored()
excercise5()
excercise6()
logging_in()
question2()