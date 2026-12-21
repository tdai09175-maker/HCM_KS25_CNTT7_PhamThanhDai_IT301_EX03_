"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    text = text.strip()

    if len(text) != 5:
        raise ValueError("Giờ không hợp lệ")

    if text[2] != ":":
        raise ValueError("Giờ không hợp lệ")

    hh = text[:2]
    mm = text[3:]

    if not hh.isdigit() or not mm.isdigit():
        raise ValueError("Giờ không hợp lệ")

    hh = int(hh)
    mm = int(mm)

    if hh < 8 or hh > 23:
        raise ValueError("Giờ không hợp lệ")

    if mm < 0 or mm > 59:
        raise ValueError("Giờ không hợp lệ")

    return text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = code.strip().upper()
    for i in  range(0,len(shows)):
        if code == shows[i][0]:
            return shows[i]
    
    raise ValueError('Không tìm thấy mã số')

            


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code = code.strip().upper()
    film = film.strip()
    

    if code =='':
        raise ValueError('Mã suất không được để trống')
    
    if film == '':
        raise ValueError('Tên phim không được để trống')

    for i in range(0,len(shows)):
        if shows[0] == code:
            raise ValueError('Mã suất đã tồn tại')

    time_text = check_time(time_text)

    try:
        seat = int(seats_text)
    except:
        raise ValueError('Số ghế không được nhập chữ')
    
    if seat < 0:
        raise ValueError('Số ghế không được âm')

    
    shows.append((code,film,time_text,seat))

    return code

def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if mode not in ("gio", "ghe"):
        raise ValueError("mode phải là 'gio' hoặc 'ghe'")
    
    working = shows.copy()
    n = len(working)
    count =0 

    for i in range(n-1):
        swapped = False
        for j in range(n-i-1):
            a = working[j]
            b = working[j+1]
            # tăng dần
            if mode == 'gio':
                if a[2] > b[2] or (a[2]==b[2] and a[0]> b[0]):
                    working[j],working[j+1] = working[j+1],working[j]
                    swapped = True
            # giảm dần  
            if mode == 'ghe':
                if a[3] < b[3] or (a[3]==b[3] and a[0] > b[0]):
                    working[j],working[j+1] = working[j+1],working[j]
                    swapped = True
        
        count +=1

        if not swapped:
            break
    
    return working,count



def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows,code)

    try:
        qty = int(qty_text)
    except:
        raise ValueError('Số vé phải là số nguyên')

    if qty < 1 or qty > 10 :
        raise ValueError('Số vé đặt quá giới hạn')
    
    if qty > show[3]:
        raise ValueError('Không đủ ghế')
    
    show[3] -= qty

    return show[3]
