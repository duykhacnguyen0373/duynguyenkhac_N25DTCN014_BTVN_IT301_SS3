# PHÂN TÍCH — FAHASA STOCK CLI

## 1. Mô hình dữ liệu

Mỗi đầu sách được lưu bằng một list con theo thứ tự cố định:

`[mã sách, tên sách, số cuốn tồn, giá bán (đồng)]`

Danh sách ngoài `books` chứa các đầu sách. Mã sách được chuẩn hóa về chữ hoa khi tìm kiếm và thao tác, vì vậy `fb005` và `FB005` được xem là cùng một mã.

## 2. Phân tích Input/Output

### Chức năng 1 — Xem kho sách

- **Input:** Không có.
- **Output:** In từng đầu sách kèm số thứ tự, mã, tên, số tồn và giá bán; cuối danh sách in tổng số đầu sách, tổng số cuốn và tổng giá trị tồn kho.
- **Cách tính:** Tổng giá trị tồn kho = tổng của `số cuốn tồn × giá bán` trên tất cả đầu sách.

### Chức năng 2 — Nhập sách

- **Input:** Mã sách; nếu mã đã có thì nhập số lượng cần cộng thêm; nếu mã mới thì nhập tên, giá bán và số lượng.
- **Output thường:** Mã đã có thì cộng số lượng vào tồn hiện tại; mã mới thì thêm một dòng ở cuối danh sách.
- **Bẫy dữ liệu:**
  - Mã trống: báo `Lỗi: Mã sách không được để trống`.
  - Tên sách mới trống: báo `Lỗi: Tên sách không được để trống`.
  - Giá bán không phải số nguyên dương: báo `Lỗi: Giá bán phải là số nguyên dương`.
  - Số lượng không phải số nguyên dương: báo `Lỗi: Số lượng phải là số nguyên dương`.
  - Giá trị `0`, số âm, số thập phân, chữ hoặc chuỗi rỗng đều không hợp lệ.
- **Đảm bảo dữ liệu:** Chỉ cập nhật kho sau khi mọi dữ liệu cần thiết đã được kiểm tra hợp lệ. Lỗi không làm thay đổi kho.

### Chức năng 3 — Bán sách

- **Input:** Mã sách và số lượng bán.
- **Output thường:** Trừ số lượng bán khỏi tồn kho và thông báo số cuốn còn lại.
- **Bẫy dữ liệu:**
  - Mã không có trong kho: `Lỗi: Mã sách <MÃ> không có trong kho`.
  - Số lượng không phải số nguyên dương: `Lỗi: Số lượng phải là số nguyên dương`.
  - Bán nhiều hơn số tồn: `Lỗi: Không đủ sách: còn <n> cuốn`.
- **Đảm bảo dữ liệu:** Nếu mã sai, số lượng sai hoặc không đủ tồn, số lượng trong kho giữ nguyên. Bán đúng bằng tồn kho được phép và kết quả tồn là 0.

### Chức năng 4 — Top 3 sách tồn nhiều nhất

- **Input:** Danh sách kho.
- **Output:** Tối đa 3 sách có số lượng tồn cao nhất.
- **Quy tắc phụ:** Nếu số tồn bằng nhau, giữ thứ tự xuất hiện trong kho.
- **Đảm bảo dữ liệu:** Không thay đổi thứ tự hoặc nội dung của danh sách kho gốc.

### Chức năng 5 — Thoát

- **Input:** Người dùng chọn `5`.
- **Output:** `Đã đóng sổ kho. Hẹn gặp lại!` và kết thúc vòng lặp.

### Lựa chọn menu không hợp lệ

- **Input:** Chuỗi không phải `1`, `2`, `3`, `4` hoặc `5`.
- **Output:** `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Sau đó hiển thị menu và hỏi lại.

## 3. Luồng chương trình

1. Gọi `make_books()` để tạo bản sao dữ liệu mẫu.
2. Hiển thị menu.
3. Đọc lựa chọn của người dùng.
4. Gọi chức năng tương ứng:
   - `1`: in kho và tổng hợp.
   - `2`: tìm mã; nếu có thì nhập thêm số lượng, nếu chưa có thì nhập thông tin sách mới.
   - `3`: kiểm tra mã và số lượng, sau đó bán nếu hợp lệ.
   - `4`: tạo danh sách top 3 và in kết quả.
   - `5`: in lời chào kết thúc và thoát.
   - Trường hợp khác: báo lựa chọn không hợp lệ rồi lặp lại từ menu.
5. Mọi lỗi nghiệp vụ chỉ tạo thông báo; chương trình không kết thúc đột ngột.

## 4. Vì sao không sắp xếp trực tiếp danh sách kho?

Không dùng `books.sort(...)` vì thao tác này thay đổi thứ tự danh sách kho gốc. Thứ tự ban đầu có ý nghĩa trong nghiệp vụ và còn được dùng để phân định khi hai sách có số tồn bằng nhau.

Giải pháp dùng `sorted(books, key=..., reverse=True)[:3]`. `sorted()` tạo danh sách mới và là thuật toán sắp xếp ổn định của Python, nên các sách bằng tồn vẫn giữ thứ tự tương đối ban đầu. Danh sách kho gốc không bị thay đổi.

**Bộ nhớ phụ:** `sorted()` tạo bản sao danh sách gồm n tham chiếu, nên bộ nhớ phụ là **O(n)**. Phần cắt `[:3]` chỉ tạo thêm danh sách tối đa 3 phần tử, tức O(1) khi giới hạn top là 3. Tổng bộ nhớ phụ vẫn là **O(n)**.

## 5. Độ phức tạp Big-O theo n

Gọi n là số đầu sách trong kho.

| Chức năng | Thời gian | Giải thích |
|---|---:|---|
| Xem kho | O(n) | Duyệt từng sách để in và tính tổng |
| Nhập sách | O(n) | Tìm mã tuyến tính; thêm cuối list trung bình O(1), nhưng tìm mã chi phối |
| Bán sách | O(n) | Tìm mã tuyến tính; cập nhật tồn O(1) |
| Top 3 | O(n log n) | Sắp xếp bản sao n sách; cắt 3 phần tử O(1) |

Bộ nhớ phụ của top 3 là O(n) do tạo danh sách sắp xếp mới. Các thao tác xem, nhập và bán dùng O(1) bộ nhớ phụ (không tính dữ liệu đầu vào và thông tin sẵn có của kho).
