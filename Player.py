import os
clear = lambda: os.system('cls') #on Windows System
from colorama import Fore, Style

X = f"{Fore.RED}X{Style.RESET_ALL}"
O = f"{Fore.BLUE}O{Style.RESET_ALL}"
INVALID = f"{Fore.RED}{Style.BRIGHT}Invalid Input!{Style.RESET_ALL}"

class Player:
    def __init__(self, name, marker):
        self.name = name
        self.marker = marker
        self.colour = Fore.RED
        self.picks = []
        self.wins = 0
        self.intro = f"{self.colour}{Style.BRIGHT}{self.name}{Style.RESET_ALL} "

    def ask_player(self):
        selection = input(f"{self.intro}Where would you like to play (1-9)?: ")
        return selection
    
    def validate_selection(self, selection, turnHistory):
        '''Tries to convert the user input into an integer, if that fails, prompts the user to
        try again. If the value can be converted to an integer, then checks if it is within the
        acceptable range. If both checks do not conflict, then returns the converted integer value'''
        try: # Tries to convert the user input into an integer
            to_validate = int(selection)
        except ValueError or TypeError: # If it fails (meaning user input is NaN) prompts user to re-enter value
            print(f"{INVALID} Input is not a number.\n")
            reselection = self.ask_player() # Asks for another input
            to_validate = self.validate_selection(reselection, turnHistory) # Revaluates the new input
        else:
            if to_validate not in range(1, 10): # Checks if user input is between [1,9]
                print(f"{INVALID} Number not in range (1-9).\n")
                reselection = self.ask_player()
                to_validate = self.validate_selection(reselection, turnHistory)
            else:
                if to_validate in turnHistory: # Checks if the user input has been used before
                    print(f"{INVALID} Number has already been used.\n")
                    reselection = self.ask_player()
                    to_validate = self.validate_selection(reselection, turnHistory)
                else:
                    return to_validate # Returns a valid integer that satisifies the game state
        finally:
            return to_validate

class Player2(Player):
    def __init__(self, name, marker):
        super().__init__(name, marker)
        self.name = name
        self.marker = marker
        self.colour = Fore.BLUE
        self.intro = f"{self.colour}{Style.BRIGHT}{self.name}{Style.RESET_ALL} "
