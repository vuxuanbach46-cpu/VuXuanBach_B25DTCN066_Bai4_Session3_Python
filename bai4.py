
print('--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---')

number_employess = int(input('Nhập số lượng nhân sự mới: ')) 

while number_employess <= 0 :
  print('Lỗi : số lượng không hợp lệ ! Vui lòng nhập một có số > 0')
  number_employess = int(input('Nhập lại số lượng nhân sự mới: '))
  
print(f'Thành công : Đã ghi nhận yêu cầu cấp phát tài sản cho {number_employess} nhân sự') 