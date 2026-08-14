from character.Roles import *
from Gacha import *
from Save.SaveManager import SaveManager
from Item.data_item import ITEMS_DICT
def start():
    print("╔══════════════════════════════════════════════╗")
    print("║               🏰 RPG GAME v0.1               ║")
    print("╠══════════════════════════════════════════════╣")
    print("║  [1] 🆕 Chơi mới                             ║")
    print("║  [2] 💾 Tiếp tục                             ║")
    print("║  [3] 📜 Credits                              ║")
    print("║  [4] ⚙️  Setting                              ║")
    print("║  [5] 🚪 Thoát                                ║")
    print("╚══════════════════════════════════════════════╝")
    return int(input("👉 Lựa chọn: "))


def chose_char():
    ROLES = [Archer(), Mage(), Knight()]

    print("\n")
    print("╔══════════════════════════════════════════════╗")
    print("║               ⚔ CHỌN NHÂN VẬT ⚔             ║")
    print("╚══════════════════════════════════════════════╝")

    for i, role in enumerate(ROLES, start=1):
        print(f"\n━━━━━━━━━━━━━━━ [{i}] ━━━━━━━━━━━━━━━")
        role.show_info()

    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    return int(input("👉 Chọn nhân vật: "))


def HD_Game():
    print()
    print("╔══════════════════════════════════════════════╗")
    print("║                🏰 MENU GAME                  ║")
    print("╠══════════════════════════════════════════════╣")
    print("║ [1] ⚔️  Đánh quái                             ║")
    print("║ [2] 👹 Đánh Boss                             ║")
    print("║ [3] 🎲 Gacha                                 ║")
    print("║ [4] ❤️ Nghi ngoi                               ║")
    print("║ [5] 🗡️ Vũ khí                                 ║")
    print("║ [6] 🎒 Túi đồ                                ║")
    print("║ [7] ✨ Kỹ năng                               ║")
    print("║ [8] 👤 Thông tin nhân vật                    ║")
    print("║ [9] 💾 Lưu game                              ║")
    print("║ [0] 🚪 Thoát                                 ║")
    print("╚══════════════════════════════════════════════╝")

    return int(input("👉 Lựa chọn: "))


def Menu_gacha(Player):
    print()
    print("╔══════════════════════════════════════╗")
    print("║            🎲 GACHA SHOP             ║")
    print("╠══════════════════════════════════════╣")
    print(f"║ 💰 Gold : {Player._gold:<26} ║")
    print("║ 🎟️ Giá quay : 500 Gold                ║")
    print("╠══════════════════════════════════════╣")
    print("║ 'Người không chơi là người thắng.'   ║")
    print("║ 'Người chơi có Excalibur.' 😎        ║")
    print("╠══════════════════════════════════════╣")
    print("║ [1] 🎲 Quay ngay                     ║")
    print("║ [2] 🚶 Quay lại                      ║")
    print("║ [3] 📜 Xem danh sách vũ khí          ║")
    print("╚══════════════════════════════════════╝")

    return int(input("👉 Lựa chọn: "))


def show_inter_gacha():
    for item in WEAPONS:
        print("━" * 50)
        item.show_info_chitiet()


def Thong_bao_len_lv(LV):
    print()
    print("🌟══════════════════════════════════════🌟")
    print("            🎉 LEVEL UP! 🎉")
    print("🌟══════════════════════════════════════🌟")
    print(f"        Chúc mừng! Bạn đã lên Level {LV}")
    print()
    print("📈 Chỉ số của bạn đã được tăng!")
    print("❤️  HP      ↑")
    print("⚔️  Attack  ↑")
    print("🛡️  Defense ↑")
    print("⚡ Speed    ↑")
    print("🌟══════════════════════════════════════🌟")

