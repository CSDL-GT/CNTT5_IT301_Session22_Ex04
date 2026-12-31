"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove. Chạy: python main.py"""
from nhap_lo import make_stock, parse_batch, first_duplicate, import_batch, position_of


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Giữ tập known và từ điển positions song song với list stock."""
    stock = make_stock()
    known = set(stock)
    positions = {code: idx for idx, code in enumerate(stock, 1)}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            for idx, code in enumerate(stock, 1):
                print(f"{idx}. {code}")
            print(f"Có {len(stock)} mã")
        elif choice == "2":
            text = input("Các mã (cách nhau bởi dấu phẩy): ")
            try:
                codes = parse_batch(text)
                dup = first_duplicate(codes)
                if dup is None:
                    print(f"Lô {len(codes)} mã: không có mã lặp")
                else:
                    first_pos, dup_pos = dup
                    print(f"Lô {len(codes)} mã: mã thứ {dup_pos} lặp lại mã thứ {first_pos} ({codes[dup_pos - 1]})")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            text = input("Các mã (cách nhau bởi dấu phẩy): ")
            try:
                codes = parse_batch(text)
                old_len = len(stock)
                added, skipped = import_batch(stock, known, codes)
                for idx in range(old_len, len(stock)):
                    positions[stock[idx]] = idx + 1
                print(f"Đã nhập {added} mã, bỏ {len(skipped)} mã trùng")
                if skipped:
                    print("Mã bị bỏ: " + ", ".join(skipped))
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            text = input("Mã cần tra: ")
            try:
                pos = position_of(positions, text)
                if pos is None:
                    print(f"Chưa có mã {text.strip().upper()}")
                else:
                    print(f"Mã {text.strip().upper()} ở vị trí {pos}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "5":
            print(f"Hệ thống có {len(stock)} mã. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
