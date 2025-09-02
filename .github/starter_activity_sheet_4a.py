# program written for Session 4
# Anything written after # is ignored by the computer
# We can use it to annotate programs to make them more readable

from turtle import *

# this line says we are using the "turtle" library of functions
# remember to use this for turtle graphics in Python
def triangle6():
    angle = 360 / 3
    for i in range(6):
      for i in range(3):
          forward(100)
          left(angle)
      fd(100)
      left(60)
triangle6()
