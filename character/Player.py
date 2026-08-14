from .character import character
from weapon.weapon import weapon
from Skill.All_Skill import*
from Item.data_item import ITEMS_DICT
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

    def add_Item(self, Item, conwt = 1):
        if Item in self.Item:
            self.Item[Item] += conwt
        else:
            self.Item[Item] = 1
    def use_item(self, item_id):
        if item_id not in self.Item:
            print("❌ Bạn không có Item này!")
            return False
        item = ITEMS_DICT.get(item_id)
        if item is None:
            print("❌ Item không tồn tại!")
            return False

        # Thử sử dụng Item
        success = item.use(self)

        # Item không dùng được
        if not success:
            return False

        # Trừ số lượng
        self.Item[item_id] -= 1

        # Hết Item → xoá khỏi Inventory
        if self.Item[item_id] <= 0:
            del self.Item[item_id]

        print(f"✅ Đã sử dụng {item._Name}")

        return True
    def remove_effect(self, effect_name):
        for effect in self.Buff:
            if effect._Name == effect_name:
                self.Buff.remove(effect)
                print(f"✨ Đã loại bỏ {effect._Name}!")
                return True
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