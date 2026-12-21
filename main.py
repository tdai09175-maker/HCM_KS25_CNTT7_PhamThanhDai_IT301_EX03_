"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")

def add_order(show):
    code = input('Hãy nhập mã phim:').strip().upper()
    film = input('Hãy nhập tên phim:').strip()
    time = input('Hãy nhập thời gian:').strip()
    seat = input('Nhập số ghế trống:').strip()

    result = add_show(show,code,film,time,seat)
    print('Đã thêm',result)


def order(show):

    code = input('Hãy nhập mã chiếu phim:').strip().upper()
    qty = input('Hãy nhập số lượng ghế đặt:').strip()

    result = book(show,code,qty)

show = make_shows()
def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        match choice:
            case "1":
                print("1. Xem theo giờ chiếu")
                print("2. Xem theo ghế trống")
                sub_choice = input("Chọn (1-2): ").strip()
                if sub_choice == "1":
                    result, passes = sort_shows(show, "gio")

                elif sub_choice == "2":
                    result, passes = sort_shows(show, "ghe")

                else:
                    print("Lỗi: Lựa chọn không hợp lệ")
                    continue

                for item in result:
                    print(item)

                print("Số lượt Bubble:", passes)
            
            case '2':
                add_order(show)
            
            case '3':
                order(show)
            
            case '4':
                print('Kết thúc')
                break

            case _:
                print('Vui lòng nhập lại')
                

    


if __name__ == "__main__":
    main()
