from Skill.Skill import *
from effect.RL_effect import *
MAGE_SKILLS = {
    
# ==========================================================
# 🪄 MAGE
# ==========================================================

"S201": Skill("S201","Fire Ball",1.4,3,
    [Fire(65)],
    "🔥",
    "Phóng quả cầu lửa thiêu đốt kẻ địch."
),

"S202": Skill("S202","Blizzard",1.2,4,
    [Freeze(60)],
    "❄",
    "Bão tuyết đóng băng mọi mục tiêu."
),

"S203": Skill("S203","Lightning",1.5,4,
    [Stun(50)],
    "⚡",
    "Triệu hồi sét đánh từ trên trời."
),

"S204": Skill("S204","Curse",1.0,5,
    [Curse(70)],
    "☠",
    "Lời nguyền cổ xưa bào mòn sinh lực."
),

"S205": Skill("S205","Poison Cloud",1.0,4,
    [Poison(70)],
    "☣",
    "Tạo đám mây độc bao phủ khu vực."
),

"S206": Skill("S206","Sleep",0.8,5,
    [Sleep(55)],
    "💤",
    "Ru ngủ mục tiêu trong giây lát."
),

"S207": Skill("S207","Holy Blessing",0.8,5,
    [AT_Buff(),DF_Buff(),Regen()],
    "✨",
    "Ban phước giúp tăng sức mạnh và hồi phục."
),

"S208": Skill("S208","Magic Reflect",0.7,5,
    [Reflect()],
    "🪞",
    "Tạo lá chắn phản lại sát thương."
),

"S209": Skill("S209","Thorn Armor",0.8,5,
    [Thorns()],
    "🌵",
    "Lớp giáp gai khiến kẻ tấn công bị phản sát thương."
),

"S210": Skill("S210","Meteor",2.4,6,
    [Fire(70),ArmorBreak(50)],
    "☄",
    "Triệu hồi thiên thạch hủy diệt từ bầu trời."
),
}
