from .character import character
from weapon.weapon import weapon
class Goblin(character):
    def __init__(self):
        super().__init__(
            "Goblin",
            60,
            60,
            15,
            15,
            40,
            10
        )
        self._weapon = weapon("0000","tay dam", 0 , 0 ,0, 0 , 0 , 1)
        self._exp = 30
        self._gold = 100
    def show_info(self):
            print(f"❤️  HP   : {self._MaxHP}")
            print(f"⚔️  ATK  : {self._AT}")
            print(f"🛡️  DEF  : {self._DF}")
            print(f"⚡ SPD  : {self._SPD}")
class Wolf(character):
    def __init__(self):
        super().__init__(
            "Con Soi Hoang Da",
            50,
            50,
            20,
            12,
            60,
            15
        )
        self._weapon = weapon("0000","tay dam", 0 , 0 ,0, 0 , 0 , 1)
        self._exp = 35
        self._gold = 70
    def show_info(self):
            print(f"❤️  HP   : {self._MaxHP}")
            print(f"⚔️  ATK  : {self._AT}")
            print(f"🛡️  DEF  : {self._DF}")
            print(f"⚡ SPD  : {self._SPD}")
class Skeleton(character):
    def __init__(self):
        super().__init__(
            "Bo xuong kho",
            80,
            80,
            18,
            20,
            35,
            20
        )
        self._weapon = weapon("0000","tay dam", 0 , 0 ,0, 0 , 0 , 1)
        self._exp = 40
        self._gold = 80
    def show_info(self):
            print(f"❤️  HP   : {self._MaxHP}")
            print(f"⚔️  ATK  : {self._AT}")
            print(f"🛡️  DEF  : {self._DF}")
            print(f"⚡ SPD  : {self._SPD}")
    
    
    