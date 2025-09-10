import os
clear = lambda: os.system('cls') #on Windows System
import time
from Board import Board
from Player import Player, Player2, X, O, INVALID
from colorama import Fore, Style

UNDER_CONSTRUCTION = f"{Fore.YELLOW}{Style.BRIGHT}~.Under Construction.~{Style.RESET_ALL}"

def all_equal(iterable):
    if len(set(iterable)) == 1:
        return True
    else:
        return False

class GameManager(Board):
    def __init__(self):
        super().__init__()
        self.turnHistory = []
        self.ListOfPlayers = []
        self.gameState = True

    def CHECK_STRING(self, STRING, *args):
        check_loop = True
        while check_loop:
            try:
                string = STRING.lower()
            except AttributeError: # User did not enter a string as an input
                string = input(f"{INVALID} Would you like to continue? (y/n): ")
                break # Should re-enter the check_loop as long as it is True
            else:
                ACCEPTABLE = args
                if string not in ACCEPTABLE:
                    string = input(f"{INVALID} Would you like to continue? (y/n): ")
                    break
                else:
                    check_loop = False
                    break
        return string
    
    def CHECK_NUM(self, Num: str, *args):
        check_loop = True
        while check_loop:
            try:
                NUM = int(Num)
            except ValueError: # User did not enter a string that can be converted to an integer
                Num = input(f"{INVALID} How would you like to play?: ") 
                break
            else:
                ACCEPTABLE = args
                if NUM not in ACCEPTABLE:
                    Num = input(f"{INVALID} How would you like to play?: ")
                    break
                else:
                    check_loop = False
                    break
        return NUM                     
    
    def find_row(self, pick):
        match pick:
            case 7 | 8 | 9:
                row = 1
            case 4 | 5 | 6:
                row = 2
            case 1 | 2 | 3:
                row = 3
        return row
    
    def update_game(self, pick, Player):
        row = self.find_row(pick)
        self.game[row][pick] = Player.marker

    def startup(self):
        self.display_logo()
        print("1. Player vs Player")
        print("2. Player vs AI")
        print(f"3. AI vs AI {UNDER_CONSTRUCTION}")
        gamemode = input("How would you like to play?: ")
        GameMode = self.CHECK_NUM(gamemode, 1, 2, 3)

        match GameMode:
            case 1:
                P1 = Player("P1", X)
                P2 = Player2("P2", O)
                for P in [P1, P2]:
                    self.ListOfPlayers.append(P)
                time.sleep(4)
                clear()
                self.game_startup()
                return P1, P2, GameMode
            
            case 2:
                P1 = Player("P1", X)
                P2 = Player2("AI", O)
                for P in [P1, P2]:
                    self.ListOfPlayers.append(P)
                time.sleep(4)
                clear()
                self.game_startup()
                return P1, P2, GameMode

            case 3:
                P1 = Player("AI", X)
                P2 = Player2("AI", O)
                for P in [P1, P2]:
                    self.ListOfPlayers.append(P)
                time.sleep(4)
                clear()
                self.game_startup()
                return P1, P2, GameMode

    def reset_game(self):
        self.turnHistory = []
        for P in self.ListOfPlayers:
            P.picks = []
        self.game = {1: # Row 1
                        {7: 7, 8: 8, 9: 9},
                    2:  # Row 2
                        {4: 4, 5: 5, 6: 6},
                    3:  # Row 3
                        {1: 1, 2: 2, 3: 3},
                    } # Needs to be hard coded since Python doesn't have constants
        self.gameState = True

    def update_lines(self):
        #Rows
        H1 = [self.game[1][7], self.game[1][8], self.game[1][9]]
        H2 = [self.game[2][4], self.game[2][5], self.game[2][6]]
        H3 = [self.game[3][1], self.game[3][2], self.game[3][3]]
        rows = [H1, H2, H3]
        #Columns
        V1 = [self.game[1][7], self.game[2][4], self.game[3][1]]
        V2 = [self.game[1][8], self.game[2][5], self.game[3][2]]
        V3 = [self.game[1][9], self.game[2][6], self.game[3][3]]
        columns = [V1, V2, V3]
        #Diagonals
        D1 = [self.game[1][7], self.game[2][5], self.game[3][3]]
        D2 = [self.game[1][9], self.game[2][5], self.game[3][1]]
        diagonals = [D1, D2]

        return rows, columns, diagonals

    def check_win_cons(self, Player):
        rows, columns, diagonals = self.update_lines()

        WinCons = []
        for row in rows:
            WinCons.append(all_equal(row))
        for column in columns:
            WinCons.append(all_equal(column))
        for diagonal in diagonals:
            WinCons.append(all_equal(diagonal))
        
        if True in WinCons:
            winner = Player
            if Player.marker == X:
                outcome = "WIN"
            else: 
                outcome = "LOSE"
            self.gameState = False
            return outcome, winner
        elif True not in WinCons and len(self.turnHistory) == 9:
            outcome = "DRAW"
            winner = None
            self.gameState = False
            return outcome, winner
        else:
            outcome = "ONGOING"
            winner = None
            return outcome, winner
        
    def get_score(self, pick, marker):
        rows, columns, diagonals = self.update_lines()

        WinCons = []
        LinesToEval = rows + columns + diagonals
        for line in LinesToEval:
            WinCons.append(all_equal(line))
        
        if True in WinCons:
            if marker == X: # Lose for the AI, so the score is higher to for it to mitigate the damage
                outcome = "WIN"
            else: 
                outcome = "LOSE"
        elif True not in WinCons and len(self.turnHistory) == 9:
            outcome = "DRAW"
        else:
            outcome = "ONGOING"

        if outcome == "WIN":
            score = 3
        elif outcome == "LOSE": # Lose for the Player, ideal outcome for AI along with DRAW
            score = 2
        elif outcome == "DRAW":
            score = 2
        else:
            score = 1
        return score
    
    # Experimental
    def get_score_2(self, Player: Player):
        rows, columns, diagonals = self.update_lines()

        WinCons = []
        LinesToEval = rows + columns + diagonals
        for line in LinesToEval:
            WinCons.append(all_equal(line))
            if all_equal(line):
                marker = line[0]

        if True in WinCons:
            if Player.marker != marker:
                outcome = "LOSE"
                score = 3 # Worse case scenario
            else: 
                outcome = "WIN"
                score = 2
        elif True not in WinCons and len(self.turnHistory) == 9:
            outcome = "DRAW"
            score = 2
        else:
            outcome = "ONGOING"  
            score = 1
        return score
      

    def winning_options(self, target):
        rows, columns, diagonals = self.update_lines()

        LinesToEval = []
        for WinCon in [rows, columns, diagonals]:
            for line in WinCon:
                if target not in line: # Where target is the opposing marker
                    LinesToEval.append(line)
                print(LinesToEval) # Troubleshooting
        return LinesToEval
    
    def positions_to_eval(self, LinesToEval: list, target):
        List = []
        for Line in LinesToEval:
            for pick in Line:
                List.append(pick)
            #print(List) # Troubleshooting

        Set = set(List)
        print(Set) # Troubleshooting
        SimpleList = list(Set) # Should remove duplicates
        try: 
            indexToPop = SimpleList.index(target) 
            SimpleList.pop(indexToPop) # Where target is the turn player's marker
        except ValueError:
            PositionsToEval = SimpleList
        else:
            PositionsToEval = SimpleList
        print(PositionsToEval) # Troubleshooting
        return PositionsToEval
       
