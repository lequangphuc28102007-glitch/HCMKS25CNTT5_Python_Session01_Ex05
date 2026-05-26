# HỆ THỐNG NHẬP THÔNG TIN BỆNH NHÂN

ma_bn = input("Nhập mã bệnh nhân: ");

# Ép kiểu trực tiếp
nhiet_do = float(input("Nhập nhiệt độ cơ thể (°C): "));
nhip_tim = int(input("Nhập nhịp tim (bpm): "));

print("\n===================================");
print("        THÔNG TIN BỆNH NHÂN");
print("===================================");

print("Mã bệnh nhân:", ma_bn)
print("Nhiệt độ:", nhiet_do, "-", type(nhiet_do));
print("Nhịp tim :", nhip_tim, "-", type(nhip_tim));

print("===================================");
print("KIỂM TRA: DỮ LIỆU ĐÃ ĐƯỢC CHUẨN HÓA");
print("===================================");

# Giải pháp 1: Ép kiểu trực tiếp khi nhập
# Giải pháp 2: Tách biến rồi ép kiểu sau

#  Tiêu chí          | Giải pháp 1 | Giải pháp 2 |
#  ----------------- | ----------- | ----------- |
#  Số biến           | Ít          | Nhiều hơn   |
#  Code ngắn gọn     | Rất ngắn    | Dài hơn     |
#  Dễ debug          |  Khó hơn    |  Dễ hơn     |
#  Phù hợp bệnh viện |  Tốt        | Rất tốt     |
