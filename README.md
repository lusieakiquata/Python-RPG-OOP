# Python-RPG-OOP — Game nhập vai console bằng Python

Game RPG chạy trên terminal, viết hoàn toàn bằng Python thuần với kiến trúc hướng đối tượng: chọn nhân vật, chiến đấu theo lượt với quái và boss, nhặt đồ, quay gacha vũ khí, lên cấp mở kỹ năng và lưu tiến trình ra file JSON.

**3 lớp nhân vật · 15 quái + 1 boss · 45 vũ khí · 40 vật phẩm · 35 kỹ năng**

---

## Tính năng

- **3 nhân vật**: Cung Thủ (nhanh, crit cao), Pháp Sư (sát thương phép), Kỵ Sĩ (trâu bò, cân bằng) — mỗi lớp có cây kỹ năng riêng.
- **Chiến đấu theo lượt**: thứ tự hành động theo tốc độ, chí mạng, hồi chiêu kỹ năng (cooldown), kỹ năng gây sát thương theo hệ số `AT × DameSC × 100/(100 + DF)`.
- **Hệ thống hiệu ứng**: 10 trạng thái điều khiển/đặc biệt (Freeze, Stun, Silence, Sleep, Blind, Fear, Reflect, Thorns, Lifesteal, Double Attack) cùng buff/debuff/DoT có màu riêng trong terminal (ví dụ ArmorBreak, Fire, AT_Buff).
- **Quái & boss**: 15 quái thường (Goblin, Sói hoang, …) và boss **Dragon Lord** 1000 HP; mỗi con có bộ kỹ năng và bảng rơi đồ riêng theo xác suất.
- **Gacha vũ khí**: 45 vũ khí chia 5 độ hiếm với tỉ lệ 50% Common / 30% Rare / 15% Epic / 4% Legendary / 1% Mythic, mỗi lượt 500 vàng. Vũ khí có bonus chỉ số, passive, on-hit và kỹ năng riêng.
- **Vật phẩm**: 40 item (thuốc, nguyên liệu chế tạo…), xếp chồng theo `MaxStack`, dùng được từ menu túi đồ.
- **Lên cấp**: EXP đầy → tăng cấp, cộng chỉ số và tự học kỹ năng theo mốc level trong skill tree.
- **Lưu / tải game**: nhiều slot, ghi ra `Saves/saveN.json`; tự chọn đường dẫn phù hợp khi chạy bản đóng gói bằng PyInstaller.

## Menu trong game

```
[1] Đánh quái   [2] Đánh Boss   [3] Gacha      [4] Nghỉ ngơi   [5] Vũ khí
[6] Túi đồ      [7] Kỹ năng     [8] Thông tin  [9] Lưu game    [0] Thoát
```

---

## Cài đặt và chạy

Yêu cầu **Python 3.10+** (mã nguồn dùng cú pháp `match/case`); không cần thư viện ngoài.

```bash
python Main.py
```

Hoặc chạy bản đóng gói sẵn **`RPG-Game.exe`** (PyInstaller, không cần cài Python).

> Chạy trong Windows Terminal để hiển thị đúng emoji/màu ANSI. Khi chạy từ thư mục khác, chương trình vẫn đọc/ghi save tương đối theo vị trí file nguồn (hoặc cạnh file `.exe`).

---

## Kiến trúc OOP

| Module | Vai trò |
|---|---|
| `character/character.py` | Lớp cơ sở `character`: HP, AT, DF, SPD, crit, buff, hiệu ứng, skill |
| `character/Player.py` | `Player` kế thừa `character`: EXP, level, vàng, túi đồ, vũ khí, skill tree |
| `character/Roles.py` | `Archer`, `Mage`, `Knight` kế thừa `Player` với chỉ số & trang bị khởi đầu |
| `character/Monster.py` | `Monster` kế thừa `character`: EXP/vàng thưởng, drop, vũ khí có thể rơi |
| `character/Data_Monster.py` | Dữ liệu 15 quái + boss `Dragon Lord` |
| `character/Drop.py` | Sinh vật phẩm rơi theo xác suất (`chance, min, max`) |
| `Skill/Skill.py` | Một kỹ năng: hệ số sát thương, cooldown, danh sách hiệu ứng kèm xác suất |
| `Skill/*Skills.py` | 35 kỹ năng chia theo lớp (Warrior/Mage/Archer) + kỹ năng đặc biệt |
| `effect/*.py` | Hiệu ứng: buff/debuff/control/DoT, thời lượng, màu hiển thị |
| `Item/`, `weapon/`, `data/` | Vật phẩm, vũ khí và dữ liệu vũ khí |
| `Battle.py` | Vòng lặp trận đấu: reset → passive → lượt → hành động → kết thúc → hồi chiêu |
| `Save/SaveManager.py` | Lưu/tải JSON: tên, level, chỉ số, vũ khí, inventory, kỹ năng |
| `ui/Menu.py` | Toàn bộ menu, khung viền và thông báo |
| `Game.py` / `Main.py` | Điều phối trạng thái game và điểm vào chương trình |

```
Main.py
├── Game.py              # menu chính, vòng chơi, điều hướng
├── Battle.py            # trận đấu theo lượt
├── Gacha.py             # quay vũ khí theo độ hiếm
├── character/           # character, Player, Roles, Monster, drop
├── Skill/               # kỹ năng và skill tree
├── effect/              # buff / debuff / DoT
├── Item/                # vật phẩm
├── weapon/              # lớp vũ khí
├── data/                # dữ liệu vũ khí
├── Save/                # SaveManager
├── Saves/               # file save JSON
└── ui/                  # menu terminal
```

## Định dạng file save

```json
{
  "Name": "Kiem si",
  "Level": 1,
  "EXP": 0,
  "Gold": 1000,
  "HP": 1000,
  "MaxHP": 1000,
  "AT": 37,
  "DF": 20,
  "SPD": 10,
  "Crit": 10,
  "Weapon": "4444",
  "Inventory": ["0000", "0038"],
  "Skills": [],
  "Item": {}
}
```

## Ghi chú & hạn chế

- Game ở phiên bản **v0.1** (menu Credits), nội dung tiếng Việt, hiện chơi trên terminal.
- Chức năng **Setting** trong menu chính chưa được cài đặt.
- `RPG-Game.exe` là bản đóng gói cũ (PyInstaller) được commit kèm trong repo; muốn bản mới nhất nên chạy từ mã nguồn.
- Chưa có cân bằng số liệu chính thức — chỉ số quái, vũ khí và kỹ năng đang được tinh chỉnh dần.

## Hướng phát triển

- Hoàn thiện Setting (âm thanh, độ khó, ngôn ngữ).
- Thêm bản đồ/khu vực và chuỗi nhiệm vụ thay cho đánh quái ngẫu nhiên.
- Shop mua bán vật phẩm bằng vàng, chế tạo từ nguyên liệu rơi ra.
- Tách phần hiển thị khỏi logic để dễ chuyển sang giao diện đồ hoạ sau này.
