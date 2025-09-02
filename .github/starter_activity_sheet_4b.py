# week 4 Loops

from turtle import *

def square():
    for counter in range(2):
        forward(70)
        right(90)
        forward(50)
        right(90)
    right(45)
    forward(50)
    left(90)
    forward(50)
square()
right(180)
penup()
forward(100)
pendown()
left(135)
square()
done()
