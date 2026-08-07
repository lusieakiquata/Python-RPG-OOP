from Skill.All_Skill import ALL_SKILLS
class weapon:
    def __init__(self, ID, name, hp_bonus, attack_bonus, defense_bonus, speed_bonus, crit, rare, passive=None, on_hit=None, Skill = None):
        self._ID = ID
        self._name = name
        self._hp_bonus = hp_bonus
        self._attack_bonus = attack_bonus
        self._defense_bonus = defense_bonus
        self._speed_bonus = speed_bonus
        self._crit_bonus = crit 
        self._rare = rare
        self._passive = passive or []
        self._on_hit = on_hit or []
        self._Skill = Skill or []
    RARE = {
    0:" Lo cac ",
    1: "\033[37m⚪ Common\033[0m",
    2: "\033[34m🔵 Rare\033[0m",
    3: "\033[35m🟣 Epic\033[0m",
    4: "\033[33m🟠 Legendary\033[0m",
    5: "\033[31m🔴 Mythic\033[0m"
    }
    def show_info(self):
        print("=" * 10)
        print(f" Weapon : {self._name}")
        print(f"   Rare   :{self.RARE[self._rare]} ")
        print("=" * 10)
    def show_info_chitiet(self):
        print("=" * 10)
        print(f" Weapon : {self._name}")
        print(f"   Rare   :{self.RARE[self._rare]} ")
        print("=" * 10)
        print(f"❤️ HP   : +{self._hp_bonus}")
        print(f"⚔️ ATK  : +{self._attack_bonus}")
        print(f"🛡️ DEF  : +{self._defense_bonus}")
        print(f"⚡ SPD  : +{self._speed_bonus}")
        if self._on_hit:
            print("✨\033[31m Effects [on_hit]: \033[0m")
            for effect in self._on_hit:
                print(f"   • {effect._chance} % {effect.show_info()} {effect._icon}")
        else:
            print("✨ Effects: None")
        if self._passive:
            print("✨\033[92m Effects [passive]: \033[0m")
            for effect in self._passive:
                print(f"   • {effect.show_info()} {effect._icon}")
        else:
            print("✨ Effects: None")
        if self._Skill:
            print("[Skill]: ")
            for Skill in self._Skill:
                ALL_SKILLS[Skill].show_info()
                print("===============")
        