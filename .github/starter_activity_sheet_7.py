# starter program week 7

# pizza

def pizza():
    print("What toppings would you like on your pizza? All pizzas have cheese. ")
    print("Enter X when you have finished adding toppings. ")
    toppings = ""
    next_topping = ""
    while next_topping != "X":
        print("So far you have a pizza with cheese " + toppings)
        next_topping =  input("Enter topping ... ")     
        toppings = toppings + " and " + next_topping
        print("Add your next topping (X when finished)")
        if toppings.endswith(" and X"):
            toppings = toppings[:-6]
            break 
    print("Your pizza will have cheese " + toppings + ". Enjoy! ")
pizza()

def shopping_list():
    print("Play this with your partner")
    things = ""
    next_thing = "1"
    while next_thing != "":
        print("I went to the shops and I bought " + things)
        next_thing = input("What did u buy? ")
        things = things + "" + next_thing + " and " 
    print("End of the game.")
shopping_list()

chr(65)