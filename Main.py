from game import TicTacToeGame
from player import Player, AIRandomPlayer, PeekAheadAIPlayer
WELCOME_TEXT= """
 /$$$$$$$$ /$$                 /$$$$$$$$                        /$$$$$$$$                 
|__  $$__/|__/                |__  $$__/                       |__  $$__/                 
   | $$    /$$  /$$$$$$$         | $$  /$$$$$$   /$$$$$$$         | $$  /$$$$$$   /$$$$$$ 
   | $$   | $$ /$$_____/         | $$ |____  $$ /$$_____/         | $$ /$$__  $$ /$$__  $$
   | $$   | $$| $$               | $$  /$$$$$$$| $$               | $$| $$  \ $$| $$$$$$$$
   | $$   | $$| $$               | $$ /$$__  $$| $$               | $$| $$  | $$| $$_____/
   | $$   | $$|  $$$$$$$         | $$|  $$$$$$$|  $$$$$$$         | $$|  $$$$$$/|  $$$$$$$
   |__/   |__/ \_______/         |__/ \_______/ \_______/         |__/ \______/  \_______/
                                                                                          
                                                                                          
                                                                                          
"""
def main():
    
    game = TicTacToeGame()
    players = [
        Player("X"),
        AIRandomPlayer("O")
    ]
    print(WELCOME_TEXT)
    print("TIC-TAC-TOE!")
    while True: 
        for player in players:
            print("Input next move in col, row (Ex: 1,0)")
            row, col = player.get_move(game)

            game.mark_board(player.mark, row, col)
            game.print_board()
            
            if game.check_win(player.mark):
                print(f"Player {player.mark} wins!!!")
                print("Lets PLay Again!")
                game.reset_board()
                break
            
            elif not game.get_available_spaces():
                game.print_board()
                print("its a draw!")
                game.reset_board()
                print("Game Reset")
                break



 # Run the game
main()