"""Giao diện dòng lệnh Vietjet Check-in CLI."""

from check_in import (
    make_passengers,
    insert_passenger,
    linear_search,
    early_stop_search,
    baggage_statistics,
    first_passengers,
    last_passengers,
)


def show_main_menu():
    print("\n===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def show_passenger_rows(passengers):
    for index, person in enumerate(passengers, start=1):
        code, full_name, baggage_kg = person
        print(f"{index}. {code} | {full_name} | {baggage_kg} kg")


def handle_view_passengers(passengers):
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        show_passenger_rows(passengers)
        print(f"Tổng: {len(passengers)} hành khách")
    elif choice in ("2", "3"):
        raw_count = input("Số hành khách: ").strip()
        try:
            count = int(raw_count)
            if count <= 0:
                raise ValueError
        except (TypeError, ValueError):
            print("Lỗi: Số hành khách phải là số nguyên dương")
            return

        selected = (
            first_passengers(passengers, count)
            if choice == "2"
            else last_passengers(passengers, count)
        )
        show_passenger_rows(selected)
    else:
        print("Lựa chọn không hợp lệ.")


def handle_check_in(passengers):
    code = input("Mã đặt chỗ: ")
    full_name = input("Họ tên: ")
    baggage_kg = input("Hành lý ký gửi (kg): ")
    success, message, _position = insert_passenger(
        passengers, code, full_name, baggage_kg
    )
    print(message)


def handle_search(passengers):
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    choice = input("Chọn cách tìm: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    code = input("Mã đặt chỗ: ").strip().upper()
    if choice == "1":
        passenger, comparisons = linear_search(passengers, code)
        label = "Tìm tuần tự"
    else:
        passenger, comparisons = early_stop_search(passengers, code)
        label = "Tìm có dừng sớm"

    if passenger is None:
        print(f"{label}: không có {code} (so sánh {comparisons} mã).")
    else:
        found_code, full_name, baggage_kg = passenger
        print(
            f"{label}: {found_code} | {full_name} | {baggage_kg} kg "
            f"(so sánh {comparisons} mã)."
        )


def show_baggage_statistics(passengers):
    total_kg, over_20_count = baggage_statistics(passengers)
    print(f"Tổng hành lý: {total_kg} kg")
    print(f"Số hành khách có hành lý vượt 20 kg: {over_20_count}")


def main():
    passengers = make_passengers()

    while True:
        show_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_view_passengers(passengers)
        elif choice == "2":
            handle_check_in(passengers)
        elif choice == "3":
            handle_search(passengers)
        elif choice == "4":
            show_baggage_statistics(passengers)
        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
