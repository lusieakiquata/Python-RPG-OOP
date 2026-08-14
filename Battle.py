from character.Monster import *
from character.Roles import *
from weapon.weapon import *
from ui.Menu import *
from Gacha import*
from character.Drop import generate_drop
import copy

class Battle:
    def __init__(self, Player, Monster):
        self._Player = Player
        self._Monster = Monster
    #main Battle==============================================
    def run(self):
        while self._Player._HP >0 and self._Monster._HP >0:
            self.reset()
            self.run_passive()
            self.start_turn()
            self.action()
            self.end_turn()
            self.Cooldown()
        if self._Player._HP > 0 :
            Thong_Bao_VICTORY(self._Monster._exp, self._Monster._gold)
            self.Give_Item()
            drops = generate_drop(self._Monster)
            Menu_give(drops)
            self._Player.Item.update(drops)
        if self._Monster._HP > 0 :
            Thong_Bao_GAME_OVER()
        
        self.RS_Skill()
    #=========================================================
    #RS
    def Cooldown(self):
        for Skill in self._Player._skill:
            Skill.Tick_CD()
        for Skill in self._Monster._skill:
            Skill.Tick_CD()
        for EF in self._Player.Buff:
            EF.Tick_CD()
        for EF in self._Monster.Buff:
            EF.Tick_CD()
    def RS_Skill(self):
        for Skill in self._Player._skill:
            Skill.Reset()
        for Skill in self._Monster._skill:
            Skill.Reset()


    # action =================================================
    def Can_Action(self, Player):
        if Player._EF["Freeze"]:
            print(f"❄ {self._Player._Name} bị đóng băng!")
            return False
        if Player._EF["Stun"]:
            print(f"💫 {self._._Name} bị choáng!")
            return False
        if  Player._EF["Sleep"]:
            print(f"😴 {self._Player._Name} đang ngủ...")
            return False
        if Player._EF["Fear"]:
            print(f"😨 {self._Player._Name} hoảng sợ!")
            return False
        return True
    def Turn_Player(self):
        # ======================
        # Không được hành động
        # ======================
        
        if self.Can_Action(self._Player) == False:
            return
        # ======================
        # Chọn hành động
        # ======================
        while True:
            chon = Menu_normal_battle(self._Player, self._Monster)
            match chon:
                case 1:
                    self.Attack(self._Player, self._Monster)
                    self.EF_ON_HIT(self._Player, self._Monster, "weapon")
                    break
                case 2:
                    self._Player._DF_temp *= 1.5
                case 3:
                    if self._Player._EF["Silence"]:
                        print("🤐 Bạn đang bị Silence!")
                        continue
                    skill = Menu_skill_trong_da_learn(self._Player)

                    if skill is None:
                        return

                    if not skill.Can_Use():
                        print("❌ Skill đang hồi chiêu!")
                        return

                    skill.Apply(self._Player, self._Monster)
                    break
                case 4:
                    if (self.Item(self._Player) != True):
                        break
                case 5:
                    self.Run()
                    break
                case _:
                    print("❌ Lựa chọn không hợp lệ!")
        if self._Monster._ID == "B0001":
            self.Check_Boss_Phase()
    def Turn_Boss(self):

        Boss = self._Monster
        Player = self._Player

        skills = [
            skill for skill in Boss.Skill
            if skill.Can_Use()
        ]

    # Phase 2
        if Boss._EF.get("Phase2", False):

            if skills:
                skill = random.choice(skills)

                skill.Apply(Boss, Player)
                return

    # Phase 1
        if skills and random.randint(1, 100) <= 50:

            skill = random.choice(skills)

            skill.Apply(Boss, Player)
        else:

            self.Attack(
                Boss,
                Player
            )
    def Turn_Monster(self):
        if self.Can_Action(self._Monster) == False: 
            return
        available_skills = [
        skill for skill in self._Monster.Skill
        if skill.Can_Use()
        ]
    # Có skill thì 40% dùng skill
        if available_skills and random.randint(1, 100) <= 40:
            skill = random.choice(available_skills)
            print(  
                f"✨ {self._Monster._Name} sử dụng "
                f"{skill._Icon} {skill._Name}!"
            )
            skill.Apply(self._Monster, self._Player)
        else:

            self.Attack(self._Monster, self._Player)


    def Attack(self, Player, Monster):
        # ==========================
        # Blind (30% miss)
        # ==========================
        if Player._EF["Blind"]:
            if random.randint(1, 100) <= 30:
                print(f"💨 {Player._Name} đánh trượt!")
                return
            
        # ==========================
        # Crit
        # ==========================
        damage = max(1, Player._AT_temp - Monster._DF_temp *(2/3))
        if random.randint(1, 100) <= Player._crit_temp:
            damage *= 2
            print("💥 CRITICAL HIT!")

        # ==========================
        # Gây sát thương
        # ==========================
        Monster.HP_DOWN(damage)
        print(f"⚔ {Player._Name} gây {damage} sát thương!")

        # ==========================
        # Life Steal
        # ==========================
        if Player._EF["Lifesteal"]:
            heal = int(damage * 0.2)
            Player.HP_UP(heal)
            print(f"❤️ Hút {heal} HP!")

        # ==========================
        # Reflect 30% toàn bộ sát thương
        # ==========================
        if Monster._EF["Reflect"]:
            if random.randint(1, 100) <= 30:
                reflect = int(damage)
                Player.HP_DOWN(reflect)
                print(f"🪞 Phản {reflect} sát thương!")

        # ==========================
        # Thorns
        # ==========================
        if Monster._EF["Thorns"]:
            thorn = int(Player._AT_temp * 0.2)
            Player.HP_DOWN(thorn)
            print(f"🌵 Gai phản {thorn} sát thương!")
        # ==========================
        # Double Attack
        # ==========================
        if Player._EF["Double_attack"]:
            print("⚡ Đánh thêm một lần!")
            damage = max(1, Player._AT_temp - Monster._DF_temp * (2/3))
            if random.randint(1, 100) <= Player._crit_temp:
                damage *= 2
                print("💥 CRITICAL HIT!")
            Monster.HP_DOWN(damage)

            print(f"⚔ Gây thêm {damage} sát thương!")

    def EF_ON_HIT(self, Player, Monster, type):
        if type == "weapon":
            for EF in Player._weapon._on_hit:
                if random.randint(1, 100) <= EF._chance:
                    Monster.Buff.append(copy.deepcopy(EF))
        else:
            pass
    def Item(self, Player):
        choice_item = show_Item_Player(Player)
        if choice_item == None:
            return True
        Player.use_item(choice_item)

    def Run(self,Player):
        pass
    def Check_Boss_Phase(self):

        Boss = self._Monster

        hp_percent = Boss._HP / Boss._MaxHP

        if hp_percent <= 0.5 and not Boss._EF.get("Phase2", False):

            Boss._EF["Phase2"] = True

            print()
            print("🔥🔥🔥 BOSS ENTER PHASE 2! 🔥🔥🔥")

            Boss._AT_temp *= 1.25
            Boss._SPD_temp *= 1.15

            print("⚔️ ATK của Boss tăng!")
            print("⚡ SPD của Boss tăng!")
    #=========================================================


    # Ready battle ===========================================
    def run_passive(self):
        self.apply_passive(self._Monster)
        self.apply_passive(self._Player)
    def apply_passive(self, PlayerApply):
        for EF in PlayerApply._weapon._passive:
            EF.apply(PlayerApply) 
    def start_turn(self):
        #======================================
        self.Run_effect("Begin")

    def end_turn(self):
        self.Run_effect("End")

    def reset(self):
        self.RS_Battel()
    def MorB(self):
        if self._Monster._ID == "B0001":
            self.Turn_Boss()
        else:
            self.Turn_Monster()
    def action(self):
        if self._Player._SPD >= self._Player._SPD :
            self.Turn_Player()
            self.MorB()
        else:
            self.MorB()
            self.Turn_Player()

    def RS_Battel(self):
        def RES_PLayer( Player):
            Player._crit_temp = Player._crit
            Player._AT_temp = Player._AT
            Player._DF_temp = Player._DF
            Player._SPD_temp = Player._SPD
            Player._EF = {
                    "Freeze": False,
                    "Stun": False,
                    "Silence": False,
                    "Sleep": False,
                    "Blind": False,
                    "Fear": False,
                    "Reflect": False,
                    "Thorns": False,
                    "Lifesteal": False,
                    "Double_attack": False
                    }
        RES_PLayer(self._Player); RES_PLayer(self._Monster)
    def Run_effect(self,phase):     
        for E in self._Player.Buff:
            if E._phase == phase:
                E.apply(self._Player)
            if E._duration == 0:
                self._Player.Buff.remove(E)
        for E in self._Monster.Buff:
            if E._phase == phase:
                E.apply(self._Monster)
                if E._duration == 0:
                    self._Monster.Buff.remove(E)
    #=======================================================

    #END Battle

    def Give_Item(self):
        pass