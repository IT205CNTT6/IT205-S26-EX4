from abc import ABC, abstractmethod


class Equipment(ABC):

    @abstractmethod
    def calculate_total_damage(self) -> float:
        pass


class Weapon(Equipment):

    def __init__(self, name: str, base_damage: int, upgrade_level: int = 0):
        self.name = name
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self) -> float:
        return self.base_damage + (self.upgrade_level * 10)

    def __gt__(self, other) -> bool:
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể dung hợp/so sánh giữa các trang bị!")
        return self.calculate_total_damage() > other.calculate_total_damage()

    def __add__(self, other):
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể dung hợp/so sánh giữa các trang bị!")

        fusion_name = f"Fusion({self.name} + {other.name})"
        new_base_damage = self.base_damage + other.base_damage
        new_upgrade_level = self.upgrade_level + other.upgrade_level

        return Weapon(fusion_name, new_base_damage, new_upgrade_level)


class MagicMixin:

    def __init__(self, magic_power: int):
        self.magic_power = magic_power

    def cast_glow(self) -> str:
        return f"✨ {self.name} đang phát sáng luồng ánh sáng ma thuật!"


class MagicSword(Weapon, MagicMixin):

    def __init__(
        self, name: str, base_damage: int, upgrade_level: int, magic_power: int
    ):
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self) -> float:
        physical_damage = Weapon.calculate_total_damage(self)
        return physical_damage + self.magic_power


def get_valid_input(prompt: str, min_val: int = 1) -> int:
    while True:
        try:
            val = int(input(prompt))
            if val < min_val:
                print(f"Giá trị phải lớn hơn hoặc bằng {min_val}!")
                continue
            return val
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")


def display_menu() -> None:
    print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================")
    print("1. Xem kho vũ khí & Sát thương tổng")
    print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
    print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
    print("4. Thẩm định vũ khí (So sánh lớn hơn)")
    print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
    print("6. Thoát game")
    print("======================================================")


def main():
    inventory = []

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
                if not inventory:
                    print("Kho vũ khí hiện đang trống.")
                    print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
                    continue

                print(
                    f"{'STT':<5} | {'Tên vũ khí':<25} | {'Loại':<12} "
                    f"| {'Cấp':<5} | {'Sát thương tổng'}"
                )
                print("-" * 70)
                for idx, item in enumerate(inventory, 1):
                    type_name = item.__class__.__name__
                    print(
                        f"{idx:<5} | {item.name:<25} | {type_name:<12} | "
                        f"{item.upgrade_level:<5} | "
                        f"{item.calculate_total_damage():.0f}"
                    )

            case "2":
                print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")
                name = input("Nhập tên vũ khí: ").strip().title()
                base_dmg = get_valid_input("Nhập sát thương gốc: ")
                level = get_valid_input("Nhập cấp cường hóa: ", min_val=0)

                w = Weapon(name, base_dmg, level)
                inventory.append(w)

                print("\n>> Rèn vũ khí vật lý thành công!")
                print(f"Tên vũ khí: {w.name}")
                print(f"Loại: Weapon")
                print(f"Cấp cường hóa: {w.upgrade_level}")
                print(f"Sát thương tổng: {w.calculate_total_damage():.0f}")

            case "3":
                print("\n--- RÈN KIẾM MA THUẬT ---")
                name = input("Nhập tên kiếm ma thuật: ").strip().title()
                base_dmg = get_valid_input("Nhập sát thương gốc: ")
                level = get_valid_input("Nhập cấp cường hóa: ", min_val=0)
                magic_p = get_valid_input("Nhập sức mạnh phép thuật: ")

                ms = MagicSword(name, base_dmg, level, magic_p)
                inventory.append(ms)

                print("\n>> Rèn kiếm ma thuật thành công!")
                print(f"Tên vũ khí: {ms.name}")
                print(f"Loại: MagicSword")
                print(f"Cấp cường hóa: {ms.upgrade_level}")
                print(f"Sát thương gốc: {ms.base_damage}")
                print(f"Sức mạnh phép thuật: {ms.magic_power}")
                print(f"Sát thương tổng: {ms.calculate_total_damage():.0f}")
                print(ms.cast_glow())

            case "4":
                print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
                if len(inventory) < 2:
                    print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
                    continue

                item1 = inventory[0]
                item2 = inventory[1]

                print(
                    f"Vũ khí thứ nhất:\n{item1.name} | "
                    f"Loại: {item1.__class__.__name__} | "
                    f"Sát thương: {item1.calculate_total_damage():.0f}\n"
                )
                print(
                    f"Vũ khí thứ hai:\n{item2.name} | "
                    f"Loại: {item2.__class__.__name__} | "
                    f"Sát thương: {item2.calculate_total_damage():.0f}\n"
                )

                try:
                    if item1 > item2:
                        print(f"Kết quả: {item1.name} mạnh hơn {item2.name}.")
                    elif item2 > item1:
                        print(f"Kết quả: {item2.name} mạnh hơn {item1.name}.")
                    else:
                        print("Kết quả: Hai vũ khí có sức mạnh ngang nhau.")
                except TypeError as e:
                    print(f"Lỗi hệ thống thẩm định: {e}")

            case "5":
                print("\n--- DUNG HỢP VŨ KHÍ ---")
                if len(inventory) < 2:
                    print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
                    continue

                print("Đang dung hợp 2 vũ khí đầu tiên trong kho...")
                item1 = inventory.pop(0)
                item2 = inventory.pop(0)

                print(
                    f"Vũ khí 1: {item1.name} | Cấp: {item1.upgrade_level} "
                    f"| Sát thương: {item1.calculate_total_damage():.0f}"
                )
                print(
                    f"Vũ khí 2: {item2.name} | Cấp: {item2.upgrade_level} "
                    f"| Sát thương: {item2.calculate_total_damage():.0f}"
                )

                try:
                    new_weapon = item1 + item2
                    inventory.insert(0, new_weapon)

                    print("\n>> Dung hợp vũ khí thành công!")
                    print(f"Đã xóa khỏi kho: {item1.name}")
                    print(f"Đã xóa khỏi kho: {item2.name}")
                    print(f"\nVũ khí mới: {new_weapon.name}")
                    print(f"Loại: {new_weapon.__class__.__name__}")
                    print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
                    print(
                        f"Sát thương tổng: "
                        f"{new_weapon.calculate_total_damage():.0f}"
                    )
                except TypeError as e:
                    print(f"Lỗi hệ thống dung hợp: {e}")
                    inventory.insert(0, item2)
                    inventory.insert(0, item1)

            case "6":
                print("\nThoát Lò Rèn. Hẹn gặp lại Anh hùng!")
                break
            case _:
                print("Chức năng không hợp lệ. Vui lòng chọn lại từ 1 đến 6.")


if __name__ == "__main__":
    main()