import os
clear = lambda: os.system('cls') #on Windows System
import time
from colorama import Fore, Style
from Board import Board
from TicTacToeGM import GameManager, UNDER_CONSTRUCTION
from Player import Player, Player2, X, O, INVALID
from collections import defaultdict
from random import *
from random import choice

TicTacToeBoard = Board()
GM = GameManager()


def player_action(Player):
    pick = Player.ask_player()
    valid_pick = Player.validate_selection(pick, GM.turnHistory)
    GM.turnHistory.append(valid_pick)
    Player.picks.append(valid_pick)
    return valid_pick

def make_the_best_move(PoE: list, Player):
    possible_moves = defaultdict(dict) # Creates an empty dictionary
    for marker in [X, O]:
        for row in [1, 2, 3]: 
            for item in GM.game[row]: # Goes through all the possible positions and if they are empty places an X and evaluates the score
                if GM.game[row][item] == item:
                    GM.game[row][item] = marker
                    score = GM.get_score_2(Player)
                    if item in PoE and marker == Player:
                        score += 0.5
                    GM.game[row][item] = item
                    if marker == X:
                        possible_moves["X"][item] = score
                    else:
                        possible_moves["O"][item] = score
            print(possible_moves) # Troubleshooting
    best_score = -1
    for marker in possible_moves:
        for move in possible_moves[marker]: # Forgetting the [marker] index will result in a KeyError
            if possible_moves[marker][move] > best_score:
                best_score = possible_moves[marker][move]
                best_move = move  
    return best_move

def AI_action(Player):
    '''Determines what the AI will do on their turn.'''
    if Player.marker == X:
        target = O
    else: 
        target = X
    winning_options = GM.winning_options(target) # Testing
    positions_to_evaluate = GM.positions_to_eval(LinesToEval= winning_options, target= O)
    # Turn 1, the best play is to take control of a corner
    if len(GM.turnHistory) == 0:
        best_move = choice([1, 3, 7, 9])
    # Going second, the best option is taking the center if available
    elif GM.game[2][5] == 5:
        best_move = 5
    else:
        best_move = make_the_best_move(PoE= positions_to_evaluate, Player= Player)
    row = GM.find_row(best_move)
    Player.picks.append(best_move)
    GM.turnHistory.append(best_move)
    return best_move

def endgame_processing(winner):
    if winner != None:
        print(f"Winner is {winner.intro}")
        winner.wins += 1
    for player in GM.ListOfPlayers:
        print(f"{player.intro}: {player.wins}")

def prepare_next_game():
    GM.reset_game()
    print("Preparing next game...")
    time.sleep(5)
    clear()
    GM.game_startup()

def continue_playing(winner):
    if GM.gameState == False:
        YorN = input("Would you like to continue? (y/n): ")
        yorn = GM.CHECK_STRING(YorN, "y", "n") # Converts the input to lower and checks if its valid
        if yorn == "y":
            endgame_processing(winner)
            prepare_next_game()
            keep_playing = True
        else:
            keep_playing = False
            clear()
        return keep_playing

def main():

    P1, P2, GameMode = GM.startup()
    keep_playing = True

    while keep_playing:
        while GM.gameState:
            match GameMode:
                case 1: # Player vs Player
                    for Player in GM.ListOfPlayers:
                        pick = player_action(Player)
                        GM.update_game(pick, Player)
                        TicTacToeBoard.draw_board(GM.game)
                        # Check WinCons and update gameState
                        outcome, winner = GM.check_win_cons(Player)
                        #print(f"{Player.picks} / {GM.turnHistory} / {GM.gameState}") # Troubleshooting
                        keep_playing = continue_playing(winner)
                        if GM.gameState == False:
                            break

                case 2: # Player vs AI
                    for Player in GM.ListOfPlayers:
                        if Player == P1:
                            pick = player_action(Player)
                        else:
                            pick = AI_action(Player)
                        GM.update_game(pick, Player)
                        TicTacToeBoard.draw_board(GM.game)
                        outcome, winner = GM.check_win_cons(Player)
                        print(f"{Player.picks} / {GM.turnHistory} / {GM.gameState}") # Troubleshooting
                        keep_playing = continue_playing(winner)
                        if GM.gameState == False:
                            break

                case 3: # AI vs AI
                    for Player in GM.ListOfPlayers:
                        pick = AI_action(Player)
                        GM.update_game(pick, Player)
                        TicTacToeBoard.draw_board(GM.game)
                        outcome, winner = GM.check_win_cons(Player)
                        print(f"{Player.picks} / {GM.turnHistory} / {GM.gameState}") # Troubleshooting
                        time.sleep(2.5)
                        keep_playing = continue_playing(winner)
                        if GM.gameState == False:
                            break    
                        

main()