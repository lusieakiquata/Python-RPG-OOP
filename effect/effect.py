class effect:
    def __init__(self, Name, duration, type, phase):
        self._Name = Name
        self._duration = duration
        self._type = type
        self._phase = phase
    EFFECT_COLOR = {
    "Buff"    : "\033[92m",   # 🟢 Xanh lá
    "DeBuff"  : "\033[91m",   # 🔴 Đỏ
    "Control" : "\033[96m",   # ❄ Xanh Cyan
    "SPECIAL" : "\033[95m",   # 🟣 Tím
    "DoT"     : "\033[38;5;208m",   # 🔥 Cam
    "RESET"   : "\033[0m"
    }
    def show_info(self):
        color = self.EFFECT_COLOR[self._type]
        reset = self.EFFECT_COLOR["RESET"]
        return f"{color}[{self._type}]{reset} {self._Name}"