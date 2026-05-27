from collections import Counter

order_list = ["GE001 - PENDING", "GE002 - DELIVERING", "GE003 - CANCELLED"]

while True:
    choice = int(input("""
        ===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
        1. Hiển thị danh sách đơn hàng
        2. Cập nhật danh sách đơn hàng
        3. Thống kê đơn hàng theo trạng thái
        4. Thoát chương trình
                        
        Mời nhập lựa chọn: 
        """))
    match choice:
        case 1:
            if order_list == []:
                print("Danh sách đơn hàng hiện tại đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for i, order in enumerate(order_list, start=0):
                    print(f"{i + 1}. {order}")

        case 2:
            while True:
                choose = int(input("""
1. Thêm đơn hàng mới
2. Sửa đơn hàng theo vị trí
3. Xóa đơn hàng theo vị trí
4. Quay lại menu chính
                        
Mời nhập lựa chọn: 
"""))
                match choose:
                    case 1:
                        order_code = input("Nhập mã đơn hàng: ")
                        status = input("Nhập trạng thái: ")
                        if order_code.strip() == "" or status.strip() == "":
                            print("Mã đơn hàng và trạng thái không để trống\n")
                        else:
                            new_order = (
                                order_code.strip().upper()
                                + " - "
                                + status.strip().upper()
                            )
                            order_list.append(new_order)

                    case 2:
                        while True:
                            update_index = input("Nhập vị trí đơn hàng cần sửa: ")
                            if update_index.isalpha():
                                print("Vị trí không hợp lệ\n")
                                continue
                            if update_index.strip() == "" or (
                                int(update_index) < 1
                                or int(update_index) > len(order_list)
                            ):
                                print("Vị trí không hợp lệ\n")
                            else:
                                break

                        for i, order in enumerate(order_list, start=0):
                            if i + 1 == int(update_index):
                                new_code = input("Nhập mã đơn hàng: ")
                                new_status = input("Trạng thái mới: ")
                                update_order = (
                                    new_code.strip().upper()
                                    + " - "
                                    + new_status.strip().upper()
                                )
                                order_list.insert(i, update_order)
                        print("Thêm mới thành công\n")

                    case 3:
                        while True:
                            del_index = input("Nhập vị trí đơn hàng cần xóa: ")
                            if del_index.isalpha():
                                print("Vị trí không hợp lệ\n")
                                continue
                            if del_index.strip() == "" or (
                                int(del_index) < 1 or int(del_index) > len(order_list)
                            ):
                                print("Vị trí không hợp lệ\n")
                            else:
                                break
                        log = order_list.pop(del_index - 1)
                        print(f"Đơn hàng {log} vừa bị xóa\n")

                    case 4:
                        break

        case 3:
            sum = 0
            status_list = []
            all_status = ["PENDING", "COMPLETED", "CANCELLED", "DELIVERING"]

            # Tách mã đơn hàng và trạng thái
            for order in order_list:
                status = order.split(" - ")[1]
                status_list.append(status)

            # Sử dụng Counter để đếm số lần xuất hiện
            counter = Counter(status_list)
            for status in all_status:
                sum += 1
                print(f"{status}: {counter[status]}")

            print(f"Tổng số đơn hàng: {sum}\n")
        case 4:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại\n")
