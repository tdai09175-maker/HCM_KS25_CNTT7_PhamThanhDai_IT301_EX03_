"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema."""

from suat_chieu import add_show, book, make_shows, sort_shows


def show_menu():
    """In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def print_show(show):
    """In một suất theo định dạng yêu cầu."""
    code, film, time_text, seats = show
    seat_text = "Hết vé" if seats == 0 else f"{seats} ghế trống"
    print(f"{code} | {time_text} | {film} | {seat_text}")


def add_order(shows):
    """Nhận dữ liệu và thêm một suất."""
    code = input("Mã suất: ")
    film = input("Tên phim: ")
    time_text = input("Giờ chiếu (HH:MM): ")
    seats_text = input("Số ghế trống: ")
    code = add_show(shows, code, film, time_text, seats_text)
    print(f"Đã thêm suất {code}")


def order(shows):
    """Nhận dữ liệu và đặt vé."""
    code = input("Mã suất: ")
    qty_text = input("Số vé: ")
    remaining = book(shows, code, qty_text)
    print(f"Đặt vé thành công. Còn {remaining} ghế")


def main():
    """Chạy vòng lặp menu và xử lý lỗi nghiệp vụ."""
    shows = make_shows()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            if choice == "1":
                print("1. Theo giờ chiếu")
                print("2. Theo ghế trống")
                sub_choice = input("Xếp theo (1-2): ").strip()

                if sub_choice == "1":
                    mode = "gio"
                elif sub_choice == "2":
                    mode = "ghe"
                else:
                    print(
                        "Lỗi: Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2."
                    )
                    continue

                rows, passes = sort_shows(shows, mode)
                for show in rows:
                    print_show(show)
                print(f"(xếp xong sau {passes} lượt)")

            elif choice == "2":
                add_order(shows)

            elif choice == "3":
                order(shows)

            elif choice == "4":
                print("Tạm biệt!")
                break

            else:
                print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
