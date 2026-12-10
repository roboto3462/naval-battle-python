# Naval battle made on Python (Originally made on RAPTOR Flowchart)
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

# Shows the table with coordinates
def showTable(list):
    print("/ 1 2 3 4 5 6 7")
    for x in range(0,5):
        print(str(x+1) + " ", end="")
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
    exit = 0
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

    # Starts the game
    # Starts always with the player, turn 1, 0 for PC
    # Wins if one of the two gains 10 points
    turn = 1
    pts_player = 0
    pts_pc = 0
    attmpts = 0

    while pts_player < 10 and pts_pc < 10 and attmpts < 40:
        if turn == 1:
            # Player turn
            # Shows a list of active boats with their coordinates
            print("Your active boat(s):")
            print("O = Active boat      X = Destroyed boat")
            for x in range(0,5):
                for y in range(0,7):
                    if boats1[x][y] == "X" or boats1[x][y] == "O":
                        print(f"| {boats1[x][y]} ({x+1},{y+1}) |")
            
            # Debug
            # print(f"player {pts_player}, pc {pts_pc}, attmpts {attmpts}")
            # print("player boats")
            # showTable(boats1)
            # print("player shoots")
            # showTable(shoots1)
            # print("")
            # print("pc boats")
            # showTable(boats2)
            # print("pc shoots")
            # showTable(shoots2)

            # Where the player selects where to shoot
            while True:
                player_row = ""
                player_col = ""
                print("Write the coordinates to shoot.")
                # Row
                while True:
                    player_row = input("Row(1-5): ")                                            # Checks input for row
                    if not set(str(player_row)).issubset({'1','2','3','4','5'}):
                        print("Only enter numbers of 1 to 5, try again.")
                    else: 
                        if player_row == "":
                            print("Don't leave the input empty. Try again.")
                        else:
                            if int(player_row) > 5:
                                print("Only enter numbers in a range of 1 to 5, try again.")
                            else: 
                                player_row = int(player_row) - 1
                                break
                # Column
                while True:
                    player_col = input("Column(1-7): ")                                        # Checks input for column
                    if not set(str(player_col)).issubset({'1','2','3','4','5','6','7'}):
                        print("Only enter numbers of 1 to 7, try again.")
                    else: 
                        if player_col == "":
                            print("Don't leave the input empty. Try again.")
                        else:
                            if int(player_col) > 7:
                                print("Only enter numbers in a range of 1 to 5, try again.")
                            else: 
                                player_col = int(player_col) - 1
                                break

                # Checks if the space selected has beed fired before
                if shoots1[player_row][player_col] == "1":
                    print("That space has been fired, try another one.")
                else:  break                                                                    # That space is free to be fired.

            # Shoot the space
            shoots1[player_row][player_col] = "1"
            
            # Checks if one of the PC boats have been hit.
            if boats2[player_row][player_col] ==  "~":
                print(f"You missed! Hit to the water on ({player_row+1},{player_col+1})")           # Missed hit
            else:
                pts_player = pts_player + 1
                print(f"Hit! You destroyed a boat on ({player_row+1},{player_col+1}). Hits:({pts_player}/10)")                          # Hit
                boats2[player_row][player_col] =  "X"
            
            turn = 0                                                                            # Changes turn to PC
            attmpts = attmpts + 1                                                               # Increase the total attempts
            print("")

        else:                                                       # PC turn
            while True:                                             # Randomly selects a place to shoot and checks if has been
                pc_row = random.randint(0,4)                        # fired before, if yes, tries again and again until finds a free space
                pc_col = random.randint(0,6)
                if shoots2[pc_row][pc_col] != "1":
                    shoots2[pc_row][pc_col] = "1"
                    break
           
            if boats1[pc_row][pc_col] ==  "~":
                print(f"PC missed the shot! To the water on ({pc_row+1},{pc_col+1})")                                            # Missed hit
            else:
                pts_pc = pts_pc + 1
                print(f"PC destroyed on one your boats on ({pc_row+1},{pc_col+1})! Hits:({pts_pc}/10)")                          # Hit
                boats1[pc_row][pc_col] =  "X"
            
            
            turn = 1                                                                            # Changes turn to player
            attmpts = attmpts + 1

    # Results
    clear()
    print(f"Your boats ({10-pts_pc}/10 available):")
    showTable(boats1)
    print("")
    print(f"PC boats ({10-pts_player}/10 available):")
    showTable(boats2)
    print("")

    # Winner
    if pts_player == pts_pc:
        print("Draw!")
    else:
        if pts_player > pts_pc:
            print("You won!")
        else: print("You lose! PC won!")
    print("Want to play again? (Y/N)")
    while True:
        op = input(">").capitalize()
        match op:
            case "N":
                print("Bye!")
                exit = 1
                break
            case "Y":
                clearTable(boats1,"~")
                clearTable(boats2,"~")
                clearTable(shoots1,"0")
                clearTable(shoots2,"0")
                turn = 1
                pts_player = 0
                pts_pc = 0
                attmpts = 0
                clear()
                break
            case _:
                print("Try again.")
    if exit == 1: break