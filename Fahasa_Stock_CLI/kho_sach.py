"""Các hàm nghiệp vụ quản lý kho sách Fahasa.

Quy ước mỗi sách có dạng:
[mã sách, tên sách, số cuốn tồn, giá bán (đồng)]

Các hàm trong module không gọi input() hoặc print().
"""

SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    """Trả về bản sao độc lập của dữ liệu mẫu."""
    return [book.copy() for book in SAMPLE_BOOKS]


def _positive_integer(value, field_name):
    """Chuyển dữ liệu thành số nguyên dương hoặc trả về thông báo lỗi."""
    if isinstance(value, bool):
        return None, f"Lỗi: {field_name} phải là số nguyên dương"
    try:
        text = str(value).strip()
        if not text:
            raise ValueError
        # int('2.5') và int('abc') đều phát sinh ValueError.
        number = int(text)
        if number <= 0:
            raise ValueError
        return number, None
    except (TypeError, ValueError):
        return None, f"Lỗi: {field_name} phải là số nguyên dương"


def find_book(books, book_code):
    """Tìm sách theo mã (không phân biệt chữ hoa/thường); không thấy trả None."""
    code = str(book_code).strip().upper()
    for book in books:
        if book[0].upper() == code:
            return book
    return None


def add_book(books, book_code, book_name=None, price=None, quantity=None):
    """Nhập sách.

    Nếu mã đã tồn tại, chỉ cần truyền quantity để cộng dồn.
    Nếu là mã mới, cần truyền đủ book_name, price và quantity.

    Trả về (True, thông_báo) khi thành công, (False, thông_báo) khi lỗi.
    """
    code = str(book_code).strip().upper() if book_code is not None else ""
    if not code:
        return False, "Lỗi: Mã sách không được để trống"

    existing = find_book(books, code)
    if existing is not None:
        if book_name is not None or price is not None:
            return False, f"Lỗi: Mã sách {code} đã có trong kho"
        amount, error = _positive_integer(quantity, "Số lượng")
        if error:
            return False, error
        existing[2] += amount
        return True, f"Đã cộng thêm sách. Tồn mới: {existing[2]}."

    if book_name is None or not str(book_name).strip():
        return False, "Lỗi: Tên sách không được để trống"

    valid_price, error = _positive_integer(price, "Giá bán")
    if error:
        return False, error

    valid_quantity, error = _positive_integer(quantity, "Số lượng")
    if error:
        return False, error

    books.append([code, str(book_name).strip(), valid_quantity, valid_price])
    return True, f"Đã thêm sách mới {code}. Kho có {len(books)} đầu sách."


def sell_book(books, book_code, quantity):
    """Bán sách; trả về (True, thông_báo) hoặc (False, thông_báo)."""
    code = str(book_code).strip().upper() if book_code is not None else ""
    book = find_book(books, code)
    if book is None:
        return False, f"Lỗi: Mã sách {code} không có trong kho"

    amount, error = _positive_integer(quantity, "Số lượng")
    if error:
        return False, error

    if amount > book[2]:
        return False, f"Lỗi: Không đủ sách: còn {book[2]} cuốn"

    book[2] -= amount
    return True, f"Đã bán {amount} cuốn. Tồn còn lại: {book[2]}."


def top_books(books, limit=3):
    """Trả về tối đa limit sách tồn nhiều nhất, không làm đổi thứ tự kho.

    sorted() tạo danh sách mới; khi tồn bằng nhau, sort ổn định giữ thứ tự
    xuất hiện ban đầu trong kho.
    """
    return sorted(books, key=lambda book: book[2], reverse=True)[:limit]


def inventory_summary(books):
    """Trả về (số đầu sách, tổng số cuốn, tổng giá trị tồn kho)."""
    book_count = len(books)
    total_quantity = sum(book[2] for book in books)
    total_value = sum(book[2] * book[3] for book in books)
    return book_count, total_quantity, total_value


def format_money(amount):
    """Định dạng tiền theo dấu chấm hàng nghìn, ví dụ 86000 -> 86.000đ."""
    return f"{amount:,}".replace(",", ".") + "đ"
