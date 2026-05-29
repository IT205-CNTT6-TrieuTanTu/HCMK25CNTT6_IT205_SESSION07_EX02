'''
    Phân tích lỗi:
        - transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu vì
        strip() không làm thay đổi biến gốc, nó trả về một chuỗi mới -> cần
        một biến để lưu trữ chuỗi mới.

        - Chuỗi giao dịch thực tế được phân tách bằng ký tự ' | '

        - transaction.split("-") là sai vì chuỗi giao dịch thực tế được 
        phân tách bằng ký tự ' | ' nên split() không thực hiện cắt chuỗi

        - Sau khi tách bằng sai delimiter, dữ liệu trong parts bị dính vào nhau, 
        không thể lấy đúng dữ liệu.

        - cần .strip() lại từng phần sau khi split() vì mỗi phần tử sau khi 
        tách vẫn có thể chứa khoảng trắng thừa ở đầu/cuối.

        - cần chuyển amount từ chuỗi sang số trước khi định dạng tiền vì muốn 
        định dạng số tiền có dấu phẩy phân cách hàng nghìn (15,000,000), 
        ta phải xử lý trên kiểu số nguyên (int). Nếu giữ nguyên dạng chuỗi, 
        không thể dùng format số.
'''

# Sửa code
transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

temp_transaction = transaction.strip()

parts = temp_transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

amount_formatted = f"{amount:,}"

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", amount_formatted, "VND")
print("Trạng thái:", status)