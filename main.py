# (1) Phân tích và thiết kế giải pháp (Bắt buộc)
#
# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.
# Input: Số phòng học cần kiểm tra (int), Số hàng ghế của từng phòng (int), Số ghế trên mỗi hàng (int)
# Output: Nếu dữ liệu không hợp lệ thì in lỗi và kết thúc chương trình, nếu hợp lệ thì in các hàng ghê theo hình ngôi sao

# Đề xuất giải pháp: Cách sử dụng vòng lặp, kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình.
# Sử dụng vòng lặp lồng để kiểm soát việc vẽ sơ đồ hàng ghê trong phòng (vòng lặp ngoài kiểm soát số hàng, vòng lặp trong kiểm soát số cột)
# Kiểm tra dữ liệu hợp lệ bằng các câu lệnh if condition:
# Các bước thực hiện:
# Bước 1: Nhập dữ liệu
# Bước 2: Kiểm tra dữ liệu hợp lệ
# Bước 3: Vẽ sơ đồ
  
# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.
# Mô tả luồng chương trình:
# Bước 1: Cho người dùng nhập vào số lượng phòng cần kiểm tra, số hàng ghế của từng phòng, và số lượng ghế trên từng hàng 
# Bước 2: Dùng các câu lệnh if hoặc if else để kiểm tra dữ liệu hợp lệ cho các bẫy Edges cases
# Bước 3: Sử dụng vào lặp để duyệt qua các phòng và vẽ số ghế

# (2) Triển khai code
#
# Viết source code Python hoàn chỉnh.
#
# Xử lý các Edge cases đã nêu ở trên.
#
# Code phải sạch sẽ, dễ đọc, sử dụng snake_case cho tên biến và có comment. Chạy mượt mà với cả trường hợp hợp lệ và không hợp lệ.
room_count = int(input("Nhập số lượng phòng học cần kiểm tra: "))
for room in range(1, room_count + 1):
    rows_count_in_room = int(input(f"Nhập số hàng ghế trong phòng {room}: "))
    chair_in_row = int(input("Nhập số ghế trong hàng: "))

    if(room_count < 0):
        print("Số lượng phòng học không hợp lệ")
        exit()

    if(rows_count_in_room < 0 or chair_in_row < 0):
        print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
    elif (rows_count_in_room > 10 or chair_in_row > 10):
        print("Phòng quá lớn. Dừng nhập dữ liệu")
    print(f"Sơ đồ phòng {room}")
    for row in range(1, rows_count_in_room + 1):
        for chair in range(1, chair_in_row + 1):
            print("*" ,end=" ")
        print()


