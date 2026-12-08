"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt).
Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Phòng chiếu rows hàng, cols ghế mỗi hàng, mọi ghế trống; mỗi hàng là một list riêng.
    rows từ 1 đến 26, cols từ 1 đến 30, sai báo ValueError("Kích thước phòng không hợp lệ")."""
    if not isinstance(rows, int) or not isinstance(cols, int):
        raise ValueError("Kích thước phòng không hợp lệ")
    if rows < 1 or rows > 26 or cols < 1 or cols > 30:
        raise ValueError("Kích thước phòng không hợp lệ")
    # Tạo mỗi hàng là một list riêng (tránh dùng [[]] * rows khiến các hàng chia sẻ list giống nhau)
    return [["." for _ in range(cols)] for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi "C5" (chữ thường được) thành bộ (chỉ số hàng, chỉ số ghế) tính từ 0.
    Sai dạng (một chữ cái rồi số nguyên)
    báo ValueError("Ghế không hợp lệ"); hàng hoặc số ghế ngoài phòng báo ValueError("Ghế ngoài phòng chiếu")."""
    text = text.strip()
    # Dạng hợp lệ: đúng một chữ cái (A-Z hoặc a-z) rồi một hoặc nhiều chữ số
    if len(text) < 2:
        raise ValueError("Ghế không hợp lệ")
    letter = text[0]
    digits = text[1:]
    if not letter.isalpha() or len(letter) != 1 or not digits.isdigit():
        raise ValueError("Ghế không hợp lệ")
    row_idx = ord(letter.upper()) - ord("A")
    col_idx = int(digits) - 1  # ghế đánh số từ 1, chuyển về chỉ số 0
    num_rows = len(hall)
    num_cols = len(hall[0]) if num_rows > 0 else 0
    if row_idx < 0 or row_idx >= num_rows:
        raise ValueError("Ghế ngoài phòng chiếu")
    if col_idx < 0 or col_idx >= num_cols:
        raise ValueError("Ghế ngoài phòng chiếu")
    return (row_idx, col_idx)


def book(hall, text):
    """Đặt ghế; ghế đã đặt báo ValueError("Ghế <GHẾ> đã có người đặt"). Trả về tên ghế chuẩn ("C5")."""
    row_idx, col_idx = parse_seat(hall, text)
    seat_name = f"{chr(ord('A') + row_idx)}{col_idx + 1}"
    if hall[row_idx][col_idx] == "X":
        raise ValueError(f"Ghế {seat_name} đã có người đặt")
    hall[row_idx][col_idx] = "X"
    return seat_name


def cancel(hall, text):
    """Hủy đặt ghế; ghế đang trống báo ValueError("Ghế <GHẾ> chưa được đặt"). Trả về tên ghế chuẩn."""
    row_idx, col_idx = parse_seat(hall, text)
    seat_name = f"{chr(ord('A') + row_idx)}{col_idx + 1}"
    if hall[row_idx][col_idx] == ".":
        raise ValueError(f"Ghế {seat_name} chưa được đặt")
    hall[row_idx][col_idx] = "."
    return seat_name


def free_count(hall):
    """(số ghế trống, tổng số ghế)."""
    free = 0
    total = 0
    for row in hall:
        total += len(row)
        free += row.count(".")
    return (free, total)


def find_block(hall, k):
    """Tên ghế đầu và ghế cuối của k ghế trống liền nhau đầu tiên (xét hàng A trước, trong hàng từ trái sang phải),
    ví dụ ("A5", "A7"); không có trả None. Mỗi hàng duyệt một lần."""
    num_rows = len(hall)
    if num_rows == 0:
        return None
    num_cols = len(hall[0])
    for r in range(num_rows):
        row = hall[r]
        count = 0
        start = -1
        for c in range(num_cols):
            if row[c] == ".":
                if count == 0:
                    start = c
                count += 1
                if count == k:
                    first = f"{chr(ord('A') + r)}{start + 1}"
                    last = f"{chr(ord('A') + r)}{c + 1}"
                    return (first, last)
            else:
                count = 0
                start = -1
    return None