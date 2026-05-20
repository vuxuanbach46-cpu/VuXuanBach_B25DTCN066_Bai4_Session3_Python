
print('--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---')

number_employess = int(input('Nhập số lượng nhân sự mới: ')) 

while number_employess <= 0 :
  print('Lỗi : số lượng không hợp lệ ! Vui lòng nhập một có số > 0')
  number_employess = int(input('Nhập lại số lượng nhân sự mới: '))
  
print(f'Thành công : Đã ghi nhận yêu cầu cấp phát tài sản cho {number_employess} nhân sự') 

# input : Nhận vào số lượng nhân viên
# output : Trả về thông báo tương ứng vào điều kiện

# Giải pháp : While True + break , dùng biến flag
# Tiêu chí so sánh     | While True + break       | FloatingPointError
# Độ ngắn code         |rất ngắn                  | dài hơn
# Mức độ dễ hiểu       |rất tự nhiên              | khá dễ hiểu nhưng hơi dán tiếp .phải cần thêm tư duy
