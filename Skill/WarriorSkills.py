from Skill.Skill import *
from effect.RL_effect import *
WARRIOR_SKILLS = {
    "S001": Skill("S001","Heavy Slash",1.5,2,
    [ArmorBreak(40)],
    "⚔",
    "Chém cực mạnh, có tỉ lệ phá giáp đối thủ."
),

"S002": Skill("S002","Shield Bash",0.9,3,
    [Stun(45)],
    "🛡",
    "Đập mạnh bằng khiên, có thể làm choáng."
),

"S003": Skill("S003","Berserk",1.2,4,
    [AT_Buff(),Fear(35)],
    "🪓",
    "Hi sinh lý trí để tăng sức mạnh, khiến kẻ địch sợ hãi."
),

"S004": Skill("S004","Flaming Strike",1.3,3,
    [Fire(55)],
    "🔥",
    "Bao phủ lưỡi kiếm bằng lửa thiêu đốt kẻ địch."
),

"S005": Skill("S005","Execution",2.2,5,
    [],
    "💀",
    "Đòn kết liễu với lượng sát thương cực lớn."
),

"S006": Skill("S006","Whirlwind",1.1,3,
    [Bleed(45)],
    "🌪",
    "Xoay vũ khí tấn công liên tục, gây chảy máu."
),

"S007": Skill("S007","Charge",1.4,4,
    [Stun(30)],
    "⚡",
    "Lao thẳng vào mục tiêu với tốc độ cao."
),

"S008": Skill("S008","Blood Slash",1.2,3,
    [Bleed(60)],
    "🩸",
    "Vết chém sâu khiến đối thủ mất máu liên tục."
),

"S009": Skill("S009","War Cry",0.8,4,
    [AT_Buff(),DF_Buff()],
    "📣",
    "Tiếng gầm chiến trận tăng sức mạnh và phòng thủ."
),

"S010": Skill("S010","Doom Blade",1.6,5,
    [Curse(45)],
    "☠",
    "Lưỡi kiếm bị nguyền rủa, làm suy yếu đối thủ."
),
}