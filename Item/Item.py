class Item:
    def __init__(self, ID, Name, Res_HP, Effect = None ):
        self._ID = ID
        self._Name = Name
        self._Res_HP = Res_HP
        self._EF = Effect
    def Used_Item(self, Player):
        Player._HP = max(Player._MaxHP, Player._HP + self._Res_HP)
        for EF in self._EF:
            EF.apply(Player)