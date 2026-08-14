import json
import os
import sys
from data.data_weapon.data_vukhi import WEAPON_DICT
from character.character import *
from weapon.weapon import weapon 
from Skill.All_Skill import ALL_SKILLS


class SaveManager:

    if getattr(sys, "frozen", False):
        SAVE_PATH = os.path.join(
        os.path.dirname(sys.executable),
        "Saves"
    )
    else:
        SAVE_PATH = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            "Saves"
    )
    @staticmethod
    def save(Player, slot = 1):

        os.makedirs(SaveManager.SAVE_PATH, exist_ok=True)

        data = {

            "Name": Player._Name,

            "Level": Player._level,
            "EXP": Player._exp,
            "Gold": Player._gold,

            "HP": Player._HP,
            "MaxHP": Player._MaxHP,

            "AT": Player._AT,
            "DF": Player._DF,
            "SPD": Player._SPD,
            "Crit": Player._crit,

            "Weapon": Player._weapon._ID if Player._weapon else None,

            "Inventory": [
                item._ID
                for item in Player.inventory
            ],
            "Skills": [
                skill._ID
                    for skill in Player._skill
            ],
            "Item" : Player.Item
        }

        filename = os.path.join(
            SaveManager.SAVE_PATH,
            f"save{slot}.json"
        )

        with open(filename, "w", encoding="utf8") as f:
            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )

        print(f"💾 Save Slot {slot} thành công!")

    @staticmethod
    def load(Player, slot=1):

        filename = os.path.join(
            SaveManager.SAVE_PATH,
            f"save{slot}.json"
        )

        if not os.path.exists(filename):
            print("❌ Save không tồn tại!")
            return False

        with open(filename, "r", encoding="utf8") as f:
            data = json.load(f)

        Player._Name = data["Name"]

        Player._level = data["Level"]
        Player._exp = data["EXP"]
        Player._gold = data["Gold"]

        Player._HP = data["HP"]
        Player._MaxHP = data["MaxHP"]

        Player._AT = data["AT"]
        Player._DF = data["DF"]
        Player._SPD = data["SPD"]
        Player._crit = data["Crit"]

        Player.inventory = []

        for item_id in data["Inventory"]:

            if item_id in WEAPON_DICT:
                Player.inventory.append(
                    WEAPON_DICT[item_id]
                )

        Player._weapon = None
        Player.Item = data["Item"]
        weapon_id = data["Weapon"]

        if weapon_id in WEAPON_DICT:
            Player._weapon = WEAPON_DICT[weapon_id]
        Player._skill = []
       # print(data["Skills"])
        for skill_id in data["Skills"]:
            if skill_id in ALL_SKILLS:
                Player.learn_skill(ALL_SKILLS[skill_id])
        for Skill in Player._weapon._Skill:
            Player.learn_skill(ALL_SKILLS[Skill])
        print(f"📂 Load Slot {slot} thành công!")

        return True

    @staticmethod
    def delete(slot=1):

        filename = os.path.join(
            SaveManager.SAVE_PATH,
            f"save{slot}.json"
        )

        if os.path.exists(filename):

            os.remove(filename)

            print(f"🗑 Đã xoá Slot {slot}")

        else:

            print("❌ Slot không tồn tại")

    @staticmethod
    def have_save(slot=1):

        filename = os.path.join(
            SaveManager.SAVE_PATH,
            f"save{slot}.json"
        )

        return os.path.exists(filename)

    @staticmethod
    def auto_save(Player):

        SaveManager.save(Player, 0)
    @staticmethod
    def slot_info(slot):

        filename = os.path.join(
            SaveManager.SAVE_PATH,
            f"save{slot}.json"
        )

        if not os.path.exists(filename):
            return None

        with open(filename, "r", encoding="utf8") as f:
            data = json.load(f)

        return {
            "Name": data["Name"],
            "Level": data["Level"]
        }