from Item.Item import *
from effect.RL_effect import *
# ItemData.py


# =========================================================
# ITEM DATA
# =========================================================

ITEMS = [

    # =====================================================
    # 🧪 CONSUMABLE
    # =====================================================

    Item(
        "IT0001",
        "🧪 Health Potion",
        "CONSUMABLE",
        "Hồi 30 HP.",
        "🧪",
        99,
        lambda Player :Player.HP_UP(30)
    ),

    Item(
        "IT0002",
        "🧪 Greater Health Potion",
        "CONSUMABLE",
        "Hồi 60 HP.",
        "❤️",
        99,
        lambda Player: Player.HEAL(60)
    ),

    Item(
        "IT0003",
        "🧪 Super Health Potion",
        "CONSUMABLE",
        "Hồi 120 HP.",
        "💖",
        99,
        lambda Player: Player.HEAL(120)
    ),

    Item(
        "IT0004",
        "💊 Antidote",
        "CONSUMABLE",
        "Loại bỏ hiệu ứng Poison.",
        "💊",
        20,
        lambda Player: Player.remove_effect("Poison")
    ),

    Item(
        "IT0005",
        "🔥 Fire Resistance Potion",
        "CONSUMABLE",
        "Tăng khả năng chống hiệu ứng Fire.",
        "🔥",
        20
        # niem tin chu bo eo bt làm cái hiệu ứng này
    ),

    Item(
        "IT0006",
        "❄️ Ice Resistance Potion",
        "CONSUMABLE",
        "Tăng khả năng chống hiệu ứng Freeze.",
        "❄️",
        20
        # niềm tin luôn
    ),


    # =====================================================
    # 🍖 FOOD
    # =====================================================

    Item(
        "IT0101",
        "🍖 Cooked Meat",
        "FOOD",
        "Hồi 15 HP.",
        "🍖",
        30,
        lambda Player: Player.HEAL(30)
    ),

    Item(
        "IT0102",
        "🍞 Magic Bread",
        "FOOD",
        "Tăng DEF trong một khoảng thời gian.",
        "🍞",
        30,
        lambda Player : Player.Buff.append(DF_Buff())
    ),

    Item(
        "IT0103",
        "🍗 Dragon Meat",
        "FOOD",
        "Tăng ATK trong một khoảng thời gian.",
        "🍗",
        10,
        lambda Player : Player.Buff.append(AT_Buff())
    ),

    Item(
        "IT0104",
        "🍎 Mystic Apple",
        "FOOD",
        "Tăng SPD trong một khoảng thời gian.",
        "🍎",
        20,
        lambda Player : Player.Buff.append(SPD_Buff())
    ),

    Item(
        "IT0105",
        "🥩 Berserker Meat",
        "FOOD",
        "Tăng ATK nhưng giảm DEF.",
        "🥩",
        10,
        lambda Player : Player.Buff.extend([AT_Buff(),DF_Down()]),
    ),


    # =====================================================
    # 🧱 MATERIAL
    # =====================================================

    Item(
        "IT0201",
        "⛏️ Iron Ore",
        "MATERIAL",
        "Quặng sắt dùng để nâng cấp vũ khí.",
        "⛏️",
        999
    ),

    Item(
        "IT0202",
        "🪨 Stone Fragment",
        "MATERIAL",
        "Mảnh đá dùng để chế tạo.",
        "🪨",
        999
    ),

    Item(
        "IT0203",
        "🦴 Monster Bone",
        "MATERIAL",
        "Xương quái vật dùng làm nguyên liệu.",
        "🦴",
        999
    ),

    Item(
        "IT0204",
        "🩸 Monster Blood",
        "MATERIAL",
        "Máu quái vật chứa năng lượng kỳ lạ.",
        "🩸",
        999
    ),

    Item(
        "IT0205",
        "💎 Magic Crystal",
        "MATERIAL",
        "Tinh thể chứa năng lượng ma thuật.",
        "💎",
        999
    ),

    Item(
        "IT0206",
        "🐉 Dragon Scale",
        "MATERIAL",
        "Vảy rồng cực kỳ cứng.",
        "🐉",
        999
    ),

    Item(
        "IT0207",
        "🌑 Dark Fragment",
        "MATERIAL",
        "Mảnh năng lượng bóng tối.",
        "🌑",
        999
    ),

    Item(
        "IT0208",
        "🌟 Celestial Fragment",
        "MATERIAL",
        "Mảnh tinh thể đến từ thiên giới.",
        "🌟",
        999
    ),


    # =====================================================
    # 📜 QUEST
    # =====================================================

    Item(
        "IT0301",
        "📜 Ancient Letter",
        "QUEST",
        "Một bức thư cổ chứa thông tin bí ẩn.",
        "📜",
        1
    ),

    Item(
        "IT0302",
        "🔮 Mysterious Orb",
        "QUEST",
        "Quả cầu bí ẩn chứa sức mạnh chưa được giải phóng.",
        "🔮",
        1
    ),

    Item(
        "IT0303",
        "🧿 Ancient Relic",
        "QUEST",
        "Một di vật cổ đại.",
        "🧿",
        1
    ),

    Item(
        "IT0304",
        "📖 Forbidden Book",
        "QUEST",
        "Cuốn sách chứa những kiến thức bị phong ấn.",
        "📖",
        1
    ),


    # =====================================================
    # 🎟️ TICKET
    # =====================================================

    Item(
        "IT0401",
        "🎟️ Gacha Ticket",
        "TICKET",
        "Dùng để thực hiện một lượt Gacha.",
        "🎟️",
        99
    ),

    Item(
        "IT0402",
        "🎫 Rare Ticket",
        "TICKET",
        "Vé Gacha có cơ hội nhận vật phẩm Rare trở lên.",
        "🎫",
        99
    ),

    Item(
        "IT0403",
        "🌟 Premium Ticket",
        "TICKET",
        "Vé Gacha cao cấp.",
        "🌟",
        99
    ),

    Item(
        "IT0404",
        "👑 Mythic Ticket",
        "TICKET",
        "Vé đặc biệt dành cho Gacha Mythic.",
        "👑",
        20
    ),

    Item(
        "IT0405",
        "🐉 Boss Ticket",
        "TICKET",
        "Dùng để tham gia Boss Battle đặc biệt.",
        "🐉",
        20
    ),


    # =====================================================
    # 💰 CURRENCY
    # =====================================================

    Item(
        "IT0501",
        "💎 Gem",
        "CURRENCY",
        "Đá quý dùng cho các hệ thống đặc biệt.",
        "💎",
        999999
    ),

    Item(
        "IT0502",
        "🔷 Magic Crystal",
        "CURRENCY",
        "Tinh thể ma thuật có giá trị cao.",
        "🔷",
        999999
    ),

    Item(
        "IT0503",
        "🪙 Dungeon Token",
        "CURRENCY",
        "Token nhận được từ Dungeon.",
        "🪙",
        999999
    ),


    # =====================================================
    # 🔑 KEY
    # =====================================================

    Item(
        "IT0601",
        "🔑 Dungeon Key",
        "KEY",
        "Dùng để mở một Dungeon.",
        "🔑",
        10
    ),

    Item(
        "IT0602",
        "🗝️ Ancient Key",
        "KEY",
        "Chìa khóa của một khu vực cổ đại.",
        "🗝️",
        1
    ),

    Item(
        "IT0603",
        "🔐 Boss Key",
        "KEY",
        "Dùng để mở cánh cửa dẫn tới Boss.",
        "🔐",
        1
    ),

    Item(
        "IT0604",
        "🗝️ Treasure Key",
        "KEY",
        "Mở một rương kho báu đặc biệt.",
        "🗝️",
        10
    ),


    # =====================================================
    # 🌟 SPECIAL
    # =====================================================

    Item(
        "IT0701",
        "🌠 Star Fragment",
        "SPECIAL",
        "Mảnh vỡ của một ngôi sao bí ẩn.",
        "🌠",
        99
    ),

    Item(
        "IT0702",
        "👁️ Demon Eye",
        "SPECIAL",
        "Con mắt của một con quỷ cổ đại.",
        "👁️",
        99
    ),

    Item(
        "IT0703",
        "🧿 Void Core",
        "SPECIAL",
        "Lõi năng lượng đến từ hư không.",
        "🧿",
        10
    ),

    Item(
        "IT0704",
        "🌌 Soul Fragment",
        "SPECIAL",
        "Mảnh linh hồn còn sót lại.",
        "🌌",
        50
    ),

    Item(
        "IT0705",
        "👑 King's Seal",
        "SPECIAL",
        "Ấn ký của một vị vua đã biến mất.",
        "👑",
        1
    ),
]


# =========================================================
# ITEM DICTIONARY
# =========================================================

ITEMS_DICT = {
    item._ID: item
    for item in ITEMS
}