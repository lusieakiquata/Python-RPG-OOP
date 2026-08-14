class Item:

    def __init__(
        self,
        ID,
        Name,
        Type,
        Description="",
        Icon="📦",
        MaxStack=99,
        UseEffect=None
    ):

        self._ID = ID
        self._Name = Name
        self._Type = Type
        self._Description = Description
        self._Icon = Icon
        self._MaxStack = MaxStack
        self._Use = UseEffect
        self._Quantity = 1

    def add(self, amount=1):

        space = self._MaxStack - self._Quantity
        added = min(amount, space)

        self._Quantity += added

        return amount - added

    def remove(self, amount=1):

        removed = min(amount, self._Quantity)

        self._Quantity -= removed

        return removed

    def is_empty(self):

        return self._Quantity <= 0

    def show_info(self):

        print(
            f"{self._Icon} {self._Name} "
            f"x{self._Quantity}"
        )
    def use(self, Player):
        if self._UseEffect is None:
            print(f"❌ {self._Name} không thể sử dụng!")
            return False

        self._UseEffect(Player)

        return True