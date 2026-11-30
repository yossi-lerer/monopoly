import random
from board import create_board
from game_validate import is_property_free, is_there_enough_money
from navigation import ask_buy_property

def config():
    print("=== Monopoly ===")
    board = create_board()
    player_one = create_player(1, input('enter name for player one'))
    second_player = create_player(2, input('enter name for player tow'))
    game_pot = {'balance': 0}
    players = [player_one, second_player]
    return  board, game_pot, players
    
def create_player(user_id, name):
    player = {
        "id": user_id,
        "name": name,
        "position": None,
        "balance": 1500,
        "history action": [],
        "is_active": True
    }   
    return player

def rolling_dice():
    first_dice = random.randint(1,6)
    second_dice = random.randint(1,6)
    return first_dice, second_dice

def progressing_steps(board, steps, player):
    if player["position"] != None:
        player["position"] += steps
        if len(board) == player["position"]:
            player["position"] = 0
        elif len(board) < player["position"]:
            player["position"] -= len(board) - 1
            money_transfer({'balance': 200}, player, 200)
            print("add 200 ils")
        return board[player["position"]]

    if player["position"] == None:
        player["position"] = steps
    else:
        player["position"] += steps
    return board[player["position"]]

def money_transfer(account_from, account_to, amount):
    account_from['balance'] -= amount
    account_to['balance'] += amount


def transfer_property_owner(board, property, player):
    property['owner'] = player['name']
    return board

def process_property(board, players, step, game_pot, i):
    if is_property_free(step):
        if is_there_enough_money(players[i], step['price']):
            if ask_buy_property(step):
                money_transfer(players[i], game_pot, step['price'])
                transfer_property_owner(board, step, players[i])
                print(f"{players[i]['name']} bought {step['name']}.")
        else:
            print("is there not enough money")
    else:
        money_transfer(players[i], players[0 if i == 1 else 1], step['rent'])
        print(f"{players[i]['name']} pay | Balance: {players[i]['balance']} NIS")
        print(f"{players[0 if i == 1 else 1]['name']} receive | Balance: {players[0 if i == 1 else 1]['balance']} NIS")
    
if __name__ == "__main__":
    print(progressing_steps(create_board(), rolling_dice()[0], add_new_player(2, "yossi")))