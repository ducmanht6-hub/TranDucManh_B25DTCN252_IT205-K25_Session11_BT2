# code đề bài

""" # Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee[0]

# Lấy họ tên nhân viên
full_name = employee["name"]

# Cập nhật trạng thái nhân viên
employee["employee_status"] = "official"

# Thêm lương cơ bản
employee.append("base_salary", 15000000)

# Xóa phòng ban
del employee["team"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee) """

""" 
    1. Dictionary employee gồm những key sau: employee_id, full_name, department, status
    2. employee_id = employee[0] gây lỗi vì dict chỉ nhận key, không phải index
    
    3. Không, dict truy cập bằng key, index về cho tuple
    4. Để lấy mã nhân viên "NV001", chúng ta viết code như trên: employee_id = employee["employee_id"]
    
    5. full_name = employee["name"] gây lỗi vì không có key "name" trong dict
    6. Key đúng để lấy họ tên nhân viên là : full_name = employee["full_name"]
    
    7. employee["employee_status"] = "official" gây lỗi vì key "employee_status" không tồn tại trong dict
    8. Key đúng để chạy cập nhật trạng thái nhân viên là: employee["status"] = "official"
    
    9. employee.append("base_salary", 15000000) gây lỗi vì dict không có phương thức append()
    10. Để thêm vào dict thì phải thêm key rồi nhập giá trị cần thêm: employee["base_salary"] = 15000000
    
    11. del employee["team"] lỗi vì không có key "team" trong list
    12. Để xóa thông tin phòng ban thì chúng ta dùng del: del employee["department"]
"""

# code sửa

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]

full_name = employee["full_name"]

employee["status"] = "official"

employee["base_salary"] = 15000000

del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)