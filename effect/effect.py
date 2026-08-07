class effect:
    def __str__(self):
        return f"{self._icon} {self._Name}"
    def __init__(self, Name, duration, type, phase, icon):
        self._Name = Name
        self._duration = duration
        self._type = type
        self._phase = phase
        self._icon = icon
    EFFECT_COLOR = {
    "Buff"    : "\033[92m",   # 🟢 Xanh lá
    "Debuff"  : "\033[91m",   # 🔴 Đỏ
    "Control" : "\033[96m",   # ❄ Xanh Cyan
    "Special" : "\033[95m",   # 🟣 Tím
    "DoT"     : "\033[38;5;208m",   # 🔥 Cam
    "RESET"   : "\033[0m"
    }
    def show_info(self):
        color = self.EFFECT_COLOR[self._type]
        reset = self.EFFECT_COLOR["RESET"]
        return f"{color}[{self._type}]{reset} {self._Name}"
    def Tick_CD(self):
        if self._duration > 0:
            self._duration -= 1