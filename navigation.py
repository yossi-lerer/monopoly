def main_menu():
    pass

def ask_buy_property(property):
    while True:
        ask = input(f"Buy {property['name']} for {property['price']} NIS? [y/n]: ")
        if ask == "y":
            return True
        if ask == "n":
            return False
        

def ask_rolling_dice():
    input("Press Enter to roll")