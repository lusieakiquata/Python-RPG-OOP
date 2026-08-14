from .Monster import Monster
from Skill.All_Skill import ALL_SKILLS
from Item.data_item import *

MONSTERS = [

    # =====================================================
    # 🟢 NORMAL
    # =====================================================

    Monster(
        "M0001",
        "🟢 Goblin",
        60, 15, 15, 40, 10,
        30, 100,
        Skill=[
            ALL_SKILLS["S001"]
        ],
        Drop={
            "IT0202": (60, 1, 2),   # Stone Fragment
            "IT0203": (35, 1, 2),   # Monster Bone
            "IT0201": (10, 1, 1)    # Iron Ore
        }
    ),

    Monster(
        "M0002",
        "🐺 Con Sói Hoang Dã",
        50, 20, 12, 60, 15,
        35, 70,
        Skill=[
            ALL_SKILLS["S002"]
        ],
        Drop={
            "IT0203": (65, 1, 2),   # Monster Bone
            "IT0204": (30, 1, 1),   # Monster Blood
            "IT0101": (15, 1, 1)    # Cooked Meat
        }
    ),

    Monster(
        "M0003",
        "💀 Bộ Xương Khô",
        80, 18, 20, 35, 20,
        40, 80,
        Skill=[
            ALL_SKILLS["S103"]
        ],
        Drop={
            "IT0203": (70, 1, 3),   # Monster Bone
            "IT0202": (35, 1, 2),   # Stone Fragment
            "IT0207": (10, 1, 1)    # Dark Fragment
        }
    ),

    Monster(
        "M0004",
        "🦇 Dơi Hang Động",
        45, 16, 8, 75, 20,
        30, 60,
        Skill=[
            ALL_SKILLS["S201"]
        ],
        Drop={
            "IT0202": (55, 1, 2),   # Stone Fragment
            "IT0204": (30, 1, 1),   # Monster Blood
            "IT0205": (5, 1, 1)     # Magic Crystal
        }
    ),

    Monster(
        "M0005",
        "🐗 Lợn Rừng",
        100, 24, 14, 35, 10,
        45, 90,
        Skill=[
            ALL_SKILLS["S001"]
        ],
        Drop={
            "IT0101": (75, 1, 2),   # Cooked Meat
            "IT0203": (40, 1, 2),   # Monster Bone
            "IT0204": (20, 1, 1)    # Monster Blood
        }
    ),

    Monster(
        "M0006",
        "🕷️ Nhện Độc",
        55, 18, 10, 55, 12,
        40, 85,
        Skill=[
            ALL_SKILLS["S006"]
        ],
        Drop={
            "IT0204": (65, 1, 2),   # Monster Blood
            "IT0207": (20, 1, 1),   # Dark Fragment
            "IT0004": (8, 1, 1)     # Antidote
        }
    ),


    # =====================================================
    # 🔵 ADVANCED
    # =====================================================

    Monster(
        "M0007",
        "🧌 Orc",
        140, 28, 22, 30, 8,
        65, 130,
        Skill=[
            ALL_SKILLS["S007"]
        ],
        Drop={
            "IT0201": (60, 1, 3),   # Iron Ore
            "IT0203": (55, 1, 3),   # Monster Bone
            "IT0204": (30, 1, 2),   # Monster Blood
            "IT0205": (10, 1, 1)    # Magic Crystal
        }
    ),

    Monster(
        "M0008",
        "🏹 Goblin Archer",
        75, 27, 10, 55, 18,
        60, 120,
        Skill=[
            ALL_SKILLS["S205"]
        ],
        Drop={
            "IT0202": (60, 1, 2),
            "IT0203": (40, 1, 2),
            "IT0205": (12, 1, 1)
        }
    ),

    Monster(
        "M0009",
        "🧙 Goblin Mage",
        65, 32, 8, 45, 15,
        70, 150,
        Skill=[
            ALL_SKILLS["S105"]
        ],
        Drop={
            "IT0205": (65, 1, 2),   # Magic Crystal
            "IT0207": (30, 1, 1),   # Dark Fragment
            "IT0202": (35, 1, 2)
        }
    ),

    Monster(
        "M0010",
        "🛡️ Dark Knight",
        180, 25, 30, 25, 12,
        90, 180,
        Skill=[
            ALL_SKILLS["S005"]
        ],
        Drop={
            "IT0201": (75, 1, 3),
            "IT0205": (35, 1, 2),
            "IT0206": (8, 1, 1)     # Dragon Scale
        }
    ),

    Monster(
        "M0011",
        "👻 Wraith",
        90, 30, 12, 65, 25,
        85, 170,
        Skill=[
            ALL_SKILLS["S101"]
        ],
        Drop={
            "IT0207": (70, 1, 2),   # Dark Fragment
            "IT0205": (40, 1, 2),   # Magic Crystal
            "IT0704": (8, 1, 1)     # Soul Fragment
        }
    ),

    Monster(
        "M0012",
        "🧟 Zombie",
        160, 22, 18, 20, 5,
        70, 120,
        Skill=[
            ALL_SKILLS["S102"]
        ],
        Drop={
            "IT0203": (80, 1, 3),
            "IT0204": (55, 1, 2),
            "IT0207": (15, 1, 1)
        }
    ),


    # =====================================================
    # 🔴 ELITE
    # =====================================================

    Monster(
        "M0013",
        "🔥 Flame Golem",
        300, 38, 35, 20, 8,
        150, 300,
        Skill=[
            ALL_SKILLS["S109"]
        ],
        Drop={
            "IT0201": (90, 2, 5),
            "IT0205": (65, 1, 3),
            "IT0206": (20, 1, 1),
            "IT0701": (5, 1, 1)     # Star Fragment
        }
    ),

    Monster(
        "M0014",
        "❄️ Frost Beast",
        250, 42, 25, 45, 15,
        160, 320,
        Skill=[
            ALL_SKILLS["S209"]
        ],
        Drop={
            "IT0205": (75, 1, 3),
            "IT0206": (25, 1, 1),
            "IT0006": (20, 1, 1),   # Ice Resistance Potion
            "IT0703": (5, 1, 1)      # Void Core
        }
    ),

    Monster(
        "M0015",
        "👹 Orc Berserker",
        220, 50, 18, 50, 20,
        180, 350,
        Skill=[
            ALL_SKILLS["S009"]
        ],
        Drop={
            "IT0201": (80, 2, 4),
            "IT0203": (65, 1, 3),
            "IT0206": (15, 1, 1),
            "IT0105": (20, 1, 1)    # Berserker Meat
        }
    ),

]
BOSS = Monster(
    "B0001",
    "🐉 Dragon Lord",
    1000,
    70,
    45,
    35,
    20,
    1000,
    3000,

    Skill=[
        ALL_SKILLS["S301"],
        ALL_SKILLS["S302"],
        ALL_SKILLS["S303"]
    ],

    Drop={
        "IT0206": (100, 2, 5),
        "IT0205": (80, 2, 4),
        "IT0703": (30, 1, 1),
        "IT0704": (15, 1, 1)
    }
)

MONSTER_DICT = {
    monster._ID: monster
    for monster in MONSTERS
}