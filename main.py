from game_logic import rolling_dice, progressing_steps, money_transfer, process_property, config
from navigation import ask_rolling_dice

def main():
    board, game_pot, players = config()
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