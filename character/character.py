class character:
    def __init__(self,Name, hp, MaxHP, attack, defense, speed, crit):
        self._Name = Name
        self._HP = hp
        self._MaxHP = MaxHP
        self._AT = attack
        self._DF = defense
        self._SPD = speed
        self._crit = crit
        self._skill = []
        self._crit_temp = None
        self._AT_temp = None
        self._DF_temp = None
        self._SPD_temp = None
        self.Buff = []
        self.Attack_EF = []
        self.Item = {}
        self._EF = {
        "Freeze": False,
        "Stun": False,
        "Silence": False,
        "Sleep": False,
        "Blind": False,
        "Fear": False,
        "Reflect": False,
        "Thorns": False,
        "Lifesteal": False,
        "Double_attack": False
        }

    def HP_DOWN(self, dame):
        self._HP = max(self._HP - dame, 0)
        return max(dame - self._DF , 0 )
    def HP_UP(self, heal):
        self._HP = min(self._HP + heal, self._MaxHP)
    def Learn_Skill(self, Skill):
        self.Skill.append(Skill)