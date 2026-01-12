import random

def play_alone_game():
    play_alone = (input("Hello, are you playing solo? (y/n)")).lower()
    if play_alone == "y":
        print("\nOK you now play against the computer: Boot  ")
    elif play_alone == "n":
        print("\nok so play with your friend :(...")
    else:
        print("\nSorry I didn't understand that place type (y/n)")
        return play_alone_game()
    return play_alone

def boot_player(board,computer_symbol):
    empty_place = [i for i, spot in enumerate(board) if spot == "-"]
    choice = random.choice(empty_place)
    board[choice] = computer_symbol
    print(f"the Boot {choice + 1} in position")
    return board


def choose_player(play_alone):
    player1_name = input("\nHello Player1 please enter your name:")

    if play_alone == "n":
        player2_name = input("Hello Player2 please enter your name:")
    else:
        player2_name = "Boot"

    tools = ["X", "O"]
    player1_symbol = random.choice(tools)
    print(f"\n{player1_name} symbol is:", player1_symbol)
    if player1_symbol == "X":
        player2_symbol = "O"
    else:
        player2_symbol = "X"


    return player1_name, player1_symbol, player2_name, player2_symbol



def prepare_deck():
    board = ["-", "-", "-",
             "-", "-", "-",
             "-", "-", "-"]
    return board


def print_board(board):
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])


def choose_square(board, current_player_name,current_player_symbol):
    while True:
        try:
            player_input = int(input(f"{current_player_name}'s turn, Enter number from 1 to 9: "))
            if player_input >= 1 and player_input <= 9 and board[player_input - 1] == "-":
                board[player_input - 1] = current_player_symbol
                break
            else:
                if player_input < 1 or player_input > 9:
                    print("Invalid input, please enter a number from 1 to 9")
                else:
                    print("Ooops! that place is already taken")

        except ValueError:
            print("Invalid input, please enter a number from 1 to 9")
            continue


def winner_check(board,symbol):
    if board[0] == symbol and board[1] == symbol and board[2] == symbol:
        return True
    if board[3] == symbol and board[4] == symbol and board[5] == symbol:
        return True
    if board[6] == symbol and board[7] == symbol and board[8] == symbol:
        return True
    if board[0] == symbol and board[3] == symbol and board[6] == symbol:
        return True
    if board[1] == symbol and board[4] == symbol and board[7] == symbol:
        return True
    if board[2] == symbol and board[5] == symbol and board[8] == symbol:
        return True
    if board[0] == symbol and board[4] == symbol and board[8] == symbol:
        return True
    if board[2] == symbol and board[4] == symbol and board[6] == symbol:
        return True
    return False


def game_run(board,winner_check,current_player_name,current_player_symbol,next_player_name,next_player_symbol,):
    run_game = True
    while run_game:
        if current_player_name != "Boot":
            choose_square(board,current_player_name,current_player_symbol)
        else:
            boot_player(board,current_player_symbol)

        print_board(board)

        if winner_check(board, current_player_symbol):
            print(f"Congratulations, {current_player_name} you won!!")
            print(f"Better luck next round, {next_player_name}!")
            break

        elif "-" not in board:
            print("  Oh Oh it's a Draw!")
            print("maybe one of you win next round!")
            run_game = False
            break

        current_player_name, next_player_name = next_player_name, current_player_name
        current_player_symbol, next_player_symbol = next_player_symbol, current_player_symbol


def play_game():
    print("\nWelcome to Tic Tac Toe!")
    alone = play_alone_game()

    board = prepare_deck()

    player1_name, player1_symbol, player2_name, player2_symbol = choose_player(alone)

    if random.choice([True,False]):
        player1_name, player2_name = player2_name, player1_name
        player1_symbol, player2_symbol = player2_symbol, player1_symbol


    current_player_name = player1_name
    current_player_symbol = player1_symbol
    next_player_name = player2_name
    next_player_symbol = player2_symbol

    game_run(board, winner_check, current_player_name, current_player_symbol, next_player_name, next_player_symbol)


def start_game():
    while True:
        play_game()
        play_again = input("\nWould you like to play again? (y/n)").lower()
        if  play_again == "n":
            break
    print("\nThank you for playing!, Game ended")


if __name__ == '__main__':

    start_game()