# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

# INPUT
# - Thông tin đơn hàng và lựa chọn menu.

# OUTPUT
# - Báo cáo đơn hàng.
# - Mã đơn hàng chuẩn hóa.
# - SĐT được ẩn.
# - Kết quả tìm kiếm/thay thế từ khóa.
# - Thông báo thoát chương trình.

# GIẢI PHÁP
# - Dùng while, if/elif/else.
# - Dùng các hàm xử lý chuỗi:
#   strip(), title(), upper(),
#   lower(), split(), replace(),
#   count(), startswith().

# THUẬT TOÁN
# B1: Hiển thị menu.
# B2: Nhập lựa chọn.
# B3: Kiểm tra dữ liệu hợp lệ.
# B4: Thực hiện chức năng tương ứng.
# B5: Lặp lại đến khi chọn 5.

# EDGE CASES
# - Dữ liệu rỗng.
# - SĐT không hợp lệ.
# - Chưa có ghi chú giao hàng.
# - Lựa chọn menu không hợp lệ.


# (2) TRIỂN KHAI CODE

sender_name = ""
sender_phone = ""
pickup_address = ""
receiver_name = ""
receiver_phone = ""
delivery_address = ""
note = ""

while True:

    print("\n========== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS ==========")
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú đơn hàng")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue

    if choice == 1:

        sender_name = input("Nhập tên người gửi: ")
        sender_phone = input("Nhập SĐT người gửi: ")
        pickup_address = input("Nhập địa chỉ lấy hàng: ")
        receiver_name = input("Nhập tên người nhận: ")
        receiver_phone = input("Nhập SĐT người nhận: ")
        delivery_address = input("Nhập địa chỉ giao hàng: ")
        note = input("Nhập ghi chú giao hàng: ")

        if sender_name.strip() == "":
            print("Tên người gửi không được bỏ trống")
            continue

        if sender_phone.strip() == "":
            print("Số điện thoại người gửi không được bỏ trống")
            continue

        if pickup_address.strip() == "":
            print("Địa chỉ lấy hàng không được bỏ trống")
            continue

        if receiver_name.strip() == "":
            print("Tên người nhận không được bỏ trống")
            continue

        if receiver_phone.strip() == "":
            print("Số điện thoại người nhận không được bỏ trống")
            continue

        if delivery_address.strip() == "":
            print("Địa chỉ giao hàng không được bỏ trống")
            continue

        if note.strip() == "":
            print("Ghi chú giao hàng không được bỏ trống")
            continue

        sender_name = sender_name.strip().title()
        receiver_name = receiver_name.strip().title()
        pickup_address = pickup_address.strip()
        delivery_address = delivery_address.strip()
        note = note.strip()

        print("\n===== BÁO CÁO =====")
        print("Người gửi:", sender_name)
        print("Người nhận:", receiver_name)
        print("Địa chỉ lấy hàng:", pickup_address)
        print("Địa chỉ giao hàng:", delivery_address)
        print("Ghi chú:", note)
        print("Độ dài ghi chú:", len(note))
        print("Số lượng từ:", len(note.split()))
        print("Ghi chú chữ thường:", note.lower())
        print("Ghi chú chữ hoa:", note.upper())

    elif choice == 2:

        order_code = input("Nhập mã đơn hàng: ")

        if order_code.strip() == "":
            print("Mã đơn hàng không được bỏ trống")

        else:

            original_code = order_code

            order_code = order_code.strip().upper()
            order_code = order_code.replace(" ", "-")

            if not order_code.startswith("GRAB-"):
                order_code = "GRAB-" + order_code

            print("Mã đơn hàng ban đầu:", original_code)
            print("Mã đơn hàng chuẩn hóa:", order_code)

    elif choice == 3:

        if sender_phone == "" or receiver_phone == "":
            print("Chưa có thông tin số điện thoại")
            continue

        if not sender_phone.isdigit():
            print("Số điện thoại người gửi không hợp lệ")
            continue

        if len(sender_phone) != 10:
            print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
            continue

        if not receiver_phone.isdigit():
            print("Số điện thoại người nhận không hợp lệ")
            continue

        if len(receiver_phone) != 10:
            print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
            continue

        sender_hidden = sender_phone[:3] + "*****" + sender_phone[-2:]
        receiver_hidden = receiver_phone[:3] + "*****" + receiver_phone[-2:]

        print("SĐT người gửi:", sender_hidden)
        print("SĐT người nhận:", receiver_hidden)

    elif choice == 4:

        if note == "":
            print("Chưa có ghi chú giao hàng để tìm kiếm")
            continue

        keyword_find = input("Nhập từ khóa cần tìm: ")
        keyword_replace = input("Nhập từ khóa thay thế: ")

        count = note.count(keyword_find)

        if count > 0:

            note = note.replace(
                keyword_find,
                keyword_replace
            )

            print("Số lần xuất hiện của từ khóa:", count)
            print("Ghi chú sau khi thay thế:")
            print(note)

        else:
            print("Không tìm thấy từ khóa")

    elif choice == 5:

        print("Thoát chương trình")
        break