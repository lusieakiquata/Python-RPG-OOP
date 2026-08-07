from Skill.Skill import *
from effect.RL_effect import *
SKILL_SP ={
"S301" : Skill(
    "S301",
    "Holy Judgment",
    2.8,
    6,
    [
        ArmorBreak(100),
        Stun(70)
    ],
    "👑",
    "Phán quyết thiêng liêng giáng xuống kẻ địch."
),
"S302" : Skill(
    "S302",
    "Eternal Slash",
    3.0,
    6,
    [
        Fire(100),
        ArmorBreak(100)
    ],
    "🌌",
    "Nhát chém xé toạc không gian và thiêu đốt mục tiêu."
),
"S303": Skill(
    "S303",
    "Soul Harvest",
    2.6,
    5,
    [
        Bleed(100),
        Curse(100)
    ],
    "💀",
    "Thu hoạch linh hồn và nguyền rủa kẻ địch."
),
"S305":Skill(
    "S305",
    "Wrath of Poseidon",
    2.8,
    6,
    [
        Freeze(100),
        ArmorBreak(100)
    ],
    "🌊",
    "Triệu hồi cơn thịnh nộ của Poseidon nhấn chìm kẻ địch."
),
"S304": Skill(
    "S304",
    "Starfall Barrage",
    2.5,
    5,
    [
        Freeze(100),
        DoubleAttack()
    ],
    "🌠",
    "Mưa sao băng đóng băng mọi mục tiêu."
),

}