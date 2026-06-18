"""
Phân tích giải pháp:
- Dòng print báo lỗi AttributeError vì trong __init__ lớp Warrior quên gọi super().__init__(), làm mất sạch các thuộc tính name, hp, attack_power từ lớp cha Character.
- Để gọi hàm khởi tạo lớp cha trực tiếp không dùng super(), ta ghi rõ tên lớp cha: Character.__init__(self, name, hp, attack_power).
- Khi chạy đến dòng if w1 > w2, hệ thống sẽ báo lỗi TypeError vì Python không tự biết cách so sánh hai Object tự định nghĩa bằng dấu > nếu chưa được thiết lập tiêu chí.
- Để dấu > hoạt động, cần nạp chồng toán tử bằng cách định nghĩa Magic method __gt__(self, other) vào lớp Warrior. Hàm này nhận vào đúng 2 tham số là self và other.
"""

class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power

class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()


def handle_matchmaking():
    w1 = Warrior("Arthur", 1000, 150, 50)  
    w2 = Warrior("Lancelot", 900, 180, 10) 

    print(f"Chiến binh {w1.name} xuất trận!")

    if w1 > w2:
        print(f"{w1.name} mạnh hơn {w2.name}!")
    else:
        print(f"{w2.name} mạnh hơn hoặc hòa!")


while True:
    print("""
=== RIKKEI STUDIOS GAME ENGINE ===
1. Khởi chạy hệ thống ghép trận
2. Thoát hệ thống """)
    
    choice = input("Chọn chức năng (1-2): ").strip()
    
    match choice:
        case "1":
            handle_matchmaking()
        case "2":
            print("Đóng máy chủ game an toàn. Tạm biệt ông!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")