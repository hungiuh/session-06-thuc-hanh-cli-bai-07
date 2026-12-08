# Phân tích và thiết kế: minigame Shopee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Ghi lượt | Chuỗi mã 0–999999 | `Đã ghi lượt của <6 chữ số>. Tổng <n> lượt.` | `Lỗi: Mã người dùng phải là số từ 0 đến 999999` |
| 2. Danh sách | Chọn giải pháp 1 hoặc 2 | `<k> người chơi: <10 mã đầu>` | Menu phụ sai: `Lựa chọn không hợp lệ.`; danh sách rỗng in `0 người chơi: ` |
| 3. Số lượt | Chuỗi mã 0–999999 | `<mã> đã lắc <n> lượt.` | Cùng thông báo mã sai |
| 4. Đo | Không nhập thêm | Bảng thời gian hai giải pháp | Không có bẫy dữ liệu |
| 5. Thoát | Chọn 5 | `Đã khóa minigame. Tạm biệt!` | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình
1. Tạo list 8 lượt mẫu.
2. Lặp menu chính; đọc và xử lý lựa chọn.
3. Với chức năng 1, ép chuỗi sang số nguyên và kiểm tra khoảng 0–999999 rồi nối vào cuối list.
4. Với chức năng 2, đọc menu phụ, gọi giải pháp 1 hoặc 2 và in tối đa 10 mã có định dạng đủ 6 chữ số.
5. Với chức năng 3, kiểm tra mã và đếm số phần tử bằng vòng duyệt.
6. Với chức năng 4, đo cả hai giải pháp.
7. Chức năng 5 kết thúc.

## 3. Hai giải pháp

### Giải pháp 1
Vòng ngoài duyệt từng mã; với mỗi mã, dùng `in` trên list kết quả để kiểm tra đã xuất hiện chưa.

### Giải pháp 2
Tận dụng khoảng mã nhỏ và liên tục: tạo mảng đánh dấu `bytearray(MAX_ID + 1)`, một byte cho mỗi mã. Duyệt list một lượt; mã lần đầu chưa đánh dấu thì thêm vào kết quả và đánh dấu.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | O(n²) trong trường hợp xấu; n=2000 khoảng 5.44 ms, n=8000 khoảng 85.99 ms | O(n); n=2000 khoảng 0.27 ms, n=8000 khoảng 0.48 ms |
| Bộ nhớ phụ (getsizeof) | List kết quả; không có bảng đánh dấu riêng | `bytearray` 1.000.000 phần tử, khoảng 1.000.001 byte; cộng list kết quả |
| Độ dễ đọc | Rất dễ hiểu | Dễ, vì dùng ý tưởng đánh dấu |
| Dễ bảo trì | Phụ thuộc API list | Phụ thuộc khoảng mã cố định 0–999999 |
| Phù hợp đợt 12.12 | Không, lớn dữ liệu sẽ chậm | Rất phù hợp vì một lượt và miền mã đã biết |

Phiên bản Python, máy đo:

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 2.000 | 5.44 | 0.27 |
| 4.000 | 21.72 | 0.39 |
| 8.000 | 85.99 | 0.48 |

Lựa chọn và lý do:
Chọn giải pháp 2. Mã người dùng bị giới hạn trong miền 0–999999 nên `bytearray` kích thước cố định 1.000.000 byte là đánh đổi bộ nhớ chấp nhận được để đạt O(n) và xử lý 300.000 lượt dưới 1 giây. Giải pháp 1 xét khoảng n(n+1)/2 phần tử trong trường hợp xấu nhất nên tăng gần bậc hai.
