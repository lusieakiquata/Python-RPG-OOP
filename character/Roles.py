from .Player import Player
from weapon.weapon import weapon
class Archer(Player):
    def __init__(self):
        super().__init__(
            Name = "Cung Thu",
            hp = 85,
            MaxHP = 85,
            attack = 24,
            defense = 10,
            speed = 20,
            crit = 30
        )
        self._Role = "Archer"
        self.inventory = [weapon("2222","Hunter Bow 🏹", 10, 15, 5, 10, 0, 1)]
    def show_info(self):
        print(f"🏹  {self._Name} 🏹")
        super().show_info()
        self.inventory[0].show_info()
    
class Mage(Player):
    def __init__(self):
        super().__init__(
            Name = "Phap Su",
            hp = 75,
            MaxHP = 75,
            attack = 28,
            defense = 8,
            speed = 15,
            crit = 15
        )
        self._Role ="Mage"
        self.inventory = [weapon("3333","Apprentice Staff 🪄", 15, 12, 5, 5, 0, 1)]
    def show_info(self):
            print(f"🪄  {self._Name} 🪄")
            super().show_info()
            self.inventory[0].show_info()
    
class Knight(Player):
    def __init__(self):
        super().__init__(
            Name = "Kiem si",
            hp = 100,
            MaxHP = 100,
            attack = 22,
            defense = 15,
            speed = 10,
            crit = 10
        )
        self._Role = "Knight"
        self.inventory = [weapon("4444","Iron Sword 🗡️", 0, 15, 5, 0, 0, 1)]
    def show_info(self):
            print(f"🗡️  {self._Name} 🗡️")
            super().show_info()
            self.inventory[0].show_info()
    