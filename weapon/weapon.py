class weapon:
    def __init__(self, ID, name, hp_bonus, attack_bonus, defense_bonus, speed_bonus, crit, rare, effects = None):
        self._ID = ID
        self._name = name
        self._hp_bonus = hp_bonus
        self._attack_bonus = attack_bonus
        self._defense_bonus = defense_bonus
        self._speed_bonus = speed_bonus
        self._crit_bonus = crit 
        self._rare = rare
        self._effects = effects
    RARE = {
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
        if self._effects:
            print("✨ Effects:")
            for effect in self._effects:
                print(f"   • {effect.show_info()}")
        else:
            print("✨ Effects: None")
        