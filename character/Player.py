from .character import character
from weapon.weapon import weapon
from Skill.All_Skill import*
class Player(character):
    def __init__(self, Name, hp, MaxHP, attack, defense, speed, crit ):
        super().__init__(Name, hp, MaxHP, attack, defense, speed, crit )
        self.inventory = []
        self._exp = 0
        self._level = 1
        self._gold = 1000
        self._weapon = weapon("0000","tay dam", 0 , 0 ,0, 0 , 0 , 1)
    def gain_exp(self, EXP):
        self._exp += EXP
        if self._exp >= 100:
            self.Level_up()
            return 1
        return 0
    def gain_gold(self, gold):
        self._gold += gold
    def Level_up(self):
        self._level += 1
        self._exp = 0
        self._HP += 10
        self._MaxHP += 10
        self._AT += 10
        self._DF += 5
        self._SPD += 7
        tree = SKILL_TREE[self._Role]
        if self._level in tree:
            for id in tree[self._level]:
                self.learn_skill(
                    ALL_SKILLS[id]
                )
    def remove_weapon(self,weaponold):
        self._MaxHP -= weaponold._hp_bonus
        self._AT -= weaponold._attack_bonus
        self._DF -= weaponold._defense_bonus
        self._SPD -= weaponold._speed_bonus
        self._crit -= weaponold._crit_bonus
        self.inventory.append(weaponold)
        for Skill in weaponold._Skill:
            self.remove_skill(ALL_SKILLS[Skill])
        self._weapon = weapon("1111", "None", 0 , 0 ,0, 0, 0, 0)

    def equip_weapon(self,weapon):
        self.remove_weapon(self._weapon)
        self._MaxHP += weapon._hp_bonus
        self._AT += weapon._attack_bonus
        self._DF += weapon._defense_bonus
        self._SPD += weapon._speed_bonus
        self._crit += weapon._crit_bonus
        self._weapon = weapon
        for Skill in weapon._Skill:
            self.learn_skill(ALL_SKILLS[Skill])
    
    def learn_skill(self, skill):
        if skill not in self._skill:
            self._skill.append(skill)
    def remove_skill(self, skill):
        if skill in self._skill:
            self._skill.remove(skill)
    def show_skill(self):
        pass
    def show_info(self):
        print(f"❤️  HP   : {self._MaxHP}")
        print(f"⚔️  ATK  : {self._AT}")
        print(f"🛡️  DEF  : {self._DF}")
        print(f"⚡ SPD  : {self._SPD}")
        print(f"💥 Crit : {self._SPD * 100 } % ")