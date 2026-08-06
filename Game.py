from character.Roles import *
from ui.Menu import *
from Gacha import*
from character.Monster import *
class Game:
    ROLES = [Archer(), Mage(), Knight()]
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
        Player = self.ROLES[chon - 1]
        self.Loop_game(Player)
    def load_game(self):
        pass
    def thong_tin(self):
        pass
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
                    self.shop(Player)
                case 5:
                    self.show_inventory(Player)
                case 6:
                    self.show_weapon(Player)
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
        MONS = [Goblin(),Wolf(), Skeleton()]
        MT = random.randint(0, 2)
        Monster = MONS[MT]
        while True:
            chon = Menu_normal_battle(Player, Monster)
            match chon:
                case 1:
                    PXM = Monster.HP_DOWN(Player._AT)
                    MXP = Player.HP_DOWN(Monster._AT)
                    Thong_bao_battle(Player, Monster,MXP,PXM)
                case 2:
                    pass
                case _:
                    Player.HP_DOWN(Monster._AT)
                    break
            if Monster._HP <= 0:
                Thong_Bao_VICTORY(Monster._exp, Monster._gold)
                len_LV = Player.gain_exp(Monster._exp)
                if len_LV == 1:
                    Thong_bao_len_lv(Player._level)
                Player.gain_gold(Monster._gold)
                self.roi_VP(Player)
                break
            if Player._HP <= 0:
                print("GAME OVER")
                break
    def boss_battle(self, Player):
        pass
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