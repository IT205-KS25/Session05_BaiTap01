# (1) Phân tích lỗi
# Vì sao cách duyệt này khiến báo cáo không gom dữ liệu theo từng chi nhánh?
# ==> Bởi vì vòng lặp ngoài đang duyêt theo tháng, nên các dữ liệu sẽ được gom theo tháng chứ không phải theo từng chi nhánh khiến cho hiển thị sai kết quả dữ liệu
# Theo yêu cầu nghiệp vụ, vòng lặp ngoài nên duyệt theo chi nhánh hay theo tháng?
# ==> Vòng lặp ngoài nên duyệt theo chi nhánh thì sẽ gom được cái dữ liệu doanh thu của từng tháng theo từng chi nhánh
# Vòng lặp trong nên duyệt theo chi nhánh hay theo tháng?
# ==> Vòng lặp trong nên duyệt theo tháng


branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

result = ""

for branch in range(1,branch_count+1):
    print(f"------ CHI NHÁNH {branch} ------")
    for month in range(1, month_count+1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))
        result = result + f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n"

print(f"------------ KẾT QUẢ ------------\n{result}")