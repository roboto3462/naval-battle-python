# Naval battle made on Python (Originally made on RAPTOP Flowchart)
import random, os

# Boats lists
boats1 = []
boats2 = []

# Shoots fired lists
shoots1 = []
shoots2 = []

## Class groups
# Clears the console
def clear():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

# Fills the list with a character
def fillList(list, data):
    for x in range(0,5):
        columns = []
        for y in range (0,7):
            columns.append(str(data))
        list.append(columns)

# Cleans a table
def clearTable(list, data):
    for x in range(0,5):
        for y in range (0,7):
            list[x][y] = str(data)

# Randomly puts 10 boats on the area
def randomScramble(list):
    for i in range(0,10):
        while True:
            # Tries and verifies constantly if the space is free or busy 
            rowlist = random.randint(0,4)
            collist = random.randint(0,6)
            if list[rowlist][collist] == "~":
                list[rowlist][collist] = "O"
                break

# Shows the table
def showTable(list):
    for x in range(0,5):
        for y in range (0,7):
            print(list[x][y]+" ", end="")
        print("")    

# Select placement for player
def selectPlacement(boats1):
    while True:             # This while is to confirm if the user agrees with the placement of all boats, and can restart if not
        # X, Y
        boatNum = 1
        boatsPlaced = 0
        print("Write the coordinates (x,y) of where you want to place one of your boats.")
        while boatsPlaced < 10:
    
            print("PLACE YOUR BOATS")
            print(f"Boat #{boatNum}")
            while True:
                showTable(boats1)
                player1_col = 0
                player1_row = 0
                # At the ends checks if in boats1 list the space is used, and if is that the case repeats the process again
                # PD: I need to stop abusing so much the while break and find a better alternative tbh
                while True:
                    print("Write the row(1-5)")
                    player1_row = input()
                    if not set(str(player1_row)).issubset({'1','2','3','4','5'}):
                        print("Only enter numbers of 1 to 5, try again.")
                    else: 
                        if player1_row == "":
                            print("Don't leave the input empty. Try again.")
                        else:
                            if int(player1_row) > 5:
                                print("Only enter numbers in a range of 1 to 5, try again.")
                            else: break
                while True:
                    print("Write the column(1-7)")
                    player1_col = input()
                    if not set(str(player1_col)).issubset({'1','2','3','4','5','6','7'}):
                        print("Only enter numbers of 1 to 7, try again.")
                    else: 
                        if player1_col == "":
                            print("Don't leave the input empty. Try again.")
                        else:
                            if int(player1_col) > 7:
                                print("Only enter numbers in a range of 1 to 7, try again.")
                            else: break
                
                # Check the space
                if not boats1[int(player1_row)-1][int(player1_col)-1] == "~":
                    clear()
                    print("That space is being used, repeat again.")
                    print(f"Boat #{boatNum}")
                else:
                    clear()
                    boats1[int(player1_row)-1][int(player1_col)-1] = "O"
                    boatsPlaced = boatsPlaced + 1
                    boatNum = boatNum + 1
                    break
        
        # User confirmation
        print("This is how it looks your table, are you sure to continue? (Y/N)")
        showTable(boats1)
        print("O = Your boat")
        while True:
            confirm = input(">")
            match confirm:
                case "Y" | "N":
                    break
                case _:
                    print("Try again.")
        
        match confirm:
            case "Y":
                break
            case "N":
                clear()
                boatNum = 1
                boatsPlaced = 0
                clearTable(boats1, "~")   # Clears table

# Loop if the player wants to continue playing
while True:
    print("Hello! Welcome to naval battle on Python!")
    print("Made by Roboto")
    print("First select some options:")
    print("Write in the input the number of the option you want to select.")
    print("")
    # The player selects the game mode
    print("How do you want your boats to be placed?")
    print("1. Random")
    print("2. Manual")
    while True:
        op1 = input(">")
        match op1:
            case "1":
                gamemode = "random"
                break
            case "2":
                gamemode = "manual"
                break
            case _:
                print("Please select again.")

    # Fill shoots lists with "0"
    fillList(shoots1, "0")
    fillList(shoots2, "0")

    # Fill boats lists with "~"
    fillList(boats1, "~")
    fillList(boats2, "~")
    clear()
    # Random or manual placement for the player
    if gamemode == "random":
        randomScramble(boats1)
    else:
        selectPlacement(boats1)

    # Random placement for PC
    randomScramble(boats2)



