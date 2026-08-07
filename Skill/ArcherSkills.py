from Skill.Skill import *
from effect.RL_effect import *
# ==========================================================
# 🏹 ARCHER
# ==========================================================
ARCHER_SKILLS = {
"S101": Skill("S101","Power Shot",1.6,2,
    [],
    "🏹",
    "Bắn ra mũi tên với lực cực mạnh."
),

"S102": Skill("S102","Rapid Shot",0.8,2,
    [DoubleAttack()],
    "💨",
    "Bắn liên tiếp hai phát trong chớp mắt."
),

"S103": Skill("S103","Piercing Arrow",1.3,3,
    [ArmorBreak(50)],
    "🎯",
    "Mũi tên xuyên giáp, làm giảm phòng thủ."
),

"S104": Skill("S104","Poison Arrow",1.1,3,
    [Poison(60)],
    "☠",
    "Tẩm độc lên mũi tên, đầu độc mục tiêu."
),

"S105": Skill("S105","Ice Arrow",1.1,4,
    [Freeze(45)],
    "❄",
    "Mũi tên băng làm đóng băng đối thủ."
),

"S106": Skill("S106","Thunder Arrow",1.4,4,
    [Stun(40)],
    "⚡",
    "Triệu hồi tia sét lên mũi tên."
),

"S107": Skill("S107","Wind Step",0.8,4,
    [SPD_Buff()],
    "🌪",
    "Nhẹ như gió, tăng tốc độ di chuyển."
),

"S108": Skill("S108","Shadow Shot",1.5,4,
    [Blind(50)],
    "🌑",
    "Bắn từ trong bóng tối khiến đối thủ mất tầm nhìn."
),

"S109": Skill("S109","Bloody Rain",1.0,5,
    [Bleed(60)],
    "🩸",
    "Mưa tên phủ kín chiến trường."
),

"S110": Skill("S110","Sniper",2.3,6,
    [Crit_Buff()],
    "⭐",
    "Ngắm bắn chính xác tuyệt đối, tăng tỉ lệ chí mạng."
),

}