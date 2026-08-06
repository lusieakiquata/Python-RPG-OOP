from weapon.weapon import weapon 
from effect.RL_effect import *
WEAPONS = [

    # =========================
    # ⭐ COMMON
    # =========================
    weapon("⚔ Iron Sword",         0, 18, 8,  0,  5, 1),
    weapon("🏹 Hunter Bow",        10, 15, 2, 20,  8, 1),
    weapon("🪄 Apprentice Staff",  20, 12, 8,  5,  3, 1),
    weapon("🗡 Bronze Dagger",      0, 16, 2, 15, 12, 1),
    weapon("🔱 Wooden Spear",       5, 17, 5,  8,  5, 1),
    weapon("🪓 Rust Axe",          20, 20, 3,-10,  2, 1),
    weapon("🔨 Stone Hammer",      30, 18,10,-15,  0, 1),
    weapon("🏹 Oak Bow",            5, 16, 0, 18, 10, 1),
    weapon("🪄 Mystic Wand",       15, 15, 6,  5,  5, 1),
    weapon("⚔ Short Sword",        0, 17, 7,  5,  6, 1),

    # =========================
    # ⭐⭐ RARE
    # =========================
    weapon("⚔ Knight Blade",      20, 22,12,-5,  8,2,[DF_Buff()]),
    weapon("🏹 Wind Bow",           0, 20, 0,25, 12,2,[SPD_Buff()]),
    weapon("🗡 Assassin Dagger",    0, 22, 0,30, 18,2,[Fire()]),
    weapon("🔱 Freeze Spear",      15, 22, 6,10, 10,2,[Freeze()]),
    weapon("🔨 Guardian Hammer",   50, 20,18,-10, 3,2,[DF_Buff()]),
    weapon("🪄 Forest Staff",      30, 18,10,10,  8,2,[Regen()]),
    weapon("⚔ Flame Saber",       10, 24, 5, 5, 10,2,[Fire()]),
    weapon("🗡 Venom Knife",        0, 20, 2,20, 15,2,[Poison()]),
    weapon("🏹 Falcon Bow",         5, 21, 2,22, 15,2,[SPD_Buff()]),
    weapon("🪓 War Axe",           40, 24, 5,-15, 5,2,[AT_Buff()]),

    # =========================
    # ⭐⭐⭐ EPIC
    # =========================
    weapon("🪓 Heavy Axe",         50,35, 5,-15, 5,3,[ArmorBreak(),AT_Buff()]),
    weapon("🪄 Holy Staff",        60,20,15,  0, 8,3,[AT_Buff(),DF_Buff()]),
    weapon("⚔ Shadow Blade",      25,30, 5,18,18,3,[Fire(),SPD_Buff()]),
    weapon("🏹 Thunder Bow",       15,30, 0,30,20,3,[SPD_Buff(),AT_Buff()]),
    weapon("🔮 Crystal Wand",      50,25,15, 5,10,3,[Freeze(),DF_Buff()]),
    weapon("🗡 Blood Fang",        30,32, 5,15,18,3,[LifeSteal(),Bleed()]),
    weapon("🔱 Storm Spear",       25,30,10,15,15,3,[SPD_Buff(),ArmorBreak()]),
    weapon("🪓 Berserker Axe",     60,38, 0,-20,10,3,[AT_Buff(),Fear()]),

    # =========================
    # ⭐⭐⭐⭐ LEGENDARY
    # =========================
    weapon("🐉 Dragon Slayer",     80,42,20,-10,15,4,[Fire(),ArmorBreak()]),
    weapon("🔥 Phoenix Blade",     70,40,15,15,18,4,[Fire(),AT_Buff()]),
    weapon("❄ Frost Reaper",       60,38,18,10,18,4,[Freeze(),ArmorBreak()]),
    weapon("⚡ Thunder Hammer",    90,45,15,-20,10,4,[AT_Buff(),SPD_Buff()]),
    weapon("🌑 Dark Scythe",       70,40,10,20,22,4,[Fire(),SPD_Buff()]),
    weapon("☠ Doom Blade",         70,42,10,15,20,4,[Curse(),ArmorBreak()]),
    weapon("🌪 Tempest Bow",       50,40, 5,35,25,4,[SPD_Buff(),DoubleAttack()]),

    # =========================
    # ⭐⭐⭐⭐⭐ MYTHIC
    # =========================
    weapon("👑 Excalibur",        100,50,25,10,25,5,[AT_Buff(),DF_Buff(),SPD_Buff()]),
    weapon("🌌 Blade of Eternity",120,55,30,15,30,5,[Fire(),ArmorBreak(),SPD_Buff()]),
    weapon("💀 Soul Reaver",      110,52,20,20,30,5,[Fire(),AT_Buff(),LifeSteal()]),
    weapon("🌠 Celestial Bow",     80,45,10,40,35,5,[SPD_Buff(),Freeze(),DoubleAttack()]),
    weapon("🔱 Poseidon's Trident",100,48,25,20,25,5,[Freeze(),DF_Buff(),ArmorBreak()])
]