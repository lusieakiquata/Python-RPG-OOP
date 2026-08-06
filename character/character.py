class character:
    def __init__(self,Name, hp, MaxHP, attack, defense, speed):
        self._Name = Name
        self._HP = hp
        self._MaxHP = MaxHP
        self._AT = attack
        self._DF = defense
        self._SPD = speed
    def HP_DOWN(self, dame):
        self._HP = max(self._HP - max(dame - self._DF , 0 ), 0)
        return max(dame - self._DF , 0 )
    def Hp_UP(self, heal):
        self._HP = min(self._HP + heal, self._MaxHP)