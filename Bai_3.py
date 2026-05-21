# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

# INPUT / OUTPUT:
# - Input: 
#   + total_rooms (int): Số lượng phòng học cần kiểm tra.
#   + rows (int): Số hàng ghế của một phòng.
#   + seats_per_row (int): Số ghế trên mỗi hàng.
# - Output:
#   + Thông báo lỗi tương ứng nếu rơi vào các Edge Cases.
#   + Sơ đồ chỗ ngồi dạng hình chữ nhật cấu thành từ các ký tự '*' (mỗi hàng gồm 'seats_per_row' dấu '*', lặp lại 'rows' lần).

# ĐỀ XUẤT GIẢI PHÁP VÀ LUỒNG CHƯƠNG TRÌNH:
# - BƯỚC 1: Nhập total_rooms. Kiểm tra Bẫy 1 (total_rooms <= 0). Nếu đúng thì báo lỗi và bỏ qua phần else để kết thúc chương trình.
# - BƯỚC 2: Nếu total_rooms hợp lệ, đi vào nhánh else và sử dụng vòng lặp for chạy từ 1 đến total_rooms để duyệt qua từng phòng học.
# - BƯỚC 3: Trong mỗi phòng, nhập rows và seats_per_row.
# - BƯỚC 4: Kiểm tra Bẫy 3 trước (rows > 10 hoặc seats_per_row > 10). Nếu đúng, báo lỗi và dùng lệnh 'break' để thoát khỏi vòng lặp, dừng nhập dữ liệu.
# - BƯỚC 5: Kiểm tra Bẫy 2 (rows <= 0 hoặc seats_per_row <= 0). Nếu đúng, báo lỗi và dùng lệnh 'continue' để bỏ qua phòng này, nhảy sang phòng kế tiếp.
# - BƯỚC 6: Nếu dữ liệu hợp lệ, dùng vòng lặp lồng nhau (vòng lặp ngoài chạy theo rows, vòng lặp trong chạy theo seats_per_row) để in ra các ký tự '*'.


# Nhập số lượng phòng học đầu vào
total_rooms = int(input("Nhập số lượng phòng học cần kiểm tra: "))

# BẪY 1: Kiểm tra số lượng phòng học không hợp lệ
if total_rooms <= 0:
    print("Số lượng phòng học không hợp lệ")
    print("Chương trình kết thúc")
else:
    # Vòng lặp chính duyệt qua từng phòng học khi số lượng phòng hợp lệ
    for room_index in range(1, total_rooms + 1):
        print(f"\n--- Kiểm tra Phòng học {room_index} ---")
        
        # Nhập dữ liệu kích thước của phòng học hiện tại
        rows = int(input(f"Nhập số hàng ghế của phòng {room_index}: "))
        seats_per_row = int(input(f"Nhập số ghế trên mỗi hàng của phòng {room_index}: "))
        
        # BẪY 3: Kiểm tra phòng quá lớn (Dùng break để thoát hoàn toàn vòng lặp)
        if rows > 10 or seats_per_row > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break # Thoát hẳn vòng lặp for bên ngoài, kết thúc việc nhập các phòng sau
            
        # BẪY 2: Kiểm tra số hàng hoặc số ghế không hợp lệ
        if rows <= 0 or seats_per_row <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue # Bỏ qua phần in sơ đồ, lập tức nhảy sang phòng tiếp theo
            
        # IN SƠ ĐỒ CHỖ NGỒI: Chạy khi dữ liệu hoàn toàn hợp lệ
        print(f"Sơ đồ chỗ ngồi phòng {room_index}:")
        
        # Vòng lặp ngoài phụ trách việc xuống dòng sau khi in xong một hàng
        for row_index in range(rows):
            # Vòng lặp trong phụ trách in các dấu * cạnh nhau trên cùng một hàng
            for seat_index in range(seats_per_row):
                print("*", end="") # Giữ con trỏ chuột trên cùng một dòng khi in ký tự *
                
            print() # Sau khi in xong đủ số ghế của một hàng thì xuống dòng