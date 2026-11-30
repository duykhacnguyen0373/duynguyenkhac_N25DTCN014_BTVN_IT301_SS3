"""Giao diện dòng lệnh Fahasa Stock CLI."""

from kho_sach import (
    make_books,
    find_book,
    add_book,
    sell_book,
    top_books,
    inventory_summary,
    format_money,
)


def show_menu():
    print("\n===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_inventory(books):
    """In danh sách kho và tổng hợp tồn kho."""
    print("Danh sách kho sách:")
    for index, book in enumerate(books, start=1):
        code, name, quantity, price = book
        print(
            f"{index}. {code} | {name} | tồn {quantity} | "
            f"{format_money(price)}"
        )
    count, total_quantity, total_value = inventory_summary(books)
    print(
        f"Tổng: {count} đầu sách, {total_quantity} cuốn, "
        f"trị giá {format_money(total_value)}"
    )


def handle_add_book(books):
    code = input("Mã sách: ").strip().upper()
    existing = find_book(books, code)

    if existing is not None:
        print(f"Mã đã có: {existing[1]} (tồn {existing[2]}).")
        quantity = input("Số lượng nhập thêm: ")
        success, message = add_book(books, code, quantity=quantity)
        print(message)
        return

    name = input("Tên sách: ")
    price = input("Giá bán (đồng): ")
    quantity = input("Số lượng nhập: ")
    success, message = add_book(
        books, code, book_name=name, price=price, quantity=quantity
    )
    print(message)


def handle_sell_book(books):
    code = input("Mã sách: ").strip().upper()
    quantity = input("Số lượng bán: ")
    success, message = sell_book(books, code, quantity)
    print(message)


def show_top_books(books):
    print("Top 3 sách tồn nhiều nhất:")
    for index, book in enumerate(top_books(books, 3), start=1):
        code, name, quantity, price = book
        print(
            f"{index}. {code} | {name} | tồn {quantity} | "
            f"{format_money(price)}"
        )


def main():
    books = make_books()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_inventory(books)
        elif choice == "2":
            handle_add_book(books)
        elif choice == "3":
            handle_sell_book(books)
        elif choice == "4":
            show_top_books(books)
        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
