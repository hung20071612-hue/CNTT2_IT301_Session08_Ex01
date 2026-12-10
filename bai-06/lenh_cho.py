"""Nghiệp vụ lệnh chuyển tiền chờ xử lý tại Agribank.

Lệnh là tuple (mã lệnh, số tài khoản nhận, số tiền). Lệnh được xử lý theo thứ tự nhập: lấy ở head, nhập ở tail.
Danh sách lệnh là danh sách liên kết đơn có head, tail, size. Không dùng list Python để lưu danh sách lệnh.
"""
import sys
import timeit


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class OrderLine:
    """Danh sách liên kết đơn có head, tail, size; issued là số lệnh đã cấp mã."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.issued = 0

    def add_last(self, value):
        """Thêm value sau tail, tăng size."""
        node_moi = Node(value)
        if self.head is None:
            self.head = node_moi
        else:
            self.tail.next = node_moi
        self.tail = node_moi
        self.size += 1

    def remove_first(self):
        """Lấy và trả về giá trị ở head, giảm size; rỗng báo IndexError("danh sách rỗng, không có phần tử để lấy")."""
        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")
        gia_tri = self.head.value
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return gia_tri


def money(value):
    """Có sẵn. 2500000 -> "2.500.000đ"."""
    return f"{value:,}".replace(",", ".") + "đ"


def submit(line, account_text, amount_text):
    """Nhập lệnh: tài khoản đủ 13 chữ số, số tiền là số nguyên 10.000 đến 500.000.000. Mã lệnh "LC" + số lệnh đã cấp (4 chữ số).
    Lỗi: "Số tài khoản phải gồm 13 chữ số", "Số tiền phải là số nguyên từ 10.000 đến 500.000.000". Trả về lệnh vừa nhập."""
    tai_khoan = account_text.strip()
    if len(tai_khoan) != 13 or not (tai_khoan.isascii() and tai_khoan.isdigit()):
        raise ValueError("Số tài khoản phải gồm 13 chữ số")

    chuoi_tien = amount_text.strip()
    try:
        so_tien = int(chuoi_tien)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên từ 10.000 đến 500.000.000")

    if so_tien < 10000 or so_tien > 500000000:
        raise ValueError("Số tiền phải là số nguyên từ 10.000 đến 500.000.000")

    line.issued += 1
    ma_lenh = f"LC{line.issued:04d}"
    lenh = (ma_lenh, tai_khoan, so_tien)
    line.add_last(lenh)
    return lenh


def make_line():
    """Có sẵn. Danh sách mẫu 4 lệnh."""
    line = OrderLine()
    for account, amount in [("1500201234567", "2500000"), ("3100205551234", "15000000"),
                            ("1500209876543", "750000"), ("5400201112223", "120000000")]:
        submit(line, account, amount)
    return line


def pending_total(line):
    """Tổng số tiền các lệnh đang chờ, duyệt từ head."""
    tong = 0
    hien_tai = line.head
    while hien_tai is not None:
        tong += hien_tai.value[2]
        hien_tai = hien_tai.next
    return tong


def process(line, k_text):
    """Xử lý tối đa k lệnh (k nguyên dương) theo thứ tự, trả về list lệnh đã xử lý.
    Lỗi: "Số lệnh phải là số nguyên dương"; không còn lệnh: "Không có lệnh chờ xử lý"."""
    chuoi_k = k_text.strip()
    try:
        k = int(chuoi_k)
    except ValueError:
        raise ValueError("Số lệnh phải là số nguyên dương")

    if k <= 0:
        raise ValueError("Số lệnh phải là số nguyên dương")

    if line.size == 0:
        raise ValueError("Không có lệnh chờ xử lý")

    da_xu_ly = []
    so_luong = k if k < line.size else line.size
    for _ in range(so_luong):
        da_xu_ly.append(line.remove_first())
    return da_xu_ly


def bench_drain(sizes, number=1):
    """Với từng n: dựng sẵn list và OrderLine n phần tử (không tính giờ), đo (ms) lấy hết từ đầu bằng pop(0) và bằng remove_first.
    Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    ket_qua = []
    for n in sizes:
        tong_ms_list = 0.0
        tong_ms_dslk = 0.0
        for _ in range(number):
            ds_list = list(range(n))
            bat_dau = timeit.default_timer()
            while ds_list:
                ds_list.pop(0)
            tong_ms_list += (timeit.default_timer() - bat_dau) * 1000

            ds_lien_ket = OrderLine()
            for i in range(n):
                ds_lien_ket.add_last(i)
            bat_dau = timeit.default_timer()
            while ds_lien_ket.size > 0:
                ds_lien_ket.remove_first()
            tong_ms_dslk += (timeit.default_timer() - bat_dau) * 1000

        ket_qua.append((n, tong_ms_list / number, tong_ms_dslk / number))
    return ket_qua


def memory_per_item():
    """Byte cho mỗi phần tử: list = (getsizeof([0] * 1000) - getsizeof([])) / 1000; node = getsizeof(Node(0)) + getsizeof(Node(0).__dict__).
    Không tính bộ nhớ của chính giá trị. Trả về (byte mỗi ô list, byte mỗi node)."""
    o_list = (sys.getsizeof([0] * 1000) - sys.getsizeof([])) / 1000
    node_mau = Node(0)
    o_node = sys.getsizeof(node_mau) + sys.getsizeof(node_mau.__dict__)
    return (o_list, o_node)