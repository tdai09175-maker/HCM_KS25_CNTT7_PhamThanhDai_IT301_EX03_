"""Nghiệp vụ lịch suất chiếu Galaxy Cinema."""


def make_shows():
    """Trả về dữ liệu suất mẫu."""
    return [
        ["S1", "Mắt Biếc 2", "19:30", 42],
        ["S2", "Lật Mặt 8", "09:15", 120],
        ["S3", "Mắt Biếc 2", "14:00", 5],
        ["S4", "Hoạt hình Tí Hon", "10:45", 0],
        ["S5", "Lật Mặt 8", "21:50", 42],
    ]


def check_time(text):
    """Kiểm tra giờ HH:MM trong khoảng 08:00 đến 23:59."""
    text = text.strip()
    if len(text) != 5 or text[2] != ":":
        raise ValueError(
            "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
        )

    hour_text = text[:2]
    minute_text = text[3:]
    if not hour_text.isdigit() or not minute_text.isdigit():
        raise ValueError(
            "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
        )

    hour = int(hour_text)
    minute = int(minute_text)
    if hour < 8 or hour > 23 or minute > 59:
        raise ValueError(
            "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
        )

    return text


def find_show(shows, code):
    """Tìm suất theo mã, không phân biệt hoa thường."""
    code = code.strip().upper()
    for show in shows:
        if show[0] == code:
            return show
    raise ValueError(f"Không có suất {code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất hợp lệ và trả về mã suất đã chuẩn hóa."""
    code = code.strip().upper()
    film = film.strip()

    if not code:
        raise ValueError("Mã suất trống hoặc đã có: ")
    if film == "":
        raise ValueError("Tên phim không được để trống")
    if any(show[0] == code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code}")

    time_text = check_time(time_text)

    try:
        seats = int(seats_text)
    except (TypeError, ValueError):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200") from None

    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([code, film, time_text, seats])
    return code


def sort_shows(shows, mode):
    """Xếp bản sao bằng Bubble sort có cờ và trả về (danh sách, số lượt)."""
    if mode not in ("gio", "ghe"):
        raise ValueError("mode phải là 'gio' hoặc 'ghe'")

    working = shows.copy()
    count = 0

    for i in range(len(working) - 1):
        swapped = False
        for j in range(len(working) - i - 1):
            current = working[j]
            following = working[j + 1]

            if mode == "gio":
                wrong_order = (
                    current[2] > following[2]
                    or (
                        current[2] == following[2]
                        and current[0] > following[0]
                    )
                )
            else:
                wrong_order = (
                    current[3] < following[3]
                    or (
                        current[3] == following[3]
                        and current[0] > following[0]
                    )
                )

            if wrong_order:
                working[j], working[j + 1] = following, current
                swapped = True

        count += 1
        if not swapped:
            break

    return working, count


def book(shows, code, qty_text):
    """Đặt vé hợp lệ và trả về số ghế còn lại."""
    show = find_show(shows, code)

    try:
        qty = int(qty_text)
    except (TypeError, ValueError):
        raise ValueError("Số vé phải từ 1 đến 10") from None

    if qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= qty
    return show[3]
