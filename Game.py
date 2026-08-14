from character.Roles import *
from ui.Menu import *
from Gacha import*
from character.Monster import *
from Battle import Battle
from Save.SaveManager import *
from copy import deepcopy
from character.Data_Monster import *
class Game:
    ROLES = [Archer(), Mage(), Knight()]
    Player = Archer()
    def run(self):
        chon = start()
        match chon :
            case 1:
                self.new_game()
            case 2:
                self.load_game()
            case 3:
                self.thong_tin()
            case 4:
                self.setting()
            case 5:
                exit()
    def new_game(self):
        chon = chose_char()
        self.Player = self.ROLES[chon - 1]
        self.Loop_game(self.Player)
    def load_game(self):
        chon = Menu_Load_game()
        SaveManager.load(self.Player, chon)
        self.Loop_game(self.Player)
    def thong_tin(self):
        credits()
    def setting(self):
        pass
    def Loop_game(self, Player):
        while True:
            chon = HD_Game()
            match chon:
                case 1:
                    self.normal_battle(Player)
                case 2:
                    self.boss_battle(Player)
                case 3:
                    self.gacha(Player)
                case 4:
                    self.Player._HP = self.Player._HP + int(self.Player._MaxHP *(1/2))
                    print("Da hoi 50% mau toi da")
                case 5:
                    self.show_inventory(Player)
                case 6:
                    self.show_Item(Player)
                case 7:
                    self.show_skill(Player)
                case 8:
                    self.show_status(Player)
                case 9:
                    self.save_game(Player)
                case 0:
                    print("👋 Tạm biệt!")
                    break
                case _:
                    print("❌ Lựa chọn không hợp lệ!")
    # hoat dong in game
    def normal_battle(self, Player):
        if Player._HP <= 0:
            print("Hay hoi mau di")
            return
        MONS = list(MONSTER_DICT.values())

        MT = random.randint(0, len(MONS) - 1)

        Monster = deepcopy(MONS[MT])
        Chien_Dau = Battle(Player, Monster)
        Chien_Dau.run() 
    def boss_battle(self, Player):
        if Player._HP <= 0:
            print("Hay hoi mau di")
            return

        print()
        print("╔══════════════════════════════════════════════╗")
        print("║              👑 BOSS BATTLE 👑              ║")
        print("╚══════════════════════════════════════════════╝")   

        Boss = BOSS

        print()
        print(f"⚠️ {Boss._Name} xuất hiện!")
        print(f"❤️ HP : {Boss._HP}/{Boss._MaxHP}")

        input("\n👉 Nhấn Enter để bắt đầu...")
    
        BattleBoss = Battle(
            Player,
            Boss
        )

        BattleBoss.run()
    def gacha(self, Player):
        while True:
            chon = Menu_gacha(Player)
            match chon:
                case 1:
                    Player._gold -= 500
                    self.roi_VP(Player)
                case 2:
                    break
                case 3:
                    show_inter_gacha()
    def roi_VP(self,Player):
        WP = roll_weapon()
        WP.show_info_chitiet()
        print("[1] lay no, [2] vut no")
        lay = int(input("chon: "))
        match lay:
            case 1:
                Player.inventory.append(WP)
            case _:
                pass
    def show_status(self, Player):
        Menu_show_satus(Player)
    def show_skill(self, Player):
        skill = Menu_skill_trong_da_learn(Player)
    def show_Item(self, Player):
        chocie = show_Item_Player(Player)
        Player.use_item(chocie)
    def show_inventory(self, Player):
        while True:
            chon = Menu_inventory(Player)
            if chon == 0 :
                break
            equeid = Menu_chon_trang_bi(Player, chon)
            match equeid:
                case 1:
                    Player.equip_weapon(Player.inventory[ min(len(Player.inventory),chon) - 1 ])
                    Player.inventory.pop(min(len(Player.inventory),chon) - 1)
                case 2:
                    pass
    def save_game(self,Player):
        chon = Menu_Save_game()
        print(f"save vao slot [{chon}]")
        print("[1] ✅ Luu")
        print("[2] ❌ Hủy")
        SaveManager.save(Player , chon )