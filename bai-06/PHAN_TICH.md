# Phân tích và thiết kế: lệnh chờ Agribank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lệnh chờ | Chọn `1` (`str`) | In từng lệnh dạng `<mã> \| <tài khoản> \| <tiền>` từ `head` đến `tail` và dòng `Tổng: <n> lệnh, <tổng tiền>` | Danh sách rỗng (`size == 0`) -> chỉ in `Tổng: 0 lệnh, 0đ` |
| 2. Nhập lệnh | Tài khoản nhận (`str` 13 chữ số), số tiền (`str` chuyển sang `int` từ `10.000` đến `500.000.000`) | Tạo mã `LCxxxx` tăng dần và in `Đã nhập <mã>: <tiền>. Còn <size> lệnh chờ.` (nhập sau khi đã xử lý hết vẫn tiếp tục mã kế tiếp) | Tài khoản không đủ 13 chữ số hoặc chứa ký tự không phải số -> `Lỗi: Số tài khoản phải gồm 13 chữ số`; tiền ngoài `10.000`–`500.000.000`, số thập phân, âm hoặc rỗng -> `Lỗi: Số tiền phải là số nguyên từ 10.000 đến 500.000.000` |
| 3. Xử lý lệnh | Số lệnh `k` (`str` chuyển sang `int` nguyên dương) | Lấy tối đa `k` lệnh từ `head`, in từng dòng `Đã xử lý <mã>: <tiền>` và `Còn <size> lệnh chờ.` (`k > size` thì xử lý hết và đưa `head`, `tail` về `None`) | `k <= 0`, số thập phân hoặc chữ -> `Lỗi: Số lệnh phải là số nguyên dương`; hàng đợi đang trống -> `Lỗi: Không có lệnh chờ xử lý` |
| 4. Đo so sánh với list | Chọn `4` (`str`) | Bảng `n \| pop(0) (ms) \| remove_first (ms)` với `n = 10000, 20000, 40000` và dòng `Bộ nhớ mỗi phần tử: list 8 byte, node 152 byte` | Dựng sẵn dữ liệu trước khi bấm giờ để chỉ đo phần lấy hết từ đầu |
| 5. Thoát | Chọn `5` (`str`) | `Agribank cảm ơn quý khách!` | Nhập ngoài `1`–`5` -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Khởi tạo `line = make_line()` gồm 4 lệnh mẫu, sau đó lặp vô hạn để in menu 5 chức năng và đọc lựa chọn của người dùng:
- Chọn `1`: duyệt từ `line.head` tới `None` để in từng lệnh `<mã> | <tài khoản> | <tiền>`, rồi gọi `pending_total(line)` in `Tổng: <size> lệnh, <tổng tiền>`.
- Chọn `2`: đọc tài khoản nhận và số tiền, gọi `submit(line, tai_khoan, so_tien)` để kiểm tra và nối node mới vào `tail`, in `Đã nhập <mã>: <tiền>. Còn <size> lệnh chờ.`; nếu dữ liệu sai thì bắt `ValueError` và in `Lỗi: <thông báo>`.
- Chọn `3`: đọc số lệnh `k`, gọi `process(line, so_lenh)` để lấy tối đa `k` lệnh từ `head`, in từng lệnh đã xử lý và số lệnh còn lại; nếu sai báo `Lỗi: <thông báo>`.
- Chọn `4`: gọi `bench_drain(SIZES)` in bảng thời gian lấy hết phần tử, sau đó gọi `memory_per_item()` in số byte mỗi ô `list` và mỗi `Node`.
- Chọn `5`: in `Agribank cảm ơn quý khách!` và thoát vòng lặp; nhập khác `1`–`5` thì báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Thời gian

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Lấy một phần tử ở đầu | $O(n)$ | $O(1)$ | `list.pop(0)` phải dịch toàn bộ $n - 1$ phần tử phía sau sang trái 1 ô; `remove_first()` chỉ cập nhật con trỏ `head = head.next` và giảm `size` |
| Lấy hết n phần tử | $O(n^2)$ | $O(n)$ | `pop(0)` lặp $n$ lần tốn $(n-1) + (n-2) + \dots + 0 = \frac{n(n-1)}{2}$ lượt dịch; `remove_first()` lặp $n$ lần mất $n \times O(1)$ |

Phiên bản Python, máy đo: Python 3.10.16

| n | pop(0) (ms) | remove_first (ms) |
|---|---|---|
| 10.000 | 10.9 | 5.7 |
| 20.000 | 38.7 | 9.8 |
| 40.000 | 152.9 | 22.2 |

Khi $n$ tăng gấp đôi (từ `10.000` lên `20.000` rồi `40.000`), cột `pop(0)` tăng khoảng **3,5–4 lần** mỗi nấc ($10.9 \to 38.7 \to 152.9\text{ ms}$) đúng với tốc độ tăng bậc hai $O(n^2)$, còn cột `remove_first` chỉ tăng khoảng **1,7–2,3 lần** mỗi nấc ($5.7 \to 9.8 \to 22.2\text{ ms}$) đúng với tốc độ tuyến tính $O(n)$.

## 4. Bộ nhớ

- Trên máy đo (Python 3.10.16), mỗi ô của `list` tốn **8 byte** (chỉ lưu một con trỏ tham chiếu 64-bit tới đối tượng lệnh), còn mỗi đối tượng `Node` tốn **152 byte** (`sys.getsizeof(Node(0)) = 48` byte phần đầu đối tượng cộng với `sys.getsizeof(Node(0).__dict__) = 104` byte từ điển thuộc tính lưu `value` và `next`).
- **Vì sao `Node` tốn bộ nhớ hơn:** `list` gom các con trỏ nằm liền kề trong một mảng cấp phát chung nên không tốn thông tin quản lý riêng cho từng ô, trong khi mỗi `Node` là một đối tượng Python độc lập mang phần header của đối tượng, con trỏ `next` liên kết tới node kế tiếp và từ điển `__dict__` riêng.
- **Chênh lệch với 40.000 lệnh:** Tổng bộ nhớ cấu trúc của `list` là $40.000 \times 8 = 320.000\text{ byte}$, của danh sách liên kết là $40.000 \times 152 = 6.080.000\text{ byte}$. Mức chênh lệch là $6.080.000 - 320.000 = 5.760.000\text{ byte} = \frac{5.760.000}{1024} = \mathbf{5.625\text{ KiB}}$ (khoảng **5,49 MiB**).

## 5. Kết luận

Agribank nên chuyển sang dùng **danh sách liên kết đơn** cho hệ thống lệnh chuyển tiền chờ xử lý. Với 40.000 lệnh cuối ngày, danh sách liên kết chỉ tốn thêm khoảng **5.625 KiB** (~5,5 MiB) bộ nhớ — mức chi phí rất nhỏ trên máy chủ hiện nay — nhưng giúp việc lấy lệnh ở đầu hàng đợi luôn đạt $O(1)$, xử lý nhanh gấp gần 7 lần so với `list.pop(0)` và không bị nghẽn khi lượng giao dịch tăng đột biến vào ngày cao điểm.