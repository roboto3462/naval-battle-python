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

# Randomly puts 10 boats on the area
def randomScramble(list):
    for i in range(0,11):
        while True:
            # Tries and verifies constantly if the space is ocupied or busy 
            rowlist = random.randint(0,4)
            collist = random.randint(0,6)
            if list[rowlist][collist] == "_":
                list[rowlist][collist] = "O"
                break

def showTable(list):
    for x in range(0,5):
        for y in range (0,7):
            print(list[x][y]+" ", end="")
        print("")    

# Select placement for player
def selectPlacement(boats1):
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
                if not set(player1_row).issubset({'1','2','3','4','5'}):
                    print("Only in the range of 1 to 5 is allowed, try again.")
                else: 
                    if player1_row == "":
                        print("Don't leave the input empty. Try again.")
                    else: break
            while True:
                print("Write the column(1-7)")
                player1_col = input()
                if not set(player1_col).issubset({'1','2','3','4','5','6','7'}):
                    print("Only in the range of 1 to 7 is allowed, try again.")
                else: 
                    if player1_col == "":
                        print("Don't leave the input empty. Try again.")
                    else: break
            
            # Check the space
            if not boats1[int(player1_row)-1][int(player1_col)-1] == "_":
                clear()
                print("That space is being used, repeat again.")
                print(f"Boat #{boatNum}")
            else:
                boats1[int(player1_row)-1][int(player1_col)-1] = "O"
                boatsPlaced = boatsPlaced + 1
                boatNum = boatNum + 1
                break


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

    # Fill boats lists with "_"
    fillList(boats1, "_")
    fillList(boats2, "_")
    clear()
    # Random or manual placement for the player
    if gamemode == "random":
        randomScramble(boats1)
    else:
        selectPlacement(boats1)

    # Random placement for PC
    randomScramble(boats2)