def Menu_inventory(Player):

    print()
    print("╔══════════════════════════════════════════════╗")
    print("║                 🎒 INVENTORY                 ║")
    print("╚══════════════════════════════════════════════╝")

    if len(Player.inventory) == 0:
        print("\n        📦 Túi đồ đang trống.\n")
    else:
        for i, item in enumerate(Player.inventory, start=1):
            print(f"\n━━━━━━━━━━━━━━ [{i}] ━━━━━━━━━━━━━━")
            item.show_info_chitiet()

    print("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("[0] Quay lại")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    return int(input("👉 Trang bị vật phẩm số: "))


def Menu_chon_trang_bi(Player, chon):

    WP = Player.inventory[min(len(Player.inventory), chon) - 1]

    print()
    print("╔══════════════════════════════════════╗")
    print("║            🗡️ THÔNG TIN VŨ KHÍ        ║")
    print("╚══════════════════════════════════════╝")

    WP.show_info_chitiet()

    print()
    print("[1] ✅ Trang bị")
    print("[2] ❌ Hủy")

    return int(input("👉 Chọn: "))


def Menu_show_satus(Player):

    print()
    print("╔══════════════════════════════════════════════╗")
    print("║             👤 CHARACTER STATUS              ║")
    print("╚══════════════════════════════════════════════╝")

    print(f"🏷️  Name      : {Player._Name}")
    print(f"⭐ Level     : {Player._level}")
    print(f"📚 EXP       : {Player._exp}")
    print(f"💰 Gold      : {Player._gold}")

    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    print(f"❤️  HP        : {Player._HP}/{Player._MaxHP}")
    print(f"⚔️  Attack    : {Player._AT}")
    print(f"🛡️  Defense   : {Player._DF}")
    print(f"⚡ Speed      : {Player._SPD}")

    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    print("🗡️ Weapon")

    if Player._weapon:
        Player._weapon.show_info()
    else:
        print("   Chưa trang bị")

    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    print("✨ Skills")

    if len(Player._skill) == 0:
        print("   Chưa học kỹ năng")
    else:
        for i, skill in enumerate(Player._skill, start=1):
            print(f"   [{i}] {skill._Name}")

    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
def show_effect(character):

    if not character.Buff:
        return "None"

    s = ""

    for effect in character.Buff:
        s += f"{effect._icon}[{effect._duration}] "

    return s

def Menu_normal_battle(Player, Monster):

    print()
    print("╔══════════════════════════════════════════════╗")
    print(f"║        ⚔️ {Monster._Name.upper()} XUẤT HIỆN!        ║")
    print("╚══════════════════════════════════════════════╝")

    print(f"🧙 {Player._Name}")
    print(f"❤️ HP : {int(Player._HP)}/{Player._MaxHP}")
    print(f"✨ EF : {show_effect(Player)}")

    print()

    print(f"👹 {Monster._Name}")
    print(f"❤️ HP : {int(Monster._HP)}/{Monster._MaxHP}")
    print(f"✨ EF : {show_effect(Monster)}")

    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    print("[1] ⚔️ Attack")
    print("[2] 🛡️ Defense")
    print("[3] ✨ Skill")
    print("[4] 📦 Item")
    print("[5] 🏃 Run")

    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")

    return int(input("👉 Hành động: "))


def Thong_bao_battle(Player, Monster, PXM, MXP):

    print()
    print("══════════════ ⚔ COMBAT ⚔ ══════════════")
    print(f"⚔️ {Player._Name} gây {MXP} sát thương lên {Monster._Name}")
    print(f"💥 {Monster._Name} gây {PXM} sát thương lên {Player._Name}")
    print("═════════════════════════════════════════")


def Thong_Bao_VICTORY(exp, gold):

    print()
    print("🏆══════════════════════════════🏆")
    print("          ✨ VICTORY ✨")
    print("🏆══════════════════════════════🏆")
    print(f"⭐ EXP  +{exp}")
    print(f"💰 GOLD +{gold}")
    print("🏆══════════════════════════════🏆")

def Thong_Bao_GAME_OVER():
    print()
    print("╔══════════════════════════════════════╗")
    print("║                                      ║")
    print("║             💀 GAME OVER 💀           ║")
    print("║                                      ║")
    print("║      Anh hùng đã gục ngã...          ║")
    print("║                                      ║")
    print("╚══════════════════════════════════════╝")
    print()
    print("⚰️  Bạn đã thất bại trong cuộc phiêu lưu.")
    print("💡 Hãy mạnh hơn và quay trở lại!")
    print("=" * 40)
def Menu_Save_game():
    print("=" * 50)
    print("              💾 SAVE GAME")
    print("=" * 50)

    for i in range(1, 4):

        info = SaveManager.slot_info(i)

        if info:
            print(f"[{i}] Slot {i}   ✅ {info['Name']}  LV.{info['Level']}")
        else:
            print(f"[{i}] Slot {i}   ❌ Trống")
    return int(input("👉 Chọn: "))

def Menu_Load_game():
    print("=" * 50)
    print("              💾✅ LOAD GAME ✅")
    print("=" * 50)

    for i in range(1, 4):

        info = SaveManager.slot_info(i)

        if info:
            print(f"[{i}] Slot {i}   ✅ {info['Name']}  LV.{info['Level']}")
        else:
            print(f"[{i}] Slot {i}   ❌ Trống")
    return int(input("👉 Chọn: "))
def Menu_skill_trong_da_learn(player):

    print("═══════════════════════════════════════")
    print("              📖 KỸ NĂNG")
    print("═══════════════════════════════════════\n")

    if not player._skill:
        print("❌ Bạn chưa học kỹ năng nào.")
        input("\nNhấn Enter để quay lại...")
        return None

    for i, skill in enumerate(player._skill, start=1):

        print(f"[{i}] {skill._Icon} {skill._Name}")
        print(f"    {skill._Description}")

        if skill.Can_Use():
            print(f"    ⏳ Cooldown : ✅ Sẵn sàng")
        else:
            print(f"    ⏳ Cooldown : {skill._CurrentCD}/{skill._Cooldown}")

        print()

    print("[0] Quay lại")
    print("═══════════════════════════════════════")

    while True:
        try:
            chon = int(input("\n👉 Chọn kỹ năng: "))

            if chon == 0:
                return None

            if 1 <= chon <= len(player._skill):
                return player._skill[chon - 1]

            print("❌ Lựa chọn không hợp lệ!")

        except ValueError:
            print("❌ Vui lòng nhập số!")
def show_Item_Player(Player):

    print()
    print("╔══════════════════════════════════════════════╗")
    print("║                  ITEM                        ║")
    print("╚══════════════════════════════════════════════╝")

    if not Player.Item:
        print("📦 Item đang trống!")
        return

    for i, (item_id, quantity) in enumerate(
        Player.Item.items(),
        start=1
    ):

        item = ITEMS_DICT.get(item_id)

        if item is None:
            continue

        print(
            f"[{i}] {item._Icon} "
            f"{item._Name} "
            f"x{quantity}"
        )
    print("[0] quay lai")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    Item_List = list(Player.Item.items())
    choice = int(input("👉 Chọn Item: "))

    if choice < 1 or choice > len(Item_List):
        print("Khong lua chon")
        return

    item_id, quantity = Item_List[choice - 1]

    item = ITEMS_DICT[item_id]

    print(f"👉 Đã chọn: {item._Name} x{quantity}")

    return item
def Menu_give(drops):

    print()
    print("╔══════════════════════════════════════╗")
    print("║          🎁 LOOT NHẬN ĐƯỢC           ║")
    print("╚══════════════════════════════════════╝")

    for item_id, quantity in drops.items():

        item = ITEMS_DICT[item_id]

        print(
            f"{item._Icon} "
            f"{item._Name} ×{quantity}"
        )

    if drops == {}:
        print("💨 Không rơi vật phẩm nào.")
def credits():

    print()
    print("╔══════════════════════════════════════════════╗")
    print("║                   📜 CREDITS                 ║")
    print("╠══════════════════════════════════════════════╣")
    print("║                                              ║")
    print("║              ⚔️ PYTHON RPG ⚔️                ║")
    print("║                                              ║")
    print("║        Developed by : Lút Kì                 ║")
    print("║        Programming  : Python                 ║")
    print("║        Architecture : OOP                    ║")
    print("║                                              ║")
    print("║        🎨 Design       : Lút Kì              ║")
    print("║        ⚔️ Game System  : Lút Kì              ║")
    print("║        🧠 Game Logic   : Lút Kì              ║")
    print("║                                              ║")
    print("║              Thanks for playing! ❤️          ║")
    print("║                                              ║")
    print("╚══════════════════════════════════════════════╝")

    input("\n👉 Nhấn Enter để quay lại...")