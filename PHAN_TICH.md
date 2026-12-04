# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng                | Dữ liệu nhập (kiểu)           | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|--------------------------|-------------------------------|---|---|
| xem sao kê               | k: int                        | in k giao dịch mới nhất, mới trước cũ sau | k > số giao dịch: in tất cả; lịch sử rỗng: không in gì; k không hợp lệ: báo lỗi |
| ghi giao dịch            | content: str, amount_text: str| thêm giao dịch mới, trả về giao dịch vừa thêm | nội dung trống; tiền = 0; chữ; số thực; chỉ nhập dấu|
| quan sát dung lượng list | n: int                        | các mốc (số phần từ, dung lượng bytes) | n > khoảng 1-100 hoặc không phải số nguyên |
| Đo hiệu năng             | sizes: list[int]              | bảng thời gian 2 thuật toán (ms) | dữ liệu lớn, thời gian đo |
| Thoát                    | không có                      | lời chào kết thúc | chọn menu không hợp lệ |

## 2. Luồng chương trình
tạo danh sách giao dịch mẫu
hiển thị menu
nhập lựa chọn
    1. xem sao kê
        nhập k
        lấy k giao dịch mới nhất
        in kq
    2. ghi giao dịch
        nhập nd
        nhập số tiền
        kiểm tra dl
        thêm giao dịch
    3. quan sát dung lượng
        nhập n
        thêm n phần tử
        ghi lại các mốc thay đổi
    4. đo hiệu năng
        chạy 2 giải pháp
        in thời gian
    5. thoát
    khác. báo lỗi
quay lại menu

## 3. insert(0) và đọc từ cuối

Phiên bản Python, máy đo:

| n      | insert(0) (ms)     | Đọc từ cuối (ms) |
|--------|--------------------|---|
| 20.000 | 57.951033333362524 | 1.0209000001850654 |
| 40.000 | 229.81933333327711 | 3.9572333334945142 |
| 80.000 | 1190.2894666667028 | 5.923633333319837 |

## 4. Mốc dung lượng list (n = 40)

| Số phần tử | getsizeof (byte) | Tăng thêm |
|--- |---|---|
| 0  | 56 | 0 |
| 1  | 88 | 32 |
| 5  | 120 | 32 |
| 9  | 184| 64 |
| 17 | 248 | 64 |

Vì sao append tính trung bình vẫn nhanh:
append() thường thực hiện nhanh vì Python dự phòng sẵn một phần dung lượng cho list. Khi thêm phần tử, nếu vẫn còn chỗ trống thì phần tử được thêm trực tiếp. Khi list hết chỗ, Python mới cấp phát vùng nhớ lớn hơn và chuyển các phần tử sang vùng nhớ mới.
Vì vậy, dù đôi lúc việc cấp phát lại tốn thời gian, xét trên nhiều lần thêm phần tử thì append() có độ phức tạp trung bình là O(1).