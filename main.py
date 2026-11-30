from board import create_board
from game_logic import create_player, rolling_dice, progressing_steps, transfer_property_owner, money_transfer, process_property
from navigation import ask_rolling_dice, ask_buy_property
from game_validate import is_property_free, is_there_enough_money

def main():
    print("=== Monopoly ===")
    board = create_board()
    player_one = create_player(1, input('enter name for player one'))
    second_player = create_player(2, input('enter name for player tow'))
    game_pot = {'balance': 0}
    players = [player_one, second_player]
    i = 0
   
    while True:
        print(f"\n{players[i]['name']} turn | Balance: {players[i]['balance']} NIS")
        ask_rolling_dice()
        dice = rolling_dice()
        step = progressing_steps(board, (dice[0] + dice[1]), players[i])
        print(f"Dice: {dice[0]} + {dice[1]} = {dice[0] + dice[1]} | Landed on: {step['name']}")
        if step['type'] == "property":
            process_property(board, players, step, game_pot, i)
        elif step['type'] == "tax":
            money_transfer(players[i], game_pot, step['amount'])
        elif step['type'] == "parking":
            print("free parking")
        elif step['type'] == "start":
            money_transfer(game_pot, players[i], 200)
        
        if players[i]['balance'] < 0:
            print("won")
            return

        i = 1 if i == 0 else  0 

if __name__ == "__main__":
    main()