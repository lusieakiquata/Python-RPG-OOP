from weapon.weapon import weapon 
from effect.RL_effect import *
from Skill.All_Skill import *
WEAPONS = [

    # =========================
    # SYSTEM
    # =========================
    weapon("0000", "👊 Tay Đấm",           0,   0,  0,  0,  0, 1),
    weapon("1111", "🚫 None",              0,   0,  0,  0,  0, 0),
    weapon("2222", "🏹 Hunter Bow",       10,  15,  5, 10,  0, 1),
    weapon("3333", "🪄 Apprentice Staff", 15,  12,  5,  5,  0, 1),
    weapon("4444", "🗡 Iron Sword",        0,  15,  5,  0,  0, 1),

    # =========================
    # ⭐ COMMON
    # =========================
    weapon("0001", "⚔ Iron Sword",         0, 18,  8,   0,  5, 1),
    weapon("0002", "🏹 Hunter Bow",        10, 15,  2,  20,  8, 1),
    weapon("0003", "🪄 Apprentice Staff",  20, 12,  8,   5,  3, 1),
    weapon("0004", "🗡 Bronze Dagger",      0, 16,  2,  15, 12, 1),
    weapon("0005", "🔱 Wooden Spear",       5, 17,  5,   8,  5, 1),
    weapon("0006", "🪓 Rust Axe",          20, 20,  3, -10,  2, 1),
    weapon("0007", "🔨 Stone Hammer",      30, 18, 10, -15,  0, 1),
    weapon("0008", "🏹 Oak Bow",            5, 16,  0,  18, 10, 1),
    weapon("0009", "🪄 Mystic Wand",       15, 15,  6,   5,  5, 1),
    weapon("0010", "⚔ Short Sword",        0, 17,  7,   5,  6, 1),

    # =========================
    # ⭐⭐ RARE
    # =========================
    weapon("0011", "⚔ Knight Blade",      20, 22, 12, -5,  8, 2,
           passive=[DF_Buff()]),

    weapon("0012", "🏹 Wind Bow",           0, 20,  0, 25, 12, 2,
           passive=[SPD_Buff()]),

    weapon("0013", "🗡 Assassin Dagger",    0, 22,  0, 30, 18, 2,
           on_hit=[Poison(50)]),

    weapon("0014", "🔱 Freeze Spear",      15, 22,  6, 10, 10, 2,
           on_hit=[Freeze(40)]),

    weapon("0015", "🔨 Guardian Hammer",   50, 20, 18,-10,  3, 2,
           passive=[Shield()]),

    weapon("0016", "🪄 Forest Staff",      30, 18, 10, 10,  8, 2,
           passive=[Regen()]),

    weapon("0017", "⚔ Flame Saber",       10, 24,  5,  5, 10, 2,
           on_hit=[Fire(40)]),

    weapon("0018", "🗡 Venom Knife",        0, 20,  2, 20, 15, 2,
           on_hit=[Poison(50)]),

    weapon("0019", "🏹 Falcon Bow",         5, 21,  2, 22, 15, 2,
           passive=[Crit_Buff()]),

    weapon("0020", "🪓 War Axe",           40, 24,  5,-15,  5, 2,
           passive=[AT_Buff()]),

    # =========================
    # ⭐⭐⭐ EPIC
    # =========================
    weapon("0021", "🪓 Heavy Axe",         50, 35,  5,-15,  5, 3,
           passive=[AT_Buff()],
           on_hit=[ArmorBreak(50)]),

    weapon("0022", "🪄 Holy Staff",        60, 20, 15,  0,  8, 3,
           passive=[AT_Buff(), DF_Buff()]),

    weapon("0023", "⚔ Shadow Blade",      25, 30,  5, 18, 18, 3,
           passive=[SPD_Buff()],
           on_hit=[Fire(50)]),

    weapon("0024", "🏹 Thunder Bow",       15, 30,  0, 30, 20, 3,
           passive=[SPD_Buff(), Crit_Buff()]),

    weapon("0025", "🔮 Crystal Wand",      50, 25, 15,  5, 10, 3,
           passive=[DF_Buff()],
           on_hit=[Freeze(50)]),

    weapon("0026", "🗡 Blood Fang",        30, 32,  5, 15, 18, 3,
           passive=[LifeSteal()],
           on_hit=[Bleed(70)]),

    weapon("0027", "🔱 Storm Spear",       25, 30, 10, 15, 15, 3,
           passive=[SPD_Buff()],
           on_hit=[ArmorBreak(50)]),

    weapon("0028", "🪓 Berserker Axe",     60, 38,  0,-20, 10, 3,
           passive=[AT_Buff()],
           on_hit=[Fear(50)]),

    # =========================
    # ⭐⭐⭐⭐ LEGENDARY
    # =========================
    weapon("0029", "🐉 Dragon Slayer",     80, 42, 20,-10, 15, 4,
           passive=[AT_Buff()],
           on_hit=[Fire(60), ArmorBreak(60)]),

    weapon("0030", "🔥 Phoenix Blade",     70, 40, 15, 15, 18, 4,
           passive=[Regen()],
           on_hit=[Fire(60)]),

    weapon("0031", "❄ Frost Reaper",       60, 38, 18, 10, 18, 4,
           passive=[Crit_Buff()],
           on_hit=[Freeze(60), ArmorBreak(60)]),

    weapon("0032", "⚡ Thunder Hammer",     90, 45, 15,-20, 10, 4,
           passive=[AT_Buff(), SPD_Buff()]),

    weapon("0033", "🌑 Dark Scythe",        70, 40, 10, 20, 22, 4,
           passive=[LifeSteal()],
           on_hit=[Fire(60)]),

    weapon("0034", "☠ Doom Blade",         70, 42, 10, 15, 20, 4,
           passive=[Crit_Buff()],
           on_hit=[Curse(60)]),

    weapon("0035", "🌪 Tempest Bow",        50, 40,  5, 35, 25, 4,
           passive=[SPD_Buff(),DoubleAttack()],
           on_hit=[]),

    # =========================
    # ⭐⭐⭐⭐⭐ MYTHIC
    # =========================
 weapon(
    "0036",
    "👑 Excalibur",
    100, 50, 25, 10, 25, 5,

    passive=[
        AT_Buff(),
        DF_Buff(),
        SPD_Buff(),
        DoubleAttack()
    ],

    on_hit=[

    ],

    Skill=[
        "S301"      # ⚔ Holy Judgment
    ]
),

weapon(
    "0037",
    "🌌 Blade of Eternity",
    120, 55, 30, 15, 30, 5,

    passive=[
        SPD_Buff(),
        Crit_Buff()
    ],

    on_hit=[
        Fire(70),
        ArmorBreak(70)
    ],

    Skill=[
        "S302"      # 🌌 Eternal Slash
    ]
),

weapon(
    "0038",
    "💀 Soul Reaver",
    110, 52, 20, 20, 30, 5,

    passive=[
        LifeSteal(),
        AT_Buff()
    ],

    on_hit=[
        Fire(70),
        Bleed(90)
    ],

    Skill=[
        "S303"      # 💀 Soul Harvest
    ]
),

weapon(
    "0039",
    "🌠 Celestial Bow",
    80, 45, 10, 40, 35, 5,

    passive=[
        SPD_Buff(),
        Crit_Buff(),
        DoubleAttack()
    ],

    on_hit=[
        Freeze(70),
    ],

    Skill=[
        "S304"      # 🌠 Starfall Barrage
    ]
),

weapon(
    "0040",
    "🔱 Poseidon's Trident",
    100, 48, 25, 20, 25, 5,

    passive=[
        DF_Buff(),
        Regen()
    ],

    on_hit=[
        Freeze(70),
        ArmorBreak(70)
    ],

    Skill=[
        "S305"      # 🌊 Wrath of Poseidon
    ]
),
]
WEAPON_DICT = {
w._ID: w
for w in WEAPONS
}