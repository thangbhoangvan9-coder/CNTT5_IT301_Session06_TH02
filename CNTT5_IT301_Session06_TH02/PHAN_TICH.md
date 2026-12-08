# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **Xem sơ đồ (1)** | Không có dữ liệu nhập (sử dụng phòng mẫu) | Hiển thị sơ đồ 2 chiều và "Còn trống a/b ghế" | - |
| **Đặt ghế (2)** | `text`: chuỗi tên ghế (ví dụ `"a5"`, `"C5"`), đã được strip | In "Đã đặt ghế C5." | - `Lỗi: Ghế <GHẾ> đã có người đặt` nếu ghế đã từng đặt |
| **Hủy ghế (3)** | `text`: chuỗi tên ghế | In "Đã hủy ghế C6." | - `Lỗi: Ghế <GHẾ> chưa được đặt` nếu ghế đang trống |
| **Tìm ghế cùng (4)** | `text`: số nguyên k (1–10) | In "Gợi ý: A5 đến A7" hoặc "Không còn đủ ghế liền nhau." | - `Lỗi: Số người phải là số nguyên từ 1 đến 10` nếu k ngoài khoảng |
| **Thoát (5)** | Không có | In "Chúc quý khách xem phim vui vẻ!" và thoát chương trình | - |

---

## 2. Luồng chương trình

1. Khởi tạo phòng `hall` bằng `make_sample_hall()`.
2. Vòng lặp hiển thị menu lựa chọn 1–5.
3. Đọc chọn lựa của người dùng (chuyển sang chuỗi, strip khoảng trắng).
4. Phân nhánh theo lựa chọn:

   - **1**: In sơ đồ (`render(hall)`) rồi hiển thị thông tin ghế trống.
   - **2**: Yêu cầu nhập tên ghế, gọi `book(hall, text)`.
     * Nếu thành công → in "Đã đặt ghế {SEAT}.".
     * Nếu ValueError → in "Lỗi: {message}".
   - **3**: Yêu cầu nhập tên ghế, gọi `cancel(hall, text)`.
     * Nếu thành công → in "Đã hủy ghế {SEAT}.".
     * Nếu ValueError → in "Lỗi: {message}".
   - **4**: Yêu cầu nhập số người k, kiểm tra k là số nguyên 1–10.
     * Nếu không hợp lệ → in "Lỗi: Số người phải là số nguyên từ 1 đến 10".
     * Nếu hợp lệ → gọi `find_block(hall, k)`.
       - Trả block → in "Gợi ý: {first} đến {last}".
       - None → in "Không còn đủ ghế liền nhau."
   - **5**: In lời chào và thoát vòng lặp.
   - **Không phải 1–5**: In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." và quay lại menu.

5. Lặp lại bước 2 cho đến khi người dùng chọn 5.

---

## 3. Sơ đồ tham chiếu; kiểm chứng bằng `is`

### 3.1 `[["."] * 3] * 2` (cách tạo lỗi)

```text
list_a = ["."] * 3      # ['.', '.', '.']
list_b = list_a * 2     # [['.', '.', '.'], ['.', '.', '.']]
```
Kết quả: **cả 2 hàng đều tham chiếu đến cùng một list** (`list_a`). Khi đặt ghế qua `hall[0][1] = "X"`, cả `hall[1][1]` cũng thành "X". Đây là **bẫy 1** trong đề bài.

### 3.2 Cách tạo phòng đúng (sử dụng `make_hall`)

```python
hall = [["." for _ in range(cols)] for _ in range(rows)]
```

Kết quả: **mỗi hàng là một object list riêng biệt**. Kiểm chứng bằng `is`:

```python
hall[0] is not hall[1]   # True – các list khác nhau
hall[0][1] = "X"
hall[1][1] == "."         # True – chưa ảnh hưởng
```

Cách này đảm bảo **bẫy 1 không xảy ra**: đặt ghế ở hàng A không làm thay đổi hàng B.

---

## 4. Công thức đổi `C5` thành chỉ số; Big-O

### 4.1 Chuyển tên ghế → chỉ số (hàm `parse_seat`)

```text
C5  →  (2, 4)           # hàng C (index 2), ghế 5 (index 4)
```

Thao tác:
- Lấy ký tự chữ cái đầu: `letter = text[0]`.
- `row_idx = ord(letter.upper()) - ord("A")`      → 0–25 cho A–Z.
- `digits = text[1:]`                              → "5".
- `col_idx = int(digits) - 1`                      → 0–29 cho 30 ghế.
- Kiểm tra biên: `0 ≤ row_idx < rows`, `0 ≤ col_idx < cols`.

Phức tạp thời gian: **O(1)** (chỉ các phép toán cơ bản, không phụ thuộc kích thước phòng).

### 4.2 `book` và `cancel`

Cả hai đều gọi `parse_seat` (O(1)) rồi truy cập list `hall[row][col]` – cũng **O(1)**.

### 4.3 `free_count`

Duyệt toàn bộ `R × C` ô ghế:

```text
free = sum(row.count(".") for row in hall)
total = R * C
```

Phức tạp thời gian: **O(R × C)** (qua từng ghế một lần).

### 4.4 `find_block`

Duyệt từng hàng từ A đến Z, trong hàng duyệt trái sang phải đếm ghế trống liền nhau:

```text
for từng hàng:
    duyệt C ô → tại nhất tìm k ô trống liêniguous → O(C)
```

Trong trường hợp xấu nhất (không tìm thấy): duyệt hết toàn bộ `R × C` → **O(R × C)**.

Trường hợp tốt nhất (kh block ở hàng đầu tiên, đầu hàng): **O(k)** (dừng sau khi thấy k ghế).

---

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Chức năng kiểm tra |
|---|---|---|
| `make_hall(3, 4)` | `[[".\", "."], [".\", "."], [".\", "."]]` | `check_make` |
| Đặt `hall[0][1] = "X"` | `hall[1][1]` vẫn `".",` các hàng riêng biệt | Kiểm tra `is` |
| `parse_seat(hall, " c5 ")` | `(2, 4)` (chưa phân biệt hoa/thường, strip) | `check_parse` |
| `parse_seat(hall, "F1")` | `ValueError("Ghế ngoài phòng chiếu")` | Kiểm tra hàng F khi phòng 5 hàng |
| `book(hall, "A5")` | Trả `"A5"`; `hall[0][4] = "X"` | `check_book_cancel` |
| `book(hall, "A5")` lặp lại | `ValueError("Ghế A5 đã có người đặt")` | Trùng ghế |
| `find_block(hall, 3)` trên phòng mẫu | `("A5", "A7")` | `check_block` |
| `find_block(hall, 1)` | `("A1", "A1")` (ghế đầu tiên trống) | Đầu vào 1 |
| `find_block(hall, 11)` | `None` (không đủ ghế liền 11) | Không đủ ghế |
| `find_block(make_hall(1, 1), 1)` | `("A1", "A1")` | Phòng 1×1 |
| `find_block` trên 26×30 đầy ghế một nửa | `None` | Kiểm tra hiệu suất `check_big` |