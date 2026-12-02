## 1. Phân tích lỗi reverse_code()

Chạy `reverse_code("ABC")` với code cũ:

```text
reverse_code("ABC")
= "A" + reverse_code("BC")
= "A" + "B" + reverse_code("C")
= "A" + "B" + "C" + reverse_code("")
= "ABC"
```

Kết quả không đổi vì ký tự đầu được ghép ở phía trước.

Cách sửa:

```python
return reverse_code(code[1:]) + code[0]
```

Đưa ký tự đầu xuống cuối chuỗi sau khi đảo phần còn lại.

## 2. Phân tích lỗi is_symmetric()

Chạy `is_symmetric("7887")`:

- Lần 1: `"7887"` → hai đầu đều là 7.
- Lần 2: `"88"` → hai đầu đều là 8.
- Lần 3: `""` → gây lỗi IndexError vì chuỗi rỗng không có ký tự đầu và cuối.

Mã `"121"` vẫn đúng vì sau khi so sánh hai đầu, chuỗi còn lại là `"2"`, có một ký tự nên trả về True.

Thử `"12341"`:
- So sánh hai đầu đều là 1.
- Tiếp tục với `"234"`.
- Hai đầu 2 và 4 khác nhau nên trả về False.

## 3. Sửa trường hợp cơ sở

Code cũ:

```python
if len(code) == 1:
    return True
```

Code mới:

```python
if len(code) <= 1:
    return True
```

Điều kiện mới xử lý được cả chuỗi rỗng và chuỗi một ký tự.

Kiểm tra:
- `""` → True
- `"11"` → True
- `"12"` → False

## 4. Ba câu hỏi kiểm tra đệ quy

**Hàm reverse_code():**

1. Trường hợp cơ sở: Chuỗi rỗng trả về `""`, đúng.
2. Phần ghép: Đảo phần còn lại rồi ghép ký tự đầu vào cuối.
3. Tiến về cơ sở: Mỗi lần bỏ một ký tự nên chuỗi ngắn dần đến rỗng.

**Hàm is_symmetric():**

1. Trường hợp cơ sở: Chuỗi rỗng và chuỗi một ký tự đều trả về True.
2. Phần ghép: So sánh ký tự đầu và cuối, nếu bằng nhau thì kiểm tra phần giữa.
3. Tiến về cơ sở: Mỗi lần bỏ hai ký tự nên chuỗi ngắn dần.

## 5. Số lần gọi đệ quy

- `reverse_code`: Chuỗi dài k có k + 1 lần gọi.
- `is_symmetric`: Nếu chuỗi đối xứng thì có `floor(k/2) + 1` lần gọi.

Ví dụ:
- Chuỗi dài 5: reverse_code gọi 6 lần, is_symmetric gọi 3 lần.
- Chuỗi dài 5.000: reverse_code gọi 5.001 lần, is_symmetric gọi 2.501 lần nếu đối xứng.

Với 5.000 ký tự, chương trình có thể gặp `RecursionError` do giới hạn độ sâu đệ quy mặc định của Python.

## 6. Bốn bộ dữ liệu kiểm thử

| Dữ liệu | Loại kiểm thử | Mong đợi | Thực tế |
|---|---|---|---|
| `"12321"` | Đối xứng độ dài lẻ | True | True |
| `"7887"` | Đối xứng độ dài chẵn | True | True |
| `"123421"` | Không đối xứng, khác ở giữa | False | False |
| `""` | Chuỗi rỗng | True | True |
