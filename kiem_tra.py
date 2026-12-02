from ma_may_man import reverse_code, is_symmetric

# 1. Kiểm tra đảo chuỗi
assert reverse_code("ABC") == "CBA"
assert reverse_code("MOMO24") == "42OMOM"

# 2. Kiểm tra mã đối xứng độ dài lẻ
assert is_symmetric("12321") == True

# 3. Kiểm tra mã đối xứng độ dài chẵn
assert is_symmetric("7887") == True
assert is_symmetric("11") == True

# 4. Kiểm tra mã không đối xứng và chuỗi rỗng
assert is_symmetric("123421") == False
assert is_symmetric("") == True

print("Tất cả 4 mục kiểm tra đều đạt!")