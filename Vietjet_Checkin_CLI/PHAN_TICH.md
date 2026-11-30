# PHÂN TÍCH — VIETJET CHECK-IN CLI

## 1. Mô hình dữ liệu

Mỗi hành khách được lưu trong list con theo cấu trúc:

`[mã đặt chỗ, họ tên, hành lý ký gửi (kg)]`

Danh sách `passengers` luôn được sắp tăng dần theo mã đặt chỗ. Mã được chuẩn hóa thành chữ hoa trước khi xử lý; định dạng hợp lệ là hai chữ cái theo sau bởi ba chữ số.

## 2. Input/Output và các trường hợp biên

### Chức năng 1 — Xem danh sách

- **Input:** Cách xem: `1` toàn bộ, `2` k người đầu, `3` k người cuối. Với lựa chọn 2 hoặc 3, nhập thêm k.
- **Output:** In các hành khách theo số thứ tự. Lựa chọn 1 in thêm `Tổng: <n> hành khách`.
- **Trường hợp biên:** Nếu k lớn hơn số hành khách, slicing trả về toàn bộ danh sách. Nếu k không phải số nguyên dương (0, số âm, số thập phân, chữ hoặc rỗng), in `Lỗi: Số hành khách phải là số nguyên dương`. Nếu menu phụ không phải 1, 2, 3, in `Lựa chọn không hợp lệ.`

### Chức năng 2 — Check-in hành khách

- **Input:** Mã đặt chỗ, họ tên, hành lý ký gửi (kg).
- **Output thường:** Thêm hành khách tại vị trí đúng thứ tự tăng dần và in `Đã check-in <mã> ở vị trí <i>/<n>.`
- **Bẫy dữ liệu:**
  - Mã sai định dạng (không đúng 2 chữ cái + 3 chữ số): `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`.
  - Mã đã tồn tại: `Lỗi: Mã đặt chỗ <MÃ> đã được check-in`.
  - Họ tên trống: `Lỗi: Họ tên không được để trống`.
  - Hành lý không phải số nguyên từ 0 đến 40: `Lỗi: Hành lý phải là số nguyên từ 0 đến 40`.
- **Trường hợp biên:** Mã nhỏ hơn mọi mã được chèn đầu danh sách; mã lớn hơn mọi mã được chèn cuối danh sách.
- **Đảm bảo dữ liệu:** Tất cả trường được kiểm tra trước khi chèn, nên thao tác lỗi không làm thay đổi danh sách.

### Chức năng 3 — Tra cứu mã đặt chỗ

- **Input:** Cách tìm `1` tuần tự hoặc `2` có dừng sớm, sau đó nhập mã đặt chỗ.
- **Output:** Nếu tìm thấy, in mã, họ tên, kg và số lần so sánh mã. Nếu không thấy, in `không có <mã>` cùng số lần so sánh.
- **Tìm tuần tự:** So sánh từ đầu đến cuối, không tận dụng thứ tự đã sắp xếp.
- **Tìm có dừng sớm:** Sau khi so sánh mã hiện tại, nếu mã hiện tại lớn hơn mã cần tìm thì dừng ngay.
- **Menu phụ sai:** In `Lựa chọn không hợp lệ.`

### Chức năng 4 — Thống kê hành lý

- **Input:** Danh sách hành khách.
- **Output:** Tổng số kg hành lý và số hành khách có hành lý vượt 20 kg.
- **Cách làm:** Duyệt danh sách một lần, cập nhật hai biến `total_kg` và `over_20_count`. Không tạo list chứa các hành khách thỏa điều kiện.

### Chức năng 5 — Thoát

- **Input:** Chọn `5`.
- **Output:** `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` rồi kết thúc chương trình.

## 3. Bảng so sánh số lần tìm kiếm trên 6 hành khách mẫu

Danh sách mã: `AB123`, `BK207`, `CK310`, `DN452`, `HV518`, `QT609`.

Mỗi lần kiểm tra một mã trong danh sách được tính là một lần so sánh.

| Mã cần tìm | Tìm tuần tự | Tìm có dừng sớm | Giải thích |
|---|---:|---:|---|
| DN452 | 4 | 4 | Tìm thấy ở vị trí thứ 4 |
| CA000 | 6 | 3 | Dừng khi gặp CK310 > CA000 |
| AA000 | 6 | 1 | Dừng ngay tại AB123 > AA000 |
| ZZ999 | 6 | 6 | Mã lớn hơn mọi mã, phải duyệt hết |

**Khi nào dừng sớm có lợi?** Khi mã cần tìm nhỏ hơn một mã xuất hiện sớm trong danh sách và không tồn tại, thuật toán có thể dừng trước khi duyệt hết. Với CA000 và AA000, số so sánh giảm (CA000: 3 thay vì 6; AA000: 1 thay vì 6).

**Khi nào không có lợi?** Khi mã nằm gần cuối hoặc lớn hơn mọi mã trong danh sách, thuật toán vẫn phải duyệt gần như/toàn bộ danh sách. Với DN452 số lần so sánh bằng tìm tuần tự; với ZZ999 cũng bằng nhau.

**Độ phức tạp thời gian xấu nhất:**
- Tìm tuần tự: O(n).
- Tìm có dừng sớm: O(n), vì trường hợp mã nằm cuối hoặc lớn hơn mọi mã vẫn cần duyệt n phần tử.

## 4. Độ phức tạp của check-in

Để chèn giữ thứ tự:
1. Duyệt tìm vị trí đầu tiên có mã lớn hơn mã mới: tối đa n lần so sánh, O(n).
2. Chèn vào list tại vị trí đó. Trong trường hợp chèn đầu danh sách, các phần tử phía sau phải dịch chuyển; tối đa n phần tử, O(n).

Vì vậy, tổng thời gian check-in là **O(n)**. Việc chèn chỉ cần O(1) bộ nhớ phụ ngoài phần tử hành khách mới.

## 5. Vì sao thống kê hành lý dùng O(1) bộ nhớ phụ?

Hàm thống kê chỉ dùng hai biến tích lũy `total_kg` và `over_20_count`, rồi duyệt từng hành khách. Không tạo danh sách mới bằng list comprehension hoặc `filter()` để chứa các hành khách có hành lý trên 20 kg. Số biến phụ không tăng theo n, do đó bộ nhớ phụ là **O(1)**.

## 6. Tóm tắt Big-O

| Chức năng | Thời gian | Bộ nhớ phụ |
|---|---:|---:|
| Xem toàn bộ danh sách | O(n) | O(1) nếu in trực tiếp |
| Xem k người đầu/cuối | O(k) để tạo lát cắt | O(k) do tạo danh sách kết quả |
| Check-in giữ thứ tự | O(n) | O(1) ngoài phần tử mới |
| Tìm tuần tự | O(n) | O(1) |
| Tìm có dừng sớm | O(n) xấu nhất | O(1) |
| Thống kê hành lý | O(n) | O(1) |
