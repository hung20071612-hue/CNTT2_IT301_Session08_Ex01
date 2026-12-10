"""Chương trình menu dòng lệnh lệnh chuyển tiền chờ Agribank. Chạy: python main.py"""
from lenh_cho import make_line, money, submit, pending_total, process, bench_drain, memory_per_item

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AGRIBANK - LỆNH CHUYỂN TIỀN CHỜ XỬ LÝ =====")
    print("1. Xem lệnh chờ")
    print("2. Nhập lệnh")
    print("3. Xử lý lệnh")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    line = make_line()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            hien_tai = line.head
            while hien_tai is not None:
                ma, tk, tien = hien_tai.value
                print(f"{ma} | {tk} | {money(tien)}")
                hien_tai = hien_tai.next
            print(f"Tổng: {line.size} lệnh, {money(pending_total(line))}")
        elif chon == "2":
            tai_khoan = input("Tài khoản nhận: ")
            so_tien = input("Số tiền: ")
            try:
                ma, _, tien = submit(line, tai_khoan, so_tien)
                print(f"Đã nhập {ma}: {money(tien)}. Còn {line.size} lệnh chờ.")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif chon == "3":
            so_lenh = input("Số lệnh cần xử lý: ")
            try:
                da_xu_ly = process(line, so_lenh)
                for ma, _, tien in da_xu_ly:
                    print(f"Đã xử lý {ma}: {money(tien)}")
                print(f"Còn {line.size} lệnh chờ.")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif chon == "4":
            print("n | pop(0) (ms) | remove_first (ms)")
            for n, ms_list, ms_dslk in bench_drain(SIZES):
                print(f"{n} | {ms_list:.1f} | {ms_dslk:.1f}")
            o_list, o_node = memory_per_item()
            print(f"Bộ nhớ mỗi phần tử: list {o_list:g} byte, node {o_node} byte")
        elif chon == "5":
            print("Agribank cảm ơn quý khách!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()