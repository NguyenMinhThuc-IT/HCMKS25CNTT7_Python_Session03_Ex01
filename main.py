print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

total_budget = 0

# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):
    print(f"\nĐang xử lý nhân viên số {employee_number}")
    
    # Nhập mức lương và ép kiểu sang số nguyên
    salary = int(input("   Nhập mức lương (VNĐ): "))
    
    # Thực hiện cộng dồn lương của nhân viên hiện tại vào tổng quỹ
    total_budget = total_budget + salary
print("-" * 40)
print(f"=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: {total_budget:,} VNĐ")

# Do dòng lệnh total_budget = 0 được đặt bên trong thân vòng lặp for