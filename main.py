"""Chương trình menu dòng lệnh minigame Shopee. Chạy: python main.py"""
from lac_xu import make_turns, add_turn, unique_v1, unique_v2, count_turns, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SHOPEE - MINIGAME LẮC XU =====")
    print("1. Ghi lượt tham gia")
    print("2. Danh sách người chơi")
    print("3. Số lượt của một người")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    turns = make_turns()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            try:
                text = input("Mã người dùng: ").strip()
                user_id = add_turn(turns, text)
                print(f"Đã ghi lượt của {user_id:06d}. Tổng {len(turns)} lượt.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            print("1. Giải pháp 1  2. Giải pháp 2")
            solution = input("Chọn giải pháp: ").strip()
            if solution == "1":
                players = unique_v1(turns)
            elif solution == "2":
                players = unique_v2(turns)
            else:
                print("Lựa chọn không hợp lệ.")
                continue
            formatted = ", ".join(f"{user_id:06d}" for user_id in players)
            print(f"{len(players)} người chơi: {formatted}")
        elif choice == "3":
            try:
                text = input("Mã người dùng: ").strip()
                user_id = int(text)
                if text == "" or user_id < 0 or user_id > 999999:
                    raise ValueError
                count = count_turns(turns, user_id)
                print(f"{user_id} đã lắc {count} lượt.")
            except (TypeError, ValueError):
                print("Lỗi: Mã người dùng phải là số từ 0 đến 999999")
        elif choice == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, elapsed_v1, elapsed_v2 in benchmark(SIZES):
                print(f"{n} | {elapsed_v1:.1f} | {elapsed_v2:.1f}")
        elif choice == "5":
            print("Đã khóa minigame. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
