import os
clear = lambda: os.system('cls') #on Windows System
from colorama import Fore, Style
from art import TTT

X = f"{Fore.RED}X{Style.RESET_ALL}"
O = f"{Fore.BLUE}O{Style.RESET_ALL}"
INVALID = f"{Fore.RED}{Style.BRIGHT}Invalid Input!{Style.RESET_ALL}"

class Board:
    def __init__(self):      
        self.game = {1: # Row 1
                        {7: 7, 8: 8, 9: 9},
                    2:  # Row 2
                        {4: 4, 5: 5, 6: 6},
                    3:  # Row 3
                        {1: 1, 2: 2, 3: 3},
                    }
        self.test = {1: # Row 1
                        {7: 7, 8: 8, 9: 9},
                    2:  # Row 2
                        {4: 4, 5: X, 6: 6},
                    3:  # Row 3
                        {1: O, 2: 2, 3: 3},
                    }
        self.logo = TTT

    def draw_board(self, game: dict):
        board = ''
        for row in [1,2,3]: # 1, 2, 3          
            for item in game[row]:
                if item%3 != 0:
                    board += f' {game[row][item]} |'
                else:
                    board += f' {game[row][item]}\n'
            if row%3 != 0:
                board += '=== ' * 3
                board += '\n'
        print (board)

    def display_logo(self):
        print(f"{Fore.CYAN}{Style.BRIGHT}{self.logo}{Style.RESET_ALL}\n")

    def game_startup(self):
        '''Displays the title and initial game board, should be invoked before the first turn is made.'''
        self.display_logo()
        self.draw_board(self.game)

    def test_startup(self):
        '''Testing of the board and logo printing.'''
        self.display_logo()
        self.draw_board(self.test)

# Board = Board()
# Board.test_startup()