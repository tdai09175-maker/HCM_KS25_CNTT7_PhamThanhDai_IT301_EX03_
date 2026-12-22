# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

### 1.1. Dữ liệu dùng chung

Mỗi suất chiếu được lưu trong một danh sách hoặc tuple theo thứ tự:

`[mã suất, tên phim, giờ chiếu HH:MM, số ghế trống]`

- Mã suất được chuẩn hóa về chữ hoa và không phân biệt hoa thường.
- `make_shows()` trả về 5 suất mẫu theo thứ tự nhập:

| Mã | Tên phim | Giờ | Ghế trống |
|---|---|---|---|
| S1 | Mắt Biếc 2 | 19:30 | 42 |
| S2 | Lật Mặt 8 | 09:15 | 120 |
| S3 | Mắt Biếc 2 | 14:00 | 5 |
| S4 | Hoạt hình Tí Hon | 10:45 | 0 |
| S5 | Lật Mặt 8 | 21:50 | 42 |

### 1.2. Input / Output từng chức năng

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Lỗi / bẫy |
|---|---|---|---|
| Xem theo giờ | Chọn `1` trong menu phụ | Danh sách theo giờ tăng dần; cùng giờ theo mã tăng dần; in `(xếp xong sau <k> lượt)` | Chọn khác `1`/`2`: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| Xem theo ghế | Chọn `2` trong menu phụ | Danh sách theo ghế giảm dần; cùng ghế theo mã tăng dần; in `(xếp xong sau <k> lượt)` | Chọn khác `1`/`2`: cùng thông báo ở trên |
| Thêm suất | Mã, tên phim, giờ `HH:MM`, số ghế | Trả mã suất đã chuẩn hóa và in `Đã thêm suất <mã>` | Mã trống hoặc trùng; tên trống; giờ sai; ghế không phải số hoặc ngoài `[0, 200]` |
| Đặt vé | Mã suất, số vé | Trả số ghế còn lại và cập nhật suất | Mã không tồn tại; số vé không phải số nguyên hoặc ngoài `[1, 10]`; đặt quá số ghế |
| Thoát | Chọn `4` | Kết thúc chương trình | Chọn menu khác `1`-`4`: in thông báo menu sai |

### 1.3. Thông báo lỗi chuẩn

Các lỗi nghiệp vụ được truyền ra bằng `ValueError` và chương trình menu thêm tiền tố `Lỗi: ` khi in:

- `Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`
- `Mã suất trống hoặc đã có: <mã>`
- `Tên phim không được để trống`
- `Số ghế phải là số nguyên từ 0 đến 200`
- `Số vé phải từ 1 đến 10`
- `Suất <mã> chỉ còn <k> ghế`
- `Không có suất <mã>`
- `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.`

Các hàm nghiệp vụ không gọi `input()` hoặc `print()`; việc đọc và in nằm trong `main.py`.

### 1.4. Kết quả hiển thị của một suất

- Ghế trống lớn hơn 0: `<mã> | <giờ> | <tên phim> | <k> ghế trống`
- Ghế trống bằng 0: `<mã> | <giờ> | <tên phim> | Hết vé`

## 2. Luồng chương trình

### 2.1. Luồng tổng quát

1. Gọi `make_shows()` để tạo danh sách suất ban đầu.
2. In menu chính gồm 4 chức năng.
3. Đọc lựa chọn của người dùng.
4. Điều hướng theo lựa chọn:
   - `1`: vào menu phụ xem suất.
   - `2`: đọc dữ liệu rồi gọi `add_show()`.
   - `3`: đọc mã và số vé rồi gọi `book()`.
   - `4`: kết thúc chương trình.
   - Khác `1`-`4`: in lỗi và quay lại menu chính.
5. Nếu thao tác nghiệp vụ phát sinh `ValueError`, bắt lỗi tại lớp menu, in `Lỗi: <nội dung>` và không dừng chương trình.
6. Sau mỗi thao tác không thoát, in lại menu chính.

### 2.2. Mã giả

```text
shows = make_shows()

while True:
    print(menu_chinh)
    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        print(menu_phu)
        sub_choice = input("Xếp theo (1-2): ")

        if sub_choice == "1":
            rows, passes = sort_shows(shows, "gio")
        elif sub_choice == "2":
            rows, passes = sort_shows(shows, "ghe")
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
            continue

        for show in rows:
            print_show(show)
        print("(xếp xong sau {passes} lượt)")

    elif choice == "2":
        code = input("Mã suất: ")
        film = input("Tên phim: ")
        time_text = input("Giờ chiếu (HH:MM): ")
        seats_text = input("Số ghế trống: ")
        code = add_show(shows, code, film, time_text, seats_text)
        print("Đã thêm suất " + code)

    elif choice == "3":
        code = input("Mã suất: ")
        qty_text = input("Số vé: ")
        remaining = book(shows, code, qty_text)
        print("Còn lại " + remaining + " ghế")

    elif choice == "4":
        break

    else:
        print("Lựa chọn không hợp lệ")
```

### 2.3. Chi tiết từng chức năng

#### Xem suất chiếu

- Menu phụ chỉ nhận `1` hoặc `2`.
- `1` gọi `sort_shows(shows, "gio")`.
- `2` gọi `sort_shows(shows, "ghe")`.
- `sort_shows()` luôn trả về danh sách mới, nên danh sách gốc không bị thay đổi.
- Dùng kết quả trả về để in; không gọi `list.sort()` hoặc `sorted()`.

#### Thêm suất

