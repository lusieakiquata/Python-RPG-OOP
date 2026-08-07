from .effect import effect
import random
# ==========================
# DAMAGE OVER TIME
# ==========================

class Fire(effect):
    def __init__(self, chance=None):
        super().__init__("Burn", 3, "DoT", "End", "🔥")
        self._chance = chance

    def apply(self, target):
        target.HP_DOWN(int(target._MaxHP * 0.05))


class Poison(effect):
    def __init__(self, chance=None):
        super().__init__("Poison", 3, "DoT", "End", "☠")
        self._chance = chance

    def apply(self, target):
        target.HP_DOWN(int(target._MaxHP * 0.04))


class Bleed(effect):
    def __init__(self, chance=None):
        super().__init__("Bleed", 3, "DoT", "End", "🩸")
        self._chance = chance

    def apply(self, target):
        target.HP_DOWN(8)


class Curse(effect):
    def __init__(self, chance=None):
        super().__init__("Curse", 4, "DoT", "Begin", "🌑")
        self._chance = chance

    def apply(self, target):
        target.HP_DOWN(int(target._MaxHP * 0.02))
        target._AT_temp *= 0.9


# ==========================
# BUFF
# ==========================

class AT_Buff(effect):
    def __init__(self, chance=None):
        super().__init__("AT Buff", 3, "Buff", "Begin", "⚔")
        self._chance = chance

    def apply(self, target):
        target._AT_temp *= 1.2


class DF_Buff(effect):
    def __init__(self, chance=None):
        super().__init__("DEF Buff", 3, "Buff", "Begin", "🛡")
        self._chance = chance

    def apply(self, target):
        target._DF_temp *= 1.2


class SPD_Buff(effect):
    def __init__(self, chance=None):
        super().__init__("SPD Buff", 3, "Buff", "Begin", "⚡")
        self._chance = chance

    def apply(self, target):
        target._SPD_temp *= 1.2


class Crit_Buff(effect):
    def __init__(self, chance=None):
        super().__init__("Critical Buff", 3, "Buff", "Begin", "💥")
        self._chance = chance

    def apply(self, target):
        target._crit_temp += 20


class Regen(effect):
    def __init__(self, chance=None):
        super().__init__("Regeneration", 3, "Buff", "End", "💚")
        self._chance = chance

    def apply(self, target):
        target.HEAL(int(target._MaxHP * 0.05))


class Shield(effect):
    def __init__(self, chance=None):
        super().__init__("Shield", 2, "Buff", "Begin", "🛡")
        self._chance = chance

    def apply(self, target):
        target._DF_temp *= 1.3


# ==========================
# DEBUFF
# ==========================

class ArmorBreak(effect):
    def __init__(self, chance=None):
        super().__init__("Armor Break", 2, "Debuff", "Begin", "🪓")
        self._chance = chance

    def apply(self, target):
        target._DF_temp *= 0.8


class AT_Down(effect):
    def __init__(self, chance=None):
        super().__init__("AT Down", 3, "Debuff", "Begin", "📉")
        self._chance = chance

    def apply(self, target):
        target._AT_temp *= 0.8


class DF_Down(effect):
    def __init__(self, chance=None):
        super().__init__("DEF Down", 3, "Debuff", "Begin", "🛡")
        self._chance = chance

    def apply(self, target):
        target._DF_temp *= 0.8


class SPD_Down(effect):
    def __init__(self, chance=None):
        super().__init__("SPD Down", 3, "Debuff", "Begin", "🐌")
        self._chance = chance

    def apply(self, target):
        target._SPD_temp *= 0.8


class Weakness(effect):
    def __init__(self, chance=None):
        super().__init__("Weakness", 2, "Debuff", "Begin", "💀")
        self._chance = chance

    def apply(self, target):
        target._AT_temp *= 0.9
        target._DF_temp *= 0.9
        target._SPD_temp *= 0.9


class Fragile(effect):
    def __init__(self, chance=None):
        super().__init__("Fragile", 2, "Debuff", "Begin", "🪶")
        self._chance = chance

    def apply(self, target):
        target._DF_temp *= 0.6


# ==========================
# CONTROL
# ==========================

class Freeze(effect):
    def __init__(self, chance=None):
        super().__init__("Freeze", 1, "Control", "Begin", "❄")
        self._chance = chance

    def apply(self, target):
        target._EF["Freeze"] = True
        target._SPD_temp = 0
        target._DF_temp *= 0.8


class Stun(effect):
    def __init__(self, chance=None):
        super().__init__("Stun", 1, "Control", "Begin", "💫")
        self._chance = chance

    def apply(self, target):
        target._EF["Stun"] = True


class Silence(effect):
    def __init__(self, chance=None):
        super().__init__("Silence", 2, "Control", "Begin", "🔇")
        self._chance = chance

    def apply(self, target):
        target._EF["Silence"] = True


class Sleep(effect):
    def __init__(self, chance=None):
        super().__init__("Sleep", 2, "Control", "Begin", "💤")
        self._chance = chance

    def apply(self, target):
        target._EF["Sleep"] = True
        target._DF_temp *= 0.8


class Blind(effect):
    def __init__(self, chance=None):
        super().__init__("Blind", 2, "Control", "Begin", "🌫")
        self._chance = chance

    def apply(self, target):
        target._EF["Blind"] = True


class Fear(effect):
    def __init__(self, chance=None):
        super().__init__("Fear", 2, "Control", "Begin", "😨")
        self._chance = chance

    def apply(self, target):
        target._EF["Fear"] = True


# ==========================
# SPECIAL
# ==========================

class Reflect(effect):
    def __init__(self, chance=None):
        super().__init__("Reflect", 2, "Special", "Begin", "🪞")
        self._chance = chance

    def apply(self, target):
        target._EF["Reflect"] = True


class Thorns(effect):
    def __init__(self, chance=None):
        super().__init__("Thorns", 3, "Special", "Begin", "🌵")
        self._chance = chance

    def apply(self, target):
        target._EF["Thorns"] = True


class LifeSteal(effect):
    def __init__(self, chance=None):
        super().__init__("Life Steal", 3, "Special", "Begin", "🩸")
        self._chance = chance

    def apply(self, target):
        target._EF["LifeSteal"] = True


class DoubleAttack(effect):
    def __init__(self, chance=None):
        super().__init__("Double Attack", 2, "Special", "Begin", "⚡")
        self._chance = chance

    def apply(self, target):
        target._EF["DoubleAttack"] = True