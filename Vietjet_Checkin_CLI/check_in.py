"""Các hàm nghiệp vụ cho Vietjet Check-in CLI.

Mỗi hành khách có dạng [mã đặt chỗ, họ tên, hành lý ký gửi (kg)].
Danh sách hành khách luôn được duy trì theo thứ tự tăng dần mã đặt chỗ.
Các hàm nghiệp vụ không gọi input() hoặc print().
"""

import re


SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Hoàng Gia Hân", 18],
    ["QT609", "Võ Minh Quân", 25],
]


def make_passengers():
    """Trả về bản sao độc lập của danh sách 6 hành khách mẫu."""
    return [passenger.copy() for passenger in SAMPLE_PASSENGERS]


def validate_booking_code(booking_code):
    """Kiểm tra mã gồm đúng 2 chữ cái và 3 chữ số (không phân biệt hoa/thường)."""
    if not isinstance(booking_code, str):
        return False
    return re.fullmatch(r"[A-Za-z]{2}\d{3}", booking_code.strip()) is not None


def _valid_baggage(value):
    """Trả về số kg hợp lệ (0..40), hoặc None nếu dữ liệu sai."""
    if isinstance(value, bool):
        return None
    try:
        text = str(value).strip()
        if not text or not re.fullmatch(r"\d+", text):
            return None
        weight = int(text)
        if 0 <= weight <= 40:
            return weight
    except (TypeError, ValueError):
        pass
    return None


def insert_passenger(passengers, booking_code, full_name, baggage_kg):
    """Thêm hành khách đúng vị trí theo mã.

    Trả về (True, thông_báo, vị_trí) nếu thành công;
    nếu lỗi trả về (False, thông_báo, None).
    Vị trí trong thông báo được đánh số từ 1.
    """
    code = booking_code.strip().upper() if isinstance(booking_code, str) else ""
    if not validate_booking_code(code):
        return False, "Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số", None

    if any(person[0] == code for person in passengers):
        return False, f"Lỗi: Mã đặt chỗ {code} đã được check-in", None

    if not isinstance(full_name, str) or not full_name.strip():
        return False, "Lỗi: Họ tên không được để trống", None

    weight = _valid_baggage(baggage_kg)
    if weight is None:
        return False, "Lỗi: Hành lý phải là số nguyên từ 0 đến 40", None

    # Tìm vị trí đầu tiên có mã lớn hơn; nếu không có thì chèn cuối.
    insert_index = len(passengers)
    for index, person in enumerate(passengers):
        if person[0] > code:
            insert_index = index
            break

    passengers.insert(insert_index, [code, full_name.strip(), weight])
    return True, (
        f"Đã check-in {code} ở vị trí {insert_index + 1}/{len(passengers)}."
    ), insert_index + 1


def linear_search(passengers, booking_code):
    """Tìm tuần tự toàn bộ danh sách.

    Trả về (hành_khách_hoặc_None, số_lần_so_sánh).
    """
    code = booking_code.strip().upper()
    comparisons = 0
    for person in passengers:
        comparisons += 1
        if person[0] == code:
            return person, comparisons
    return None, comparisons


def early_stop_search(passengers, booking_code):
    """Tìm tuần tự có dừng sớm nhờ danh sách đã tăng dần.

    Trả về (hành_khách_hoặc_None, số_lần_so_sánh).
    Mỗi lần kiểm tra một mã trong danh sách được tính là một so sánh.
    """
    code = booking_code.strip().upper()
    comparisons = 0
    for person in passengers:
        comparisons += 1
        if person[0] == code:
            return person, comparisons
        if person[0] > code:
            return None, comparisons
    return None, comparisons


def baggage_statistics(passengers):
    """Tính tổng kg và số hành khách có hành lý trên 20 kg.

    Chỉ dùng các biến đếm/tổng hợp; không tạo danh sách phụ (O(1) bộ nhớ).
    """
    total_kg = 0
    over_20_count = 0
    for person in passengers:
        total_kg += person[2]
        if person[2] > 20:
            over_20_count += 1
    return total_kg, over_20_count


def first_passengers(passengers, count):
    """Trả về bản sao danh sách tối đa count hành khách đầu."""
    return [person.copy() for person in passengers[:count]]


def last_passengers(passengers, count):
    """Trả về bản sao danh sách tối đa count hành khách cuối."""
    if count == 0:
        return []
    return [person.copy() for person in passengers[-count:]]
