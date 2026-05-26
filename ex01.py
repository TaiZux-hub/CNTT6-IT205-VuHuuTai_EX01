# Phân tích lỗi: Lý do code vẫn chạy đúng không phát hiện lỗi
# vì chương trình không sai cú pháp nhưng đặt biến sai vị trí 
# ví dụ như biến để lưu tuổi thì đặt tại vị trí có ghi chú là
# "Triệu chứng"

print('---Hệ thống tiếp nhận bệnh nhân---')
name_patient = input('Nhập tên bệnh nhân: ')
age = input('Nhập tuổi bệnh nhân: ')
symptom = input('Nhập triệu chứng: ')

print('---PHIẾU KHÁM BÊNH---')
print('Tên bệnh nhân: ', name_patient)
print('Tuổi: ', age)
print('Triệu chứng: ', symptom)


