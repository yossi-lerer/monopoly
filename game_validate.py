def is_property_free(property):
    if property["owner"] == None:
        return True
    return False

def is_there_enough_money(player, amount):
    if player['balance'] - amount >= 0:
        return True
    else:
        return False

def validate_name():
    pass