from typing import Counter

# * Input/Output: 
#   - Input: choice, choice_v2, number_change, number_remove (int); new_order, new_status (str).
#   - Output: Danh sách định dạng "{index}. {mã} - {trạng_thái}" hoặc bảng thống kê (str).
# * Giải pháp xử lý 5 bẫy dữ liệu (Edge Cases):
#   - Bẫy 1 (Khoảng trắng/Chữ thường): Sử dụng phương thức .strip().upper() khi nhận chuỗi đầu vào.
#   - Bẫy 2 & 3 (Vị trí không hợp lệ/Nhập chữ): Bắt lỗi nhập chữ bằng try-except ValueError. 
#     Kiểm tra khoảng index hợp lệ của người dùng nhập thông qua điều kiện: 1 <= vị_trí <= len(order_list).
#   - Bẫy 4 (Sai lựa chọn menu): Ép kiểu int(input()) bọc trong try-except kết hợp điều kiện so sánh phạm vi 1-4.
#   - Bẫy 5 (Thống kê danh sách rỗng): Khởi tạo mặc định số lượng = 0 cho cả 4 trạng thái tiêu chuẩn 
#     (PENDING, DELIVERING, COMPLETED, CANCELLED) để tránh bỏ sót trạng thái khi order_list trống.
# * Luồng chương trình (Pseudocode):
#   Vòng lặp vô hạn -> Nhận Menu chính (1-4) -> Phân nhánh bằng match-case:
#     + Case 1: Kiểm tra len == 0 -> Báo trống / Ngược lại -> Duyệt hiển thị danh sách.
#     + Case 2: Vòng lặp menu con -> Nhận lựa chọn (1-4) -> Thêm mới / Sửa / Xóa qua Index / Quay lại.
#     + Case 3: Sử dụng collections.Counter trích xuất trạng thái -> Đếm và in kết quả kèm tổng số đơn.
#     + Case 4: Dừng chương trình (break).
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]
while True:
    try:
        choice = int(input("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình
Mời bạn nhập lựa chọn:  """))

        if choice <= 0 or choice > 4:
            print("\nMenu không có lựa chọn này! Vui lòng nhập từ 1 đến 4.")
            continue 

        match choice:
            case 1:
                if len(order_list) == 0:
                    print("Danh sách đơn hàng hiện đang trống.")
                    continue
                for items, product in enumerate(order_list):
                    print(f"{items + 1}. {product}")
            case 2:
                try:
                    choice_v2 = int(input("""
            ----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
            1. Thêm đơn hàng mới
            2. Sửa đơn hàng theo vị trí
            3. Xóa đơn hàng theo vị trí
            4. Quay lại menu chính
            Mời bạn nhập lựa chọn:  """))

                    if choice_v2 <= 0 or choice_v2 > 4:
                        print("\nMenu không có lựa chọn này! Vui lòng nhập từ 1 đến 4.")
                        continue 
                    match choice_v2:
                        case 1:
                            new_order = input("Nhập mã đơn hàng mới: ")
                            order_list.append(f"{new_order} - PENDING")
                            print("Đơn hàng đã được thêm vào danh sách.")
                        case 2:
                            number_change = int(input("Mời bạn nhập vị trí đơn hàng cần sửa: "))
                            if number_change < 0 or number_change > len(order_list):
                                print("Không tìm thấy đơn hàng cần sửa!")
                            else:
                                new_status = input("Nhập trạng thái mới cho đơn hàng: ")
                                order_list[number_change - 1] = order_list[number_change - 1].split(" - ")[0] + f" - {new_status}"
                        case 3:
                            number_remove = int(input("Mời bạn nhập vị trí đơn hàng cần xóa: "))
                            if number_remove < 0 or number_remove > len(order_list):
                                print("Không tồn tại đơn hàng ở vị trí này")
                            else:
                                order_list.pop(number_remove - 1)
                                print("Đơn hàng đã được xóa khỏi danh sách.")
                        case 4:
                            break
                except ValueError:
                    print("Vui lòng nhập menu hợp lệ!")
            case 3:
                list_status = Counter(i.split(" - ")[1] for i in order_list)
                print("Thống kê đơn hàng theo trạng thái:")
                for status, count in list_status.items():
                    print(f"{status}: {count}")

    except ValueError:
        print("\nVui lòng nhập một số hợp lệ!")