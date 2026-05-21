# Số lượng phòng học cần kiểm tra
# Số hàng ghế của từng phòng
# Số ghế trên mỗi hàng

number_room = int(input('Nhập số phòng: '))
if number_room <= 0 :
  print('Số lượng phòng học không hợp lệ !!')
  exit()
  
for i in range(1,number_room + 1) :
  print(f'-- NHẬP THÔNG TIN PHONG HỌC THỨ {i} --')
  so_hang = int(input('Nhập số hàng: '))
  so_ghe = int(input("Nhập số cột: "))
  
  if so_hang <=0 or so_ghe <= 0 :
    print('Dữ liệu phòng này k hợp lệ . Bỏ qua phòng này')
    continue
  
  if so_hang > 10 or so_ghe > 10 :
    print('Phòng quá lơn . Dừng nhập dữ liệu')
    break
  
  print(f'---- SƠ ĐỒ PHÒNG HỌC {i} ----')
  for j in range(so_hang):
    print("*" * so_ghe)  
  
   
# input : số lượng phòng học , số hàng , số ghế 
# output : sơ đồ xắp xếp của phòng học

# Đề xuất : Sử dụng vòng lặp for để thực hiện chính xác số lần nhập thông tin của từng phòng
# sau đó nhập số hàng số ghê của từng phòng . nếu < 0 bỏ qua phòng , nếu > 10 dừng nhập liệu