1. Nhận mã, tên phim, giờ và số ghế dạng chuỗi.
2. Chuẩn hóa mã bằng `strip().upper()`.
3. Kiểm tra mã trống và mã đã tồn tại.
4. Kiểm tra tên phim sau khi bỏ khoảng trắng hai đầu.
5. Gọi `check_time()` để kiểm tra giờ.
6. Chuyển số ghế sang `int`, kiểm tra từ `0` đến `200`.
7. Chỉ khi tất cả hợp lệ mới thêm suất vào danh sách.

#### Đặt vé

1. Gọi `find_show()` để tìm mã, không phân biệt hoa thường.
2. Chuyển số vé sang `int`.
3. Kiểm tra số vé từ `1` đến `10`.
4. Kiểm tra số vé không vượt quá ghế còn lại.
5. Chỉ khi hợp lệ mới trừ số vé khỏi suất.

## 3. Hàm so sánh và Bubble sort có cờ

### 3.1. Hàm “suất a đứng trước suất b”

Mỗi suất có cấu trúc `[mã, tên phim, giờ, ghế]`.

#### Xếp theo giờ

Suất `a` đứng trước suất `b` khi:

```text
a[2] < b[2]
hoặc
a[2] == b[2] và a[0] < b[0]
```

Giờ có dạng `HH:MM`, nên so sánh chuỗi theo thứ tự từ điển cho kết quả tăng dần về thời gian.

#### Xếp theo ghế trống

Suất `a` đứng trước suất `b` khi:

```text
a[3] > b[3]
hoặc
a[3] == b[3] và a[0] < b[0]
```

Khi cùng số ghế, mã suất tăng dần làm khóa phụ.

### 3.2. Bubble sort có cờ dừng sớm

```text
working = copy(shows)
n = length(working)
passes = 0

for i from 0 to n - 2:
    swapped = False

    for j from 0 to n - i - 2:
        if a[j] đứng sau a[j + 1]:
            swap(a[j], a[j + 1])
            swapped = True

    passes = passes + 1

    if swapped == False:
        break

return working, passes
```

Ý nghĩa của cờ `swapped`:

- `True`: ít nhất một cặp bị đổi chỗ trong lượt hiện tại, nên danh sách có thể chưa xếp xong.
- `False`: không có cặp nào sai thứ tự, danh sách đã xếp xong; dừng sớm.

Mỗi lượt luôn bỏ qua phần cuối đã được đặt đúng vị trí. Với danh sách rỗng hoặc một phần tử, không có vòng lặp nào nên số lượt là `0`.

### 3.3. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Kiểm tra mode]
    B --> C[working = bản sao của shows]
    C --> D[passes = 0]
    D --> E{i < n - 1?}
    E -- Không --> I[Trả về working, passes]
    E -- Có --> F[swapped = False]
    F --> G{j < n - i - 1?}
    G -- Không --> H[passes = passes + 1]
    H --> J{swapped == False?}
    J -- Có --> I
    J -- Không --> E
    G -- Có --> K{a[j] đứng sau a[j + 1]?}
    K -- Có --> L[Đổi chỗ hai phần tử]
    L --> M[swapped = True]
    M --> G
    K -- Không --> G
```

## 4. Chạy tay xếp theo giờ

### 4.1. Danh sách ban đầu

```text
[S1 19:30, S2 09:15, S3 14:00, S4 10:45, S5 21:50]
```

Mục tiêu:

```text
[S2 09:15, S4 10:45, S3 14:00, S1 19:30, S5 21:50]
```

### 4.2. Theo dõi từng lượt

| Lượt | So sánh / thay đổi | Danh sách sau lượt | Cờ `swapped` |
|---|---|---|---|
| 0 | Chưa chạy | S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50) | - |
| 1 | S1-S2 đổi; S1-S3 đổi; S1-S4 đổi; S1-S5 không đổi | S2(09:15), S3(14:00), S4(10:45), S1(19:30), S5(21:50) | `True` |
| 2 | S2-S3 không đổi; S3-S4 đổi; S3-S1 không đổi; S1-S5 không đổi | S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50) | `True` |
| 3 | Không cặp nào sai thứ tự | S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50) | `False` |

Sau lượt 3, `swapped == False`, vì vậy thuật toán dừng và trả `passes = 3`.

### 4.3. Vì sao lượt cuối vẫn phải chạy?

Sau lượt 2, danh sách nhìn đã đúng thứ tự, nhưng thuật toán không thể kết luận chỉ bằng cách quan sát danh sách. Nó phải chạy một lượt kiểm tra để xác nhận không còn cặp nào sai thứ tự.

- Nếu lượt cuối có ít nhất một swap, danh sách có thể chưa xếp xong.
- Nếu lượt cuối không có swap, cờ `False` chứng minh danh sách đã xếp xong.

Vì vậy lượt cuối không đổi chỗ nhưng vẫn cần thiết để xác nhận kết quả và kích hoạt dừng sớm.

## 5. Các điểm cần lưu ý khi triển khai

- `make_shows()` là dữ liệu mẫu và phải giữ nguyên.
- `sort_shows()` phải dùng bản sao để không sửa lịch gốc.
- `add_show()` phải kiểm tra mã trùng trên **từng phần tử** (`shows[i][0]`), không chỉ phần tử đầu tiên.
- `add_show()` phải kiểm tra giới hạn ghế tối đa là `200`.
- Các suất mới nên được lưu bằng danh sách thay vì tuple để `book()` có thể cập nhật số ghế bằng phép gán.
- Chỉ cập nhật ghế sau khi mọi kiểm tra đều hợp lệ; nếu lỗi, số ghế phải không đổi.
- Khi gọi `find_show()`, mã được bỏ khoảng trắng và chuyển hoa để tìm không phân biệt hoa thường.
- Các hàm nghiệp vụ không được in hoặc đọc dữ liệu trực tiếp; mọi thông báo lỗi thuộc về lớp menu.
