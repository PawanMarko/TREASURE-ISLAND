### ITS A TREASURE ISLAND GAMEE..!!!!
     
print("welcome to the treasure island")
print("Your mission is to find the treasure ")

choice1 = input('You\'re at a crossroad. Type "left" or "right": ').lower()

if choice1 == "left":
     choice2 = input("You've come to a lake. There is an island in the middle of the lake. Type 'wait' to wait for the boat or 'swim' to swim across: ").lower()
    
     if choice2 == "wait":
         choice3 = input("You arrive at the island unharmed. There is a house with 3 doors: one red, one blue, and one yellow. Which one do you choose? ").lower()
        
         if choice3 == "red":
             print("You were burned by fire. GAME OVER.")
         elif choice3 == "blue":
            print("You were eaten by beasts. GAME OVER.")
         elif choice3 == "yellow":
             print("YOU WIN! YOU FOUND THE TREASURE!")
         else:
            print("You chose a door that doesn't exist. GAME OVER!")
     else:
        print("You were attacked by a trout. GAME OVER.")
else:
    print("You fell into a hole. GAME OVER.")