###   Utilities ###

# The imports are Python keywords that tells Python to load modules, libraries, and packages into your file so you can use their respective functions, classes, variables, etc.
import time
import random
from colorama import Fore, init

# This is my clear function. It allows me to type clear() for the terminal to look clean and uncluttered
def clear():
    print("\033c")

# This is the auto reset function for colorama, I don't trust it so I added a manual one as well
init(autoreset=True)

# Sleep options(These functions allow me to slow down the rate of code that's being spit out):
def time1():
    time.sleep(1)
def time2():
    time.sleep(2)
def time3():
    time.sleep(3)
def time4():
    time.sleep(4)

# Color options (These variables are simple little color options if I choose to embed them):
Red = Fore.RED
Green = Fore.GREEN
Cyan = Fore.CYAN
Blue = Fore.BLUE
Reset = Fore.RESET
###################
## Everything above the # is all the shortcuts and utilities I need in this file

clear()

Input = input('May I get your name?\n---> ')

# Got tired of the intro being so long so I turned it into a function so I can hide it
def Intro_Setup():
    time2()
    
    print(Cyan + "Now this next mini-game may be challenging, because...")

    time1()

    print("\nIt's time for rock, paper, scissors!")

    time2()

    print("\nYou should already know what to do...")

    time3()

    print(Fore.CYAN + '\n* Comp_1 has joined the game *')

    time2()


    print('\nWoah! Look who just showed up, ' + Input + '!')

    time2()

    print("\nIt's your rock, paper, scissors opponent!")

    time3()

    print("\nComp_1: Booting... up.. battle.. mode.")

    time1()

    print("\nUh oh, it looks like he's ready to fight!")

    time1()

    print("Well good luck, you know what to do!")

    time3()

    print(Cyan + "\n* " + Input + " joins the fight! *")

# Calls the function so it prints as expected
Intro_Setup()

time2()


# Game Setup

# This list is just the choices that the user and the bot uses to play the game
Game_Choices = ["Rock", "Paper", "Scissors"]

# This dictionary sets up the game logic of who wins or loses. (Example: Rock beats scissors, scissors beats paper, and paper beats rock (is essentially the game logic))
Game_Rules = {
    "Rock": "Scissors",
    "Scissors": "Paper",
    "Paper" : "Rock"
}

time1()

clear()

# Game Menu - Simple little function that creates a menu for the user to choose an option
def Battle_Menu():
    print('------- Battle Menu --------')
    print('| 1: Rock                  |')
    print('| 2: Paper                 |')
    print('| 3: Scissors              |')
    print('----------------------------')

# The variable that says "I am always true until proven otherwise"
Play_Game = True

# This while loop depends on Play_Game being True, it will stop the loop as soon as Play_Game is False
while Play_Game == True:
    # Core gameplay loop
    time2()

    clear()
    
    # Calls the game menu each time the loop is active (essentially a shortcut)
    Battle_Menu()

    time1()

    # This is what the user will play against. Each time the loop is ran through, the bot will randomly choose a game choice
    Comp_Choices = random.choice(Game_Choices)

    # This is how the game will recognize the user's choice
    Player_Choice = int(input("Please choose a number:\n ---> "))
    
    # Small but simple validation checker to keep the user inside the range of choices between 1-3. If the user types anything other than 1-3,
    # it will let them know that it's not in the range
    if Player_Choice not in [1, 2, 3]:
        print(Blue + "Hey! That's not a number 1-3, try again!")
        
        time1()

        continue
    
    # Now that most of the game is set up, I have to move on to the decision making part. Since Game_Choices is a list, Python reads it as 0-2 whereas humans read it as 1-3
    # In order to make a bridge to counteract this problem, I have to make a new variable that tells Python "Hey in Game_Choices whatever the user picks, subtract 1 from that list"
    # This allows Python to read the list as humans do (1-3 instead of 0-2). You will have to do this every time for user input and grabbing something from a list
    Player_Computing = Game_Choices[Player_Choice - 1]
    
    # Simple if statement that focuses on Ties
    if Player_Computing == Comp_Choices:
        
        time1()

        print("You chose: " + Green + Player_Computing)
        
        time1()

        print(Cyan + "It's a tie! Try again.")
        
        time2()
    
    # Simple elif statement that focuses on Wins
    elif Game_Rules[Player_Computing] == Comp_Choices:
        
        time1()

        print("You chose: " + Green + Player_Computing)
        
        time1()

        print("Comp_1 chose: " + Red + str(Comp_Choices))
        
        time1()

        print(Green + "You win!")
        
        time1()

        # If the user wins, they will have the option to play again. Keeping Play_Game to True so that the loop doesn't stop
        Play_Again = input("Do you want to play again?\n---> y or n: ")
        
        # If the user chooses to play again, the loop proceeds to run again
        if Play_Again == "y":
            
            time1()

            print("Okay, playing again!")
            
            time2()

            Play_Game = True
        
        # If the user chooses not to play again, then the game will give a goodbye message
        elif Play_Again == "n":
            time1()

            print('\nI hope you had fun, goodbye!')
           
            time2()

            Play_Game = False
            clear()
    
    # Simple else statement that focuses on Losses
    else:
        time1()

        print("You chose: " + Green + Player_Computing)
        
        time1()

        print("Comp_1 chose: " + Red + str(Comp_Choices))

        print(Red + "You lose :(")

        time1()

# The code above works as expected but still needed help from ChatGPT. Main use of code is the while loop (almost there to 100% human coding)

