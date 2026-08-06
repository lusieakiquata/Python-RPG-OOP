import random
from weapon.weapon import weapon
from effect.RL_effect import *
# 1 = Common
# 2 = Rare
# 3 = Epic
# 4 = Legendary
# 5 = Mythic

WEAPONS = [

    # ===== Common =====
    weapon("Iron Sword", 0, 15, 5, 0, 1),
    weapon("Hunter Bow", 10, 15, 5, 10, 1),
    weapon("Apprentice Staff", 15, 12, 5, 5, 1),
    weapon("Wooden Spear", 5, 14, 4, 5, 1),
    weapon("Bronze Dagger", 0, 16, 2, 8, 1),

    # ===== Rare =====
    weapon("Knight Blade", 20, 18, 10, -5, 2, [DF_Buff()]),
    weapon("Wind Bow", 0, 18, 0, 20, 2, [SPD_Buff()]),
    weapon("Assassin Dagger", 0, 20, 0, 30, 2, [Fire()]),
    weapon("Ice Spear", 10, 20, 5, 5, 2, [ICE()]),
    weapon("Guardian Hammer", 40, 18, 15, -10, 2, [DF_Buff()]),

    # ===== Epic =====
    weapon("Heavy Axe", 40, 30, 5, -15, 3, [ArmorBreak(), AT_Buff()]),
    weapon("Holy Staff", 50, 15, 10, 0, 3, [AT_Buff(), DF_Buff()]),
    weapon("Shadow Blade", 20, 28, 5, 15, 3, [Fire(), SPD_Buff()]),
    weapon("Thunder Bow", 10, 30, 0, 25, 3, [SPD_Buff(), AT_Buff()]),
    weapon("Crystal Wand", 40, 25, 10, 5, 3, [ICE(), DF_Buff()]),

    # ===== Legendary =====
    weapon("Dragon Slayer", 80, 40, 20, -10, 4,
           [Fire(), ArmorBreak()]),

    weapon("Phoenix Blade", 60, 38, 15, 15, 4,
           [Fire(), AT_Buff()]),

    weapon("Frost Reaper", 50, 36, 18, 10, 4,
           [ICE(), ArmorBreak()]),

    # ===== Mythic =====
    weapon("Excalibur", 100, 50, 25, 10, 5,
           [AT_Buff(), DF_Buff(), SPD_Buff()]),

    weapon("Blade of Eternity", 120, 55, 30, 15, 5,
           [Fire(), ArmorBreak(), SPD_Buff()])
]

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