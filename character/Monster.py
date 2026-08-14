from character.character import character
from weapon.weapon import weapon


class Monster(character):

    def __init__(
        self,
        ID,
        Name,
        HP,
        ATK,
        DEF,
        SPD,
        Crit,
        EXP,
        Gold,
        Skill=None,
        Drop=None,
        Weapon=None
    ):

        super().__init__(
            Name,
            HP,
            HP,
            ATK,
            DEF,
            SPD,
            Crit
        )

        self._ID = ID
        self._exp = EXP
        self._gold = Gold

        self.Skill = Skill or []
        self._Drop = Drop or []

        self._weapon = Weapon or weapon(
            "0000",
            "tay dam",
            0, 0, 0, 0, 0, 1
        )

    def show_info(self):

        print(f"👹 {self._Name}")
        print(f"❤️  HP   : {self._HP}/{self._MaxHP}")
        print(f"⚔️  ATK  : {self._AT}")
        print(f"🛡️  DEF  : {self._DF}")
        print(f"⚡ SPD  : {self._SPD}")
        print(f"💥 Crit : {self._crit}%")
        print(f"✨ EXP  : {self._exp}")
        print(f"💰 Gold : {self._gold}")