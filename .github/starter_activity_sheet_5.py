from turtle import*
from turtle import fd, right, pencolor, done, circle, left
from turtle import begin_fill, fillcolor, end_fill
## Task 1: Look at the following code and decide which picture it will generate.
# Then download it from the shared drive, then save and run it, to check.
fillcolor("green")
def demo2():
  begin_fill()
  for i in range(6):
    pencolor("blue")
    circle(50, 120)
    left(60)
    circle(50, 120)
  end_fill()
demo2()
right(90)
fillcolor("blue")
demo2()
right(45)
fillcolor("yellow")
demo2()
right(90)
fillcolor("red")
demo2()
done()


def demo2():
  angle = 360 / 3
  right(120)
  for i in range(4):
    for i in range(3):
      fd(150)
      left(angle)
    right(90)
  right(45)
  for i in range(4):
    for i in range(3):
      fd(150)
      left(angle)
    right(90)
demo2()
done()

def small_square():
  for counter in range(4):
    fd(50)
    right(90)

def large_square():
  for counter in range(4):
    fd(150)
    right(90)

def any_square(size):
  for counter in range(4):
    fd(size)
    right(90)

def main():
  small_square()
  large_square()
  size = int(input("Enter the size of the square you want: "))
  any_square(size)
main()

from turtle import *

def square():
    Length = int(input("Length? "))
    for counter in range(4):
        forward(Length)
        right(90)
square()
done()

def triangle():
    angle = 360 / 3
    length = int(input("Length? "))
    for counter in range(3):
        forward(length)
        right(angle)
triangle()
done()


def polygon():
    sides = int(input("How many sides? "))
    length = int(input("Length? "))
    angle = 360 / sides
    for counter in range(sides):
        forward(length)
        right(angle)
polygon()
done()