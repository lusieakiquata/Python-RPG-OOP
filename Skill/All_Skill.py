from .WarriorSkills import WARRIOR_SKILLS
from .ArcherSkills import ARCHER_SKILLS
from .MageSkills import MAGE_SKILLS
from .skillspcial import SKILL_SP
ALL_SKILLS = {
    **WARRIOR_SKILLS,
    **ARCHER_SKILLS,
    **MAGE_SKILLS,
    **SKILL_SP
}
SKILL_TREE = {

    "Knight":{

        1:["S001"],

        3:["S002"],

        5:["S009"],

        8:["S003"],

        12:["S005"]
    },

    "Archer":{

        1:["S101"],

        3:["S102"],

        5:["S107"],

        8:["S104"],

        12:["S110"]
    },

    "Mage":{

        1:["S201"],

        3:["S203"],

        5:["S202"],

        8:["S207"],

        12:["S210"]
    }

}