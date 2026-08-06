import random
from data.data_weapon.data_vukhi import*
# 1 = Common
# 2 = Rare
# 3 = Epic
# 4 = Legendary
# 5 = Mythic
RARITY_RATE = {
    1: 50,   # Common
    2: 30,   # Rare
    3: 15,   # Epic
    4: 4,    # Legendary
    5: 1     # Mythic
}

def roll_weapon():

    rarity = random.choices(
        population=[1,2,3,4,5],
        weights=[50,30,15,4,1],
        k=1
    )[0]

    weapon_list = [
        weapon
        for weapon in WEAPONS
        if weapon._rare == rarity
    ]

    return random.choice(weapon_list)