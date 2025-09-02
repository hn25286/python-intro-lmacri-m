# program with errors for week 8

def example():
    more_pets = "y"
    print("Tell me about the pets do you have at home?")
    print()
    while more_pets == "y":      
          next_pet = input("Enter your dog's name  ")
          print("Thanks for adding "+ next_pet)
          more_pets = input("Do you have any more pets? (y/n)")
    print("End of program")
example()

def message():
     message = input("Enter a message: ")
     number = int(input("How many times?: "))
     for i in range(number):
          print(message)

def timesTable():
     num0 = ""
     num = int(input("Enter a number: "))
     num0 = num
     for i in range(1,6):
          print(num0)
          num0 = num0 * num
          
          

def main():
     choice = ""
     while choice != "3":
          print("1. Message Repeater")
          print("2. Time Table") 
          print("3. Exit")
          print("Enter your choice: ")
          choice = input()
          if choice == "1":
               message()
          elif choice == "2":
               timesTable()
     print("Goodbye")
main()