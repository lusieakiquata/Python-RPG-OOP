import random

class Skill:

    def __init__(self, ID, Name, DameSC, Cooldown, Effect=None, Icon="✨", Description=""):

        self._ID = ID
        self._Name = Name
        self._Icon = Icon
        self._DameSC = DameSC
        self._Cooldown = Cooldown
        self._CurrentCD = 0

        self._EF = Effect if Effect else []

        self._Description = Description

    def Apply(self, caster, target):
        if not self.Can_Use():
            print("⏳ Skill đang hồi.")
            return False
        damage = int(
        (caster._AT_temp * self._DameSC)
        * (100 / (100 + target._DF_temp))
        )
        for EF in self._EF:
            if EF._Name == "Life Steal":
                self.LifeSteal(caster, int(damage *(2/10)))
        target.HP_DOWN(damage)
        for effect in self._EF:

            if effect._chance is None:
                target.Buff.append(effect)

            elif random.randint(1,100) <= effect._chance:
                target.Buff.append(effect)

        self._CurrentCD = self._Cooldown
    def LifeSteal(self, caster, HP):
        caster.HP_UP(HP)
    def Tick_CD(self):
        if self._CurrentCD > 0:
            self._CurrentCD -= 1

    def Can_Use(self):
        return self._CurrentCD <= 0

    def show_info(self):
        print(f"{self._Icon} {self._Name}")
        print(f"⚔ Damage : +{self._DameSC*100} %")
        print(f"⏳ Cooldown : {self._Cooldown}")
    def show_info_chitiet(self):
        print(f"{self._Icon} {self._Name}")
        print(f"⚔ Damage : +{self._DameSC *100} %")
        print(f"⏳ Cooldown : {self._Cooldown}")

        if self._Description:
            print(f"📜 {self._Description}")

        print("Effects:")

        if not self._EF:
            print("   None")
            return

        for effect in self._EF:

            if effect._chance is not None:
                print(f"   {effect._icon} {effect._Name} ({effect._chance}%)")
            else:
                print(f"   {effect._icon} {effect._Name}")
    def Reset(self):
        self._CurrentCD = 0
    def __str__(self):
        return f"{self._Icon} {self._Name}"

    