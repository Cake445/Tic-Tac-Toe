from game import TicTacToeGame
import random
from copy import deepcopy

class Player:
    def __init__ (self , mark):
        self.mark = mark
    
    def get_move(self, game):
        while True:
            try:
                print("input next move in col, row")
                row, col = input().split()
                row = int(row)
                col = int(col)
                if game.position_is_valid(row,col):
                    return(row,col)
                print("You can't go, try again.")
            except:
                print("Invalid input, try again.")


class AIRandomPlayer:
    def __init__(self, mark ):
        self.mark = mark

    def get_move(self, game):
        # gather available spaces
        available_spaces = game.get_available_spaces()
        # randomly choose one!
        row, col = random.choice(available_spaces)
        #return row, col          
        return (row, col)
    
class PeekAheadAIPlayer(Player):
    def __init__(self, mark):
        super().__init__(mark)

    def get_move(self,game):
        #gather avalive spavces
        availabe_spaces = game.get_available_spaces()
        for row,col in availabe_spaces:
            future_game = TicTacToeGame()
            future_game.board = deepcopy(game.board)
            future_game.board[row][col] = self.mark
            if future_game.check_win(self.mark):
                return (row,col)
            
        #swap the mark
        opposite_mark = 'X' if self.mark == 'O' else 'O'

        #check if opp can win
        for row,col in availabe_spaces:
            future_game = TicTacToeGame()
            future_game.board = deepcopy(game.board)
            future_game.board[row][col] = opposite_mark
            if future_game.check_win(opposite_mark):
                return (row,col)



        row,col = random.choice(availabe_spaces)
        return(row,col)


            # board = deepcopy(game.board)
            # board[row][col] = self.mark
