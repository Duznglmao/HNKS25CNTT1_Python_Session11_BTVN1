"""
product_info gồm 4 phần tử
SP001 nằm ở index 0
product_info[1] sai vì index 1 là Áo polo nam
Áo polo nam nằm ở index 1
product_info[2] sai vì index 2 là Size L
product_info.length() lỗi vì tuple không có phương thức length()
Muốn đếm số phần tử ta dùng hàm len()
product_info[3] = 279000 không hợp lệ vì tuple có tính bất biến
Tuple không cho phép sửa trực tiếp phần tử
Muốn cập nhật giá bán ta tạo tuple mới
"""
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

product_code = product_info[0]
product_name = product_info[1]
product_length = len(product_info)

product_info = (product_info[0], product_info[1], product_info[2], 279000)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)