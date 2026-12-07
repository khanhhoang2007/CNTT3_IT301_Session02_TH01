from don_hang import (
    make_orders,
    format_order,
    money,
    total_cod,
    find_order,
    add_order,
    count_by_district,
)


def show_menu():
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    for i, order in enumerate(orders, start=1):
        print(f"{i}. {format_order(order)}")
    count, total = total_cod(orders)
    print(f"Tổng: {count} đơn, thu hộ {money(total)}")


def add_new_order(orders):
    code = input("Nhập mã đơn: ")
    name = input("Nhập người nhận: ")
    district = input("Nhập quận: ")
    cod_text = input("Nhập tiền thu hộ: ")
    try:
        new_order = add_order(orders, code, name, district, cod_text)
        print(f"Đã thêm đơn {new_order[0]}. Hiện có {len(orders)} đơn.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def search_order(orders):
    code = input("Nhập mã đơn: ")
    order, comparisons = find_order(orders, code)
    if order is None:
        print(
            f"Không tìm thấy đơn {code.strip().upper()} (đã so sánh {comparisons} mã)."
        )
    else:
        print(f"Tìm thấy: {format_order(order)} (đã so sánh {comparisons} mã).")


def count_district(orders):
    district = input("Nhập tên quận: ").strip()
    print(f"Quận {district} có {count_by_district(orders, district)} đơn.")


def main():
    orders = make_orders()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break
        if choice == "1":
            show_orders(orders)
        elif choice == "2":
            add_new_order(orders)
        elif choice == "3":
            search_order(orders)
        elif choice == "4":
            count_district(orders)
        elif choice == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        print()


main()
