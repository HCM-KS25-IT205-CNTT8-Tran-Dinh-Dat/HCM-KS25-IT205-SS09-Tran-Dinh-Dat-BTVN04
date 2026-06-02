# Danh sách đơn hàng ban đầu
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    # ==========================
    # CHỨC NĂNG 1
    # ==========================
    if choice == "1":
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("\nDanh sách đơn hàng hiện tại:")
            for i in range(len(order_list)):
                print(f"{i + 1}. {order_list[i]}")

    # ==========================
    # CHỨC NĂNG 2
    # ==========================
    elif choice == "2":

        while True:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")

            sub_choice = input("Nhập lựa chọn: ")

            # THÊM
            if sub_choice == "1":
                order_code = input("Nhập mã đơn hàng: ").strip().upper()
                status = input("Nhập trạng thái: ").strip().upper()

                new_order = order_code + " - " + status

                order_list.append(new_order)

                print("Thêm đơn hàng thành công!")

            # SỬA
            elif sub_choice == "2":
                position = input("Nhập vị trí cần sửa: ")

                if position.isdigit():
                    position = int(position)

                    if 1 <= position <= len(order_list):

                        order_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                        status = input("Nhập trạng thái mới: ").strip().upper()

                        new_order = order_code + " - " + status

                        order_list[position - 1] = new_order

                        print("Cập nhật thành công!")
                    else:
                        print("Không tồn tại đơn hàng ở vị trí này!")
                else:
                    print("Vị trí không hợp lệ!")

            # XÓA
            elif sub_choice == "3":
                position = input("Nhập vị trí cần xóa: ")

                if position.isdigit():
                    position = int(position)

                    if 1 <= position <= len(order_list):

                        deleted_order = order_list.pop(position - 1)

                        print("Đã xóa:", deleted_order)

                    else:
                        print("Không tồn tại đơn hàng ở vị trí này!")
                else:
                    print("Vị trí không hợp lệ!")

            # QUAY LẠI
            elif sub_choice == "4":
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

    # ==========================
    # CHỨC NĂNG 3
    # ==========================
    elif choice == "3":

        pending = 0
        delivering = 0
        completed = 0
        cancelled = 0

        for order in order_list:

            parts = order.split(" - ")
            status = parts[1]

            if status == "PENDING":
                pending += 1

            elif status == "DELIVERING":
                delivering += 1

            elif status == "COMPLETED":
                completed += 1

            elif status == "CANCELLED":
                cancelled += 1

        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print("PENDING:", pending)
        print("DELIVERING:", delivering)
        print("COMPLETED:", completed)
        print("CANCELLED:", cancelled)
        print("Tổng số đơn hàng:", len(order_list))

    # ==========================
    # CHỨC NĂNG 4
    # ==========================
    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")