from .effect import effect

# effect co hai
class Fire(effect):
    def __init__(self):
        super().__init__("Possin","3")
    def apply(self, target):
        target.HP_DOWN(target._HP * int(5/100))
class ArmorBreak(effect):
    def __init__(self):
            super().__init__("Pha Khien","2")
    def apply(self, target):
        target._DF -= target._DF*(20/100)
class ICE(effect):
    def __init__(self):
        super().__init__("Dong Bang", 1)
    def apply(self,target):
        # dong bang 1 luot
        pass

# effect co loi
class SPD_Buff(effect):
    def __init__(self):
        super().__init__("Di Chuyen Nhanh Nhen", 1)
    def apply(self, target):
        # luon di chuyen truoc
        pass
class AT_Buff(effect):
    def __init__(self):
        super().__init__("Tang Tan Cong", 3)
    def apply(self, target):
        target._AT += target._AT * (20/100)
class DF_Buff(effect):
    def __init__(self):
        super().__init__("Tang Phong Thu", 3)
    def apply(self, target):
        target._DF += target._DF * (20/100)