# Tại sao không thay đổi:
# Trong Python, chuỗi là kiểu bất biến
# Các phương thức như .strip(), .title(), .upper(), .lower()
# không sửa trực tiếp biến gốc mà chỉ tạo ra một bản sao mới đã xử lý
# Nếu không gán lại, bản sao đó sẽ mất đi
# Cách khắc phục: Bạn phải thực hiện gán kết quả cho biến


student_name = " nguyễn văn a "
student_code = " rk-001-python "
email = " StudentB@gmail.com "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)