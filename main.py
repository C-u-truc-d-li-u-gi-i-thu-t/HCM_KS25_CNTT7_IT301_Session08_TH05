"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Dùng chung một bảng để các thông báo mới được giữ trong suốt phiên.
    feed = make_feed()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            # Kết thúc gọn nếu đầu vào đã đóng.
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            return

        if choice == "1":
            try:
                notices = latest(feed, input("Số thông báo: "))
                for index, notice in enumerate(notices, start=1):
                    print(f"{index}. {notice}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            try:
                push(feed, input("Nội dung: "))
                print(f"Đã thêm. Có {feed.size} thông báo.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                print(notice_at(feed, input("Thứ tự: ")))
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            run_bench_menu()
        elif choice == "5":
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


def print_bench_rows(rows):
    """In các kết quả đo theo định dạng bảng trong đề."""
    print("n | list (ms) | danh sách liên kết (ms)")
    for n, list_ms, feed_ms in rows:
        print(f"{n} | {list_ms:.2f} | {feed_ms:.2f}")


def run_bench_menu():
    """Menu phụ chọn phép đo; mọi dữ liệu kích thước đều được định nghĩa sẵn."""
    print("1. Đo thêm n phần tử vào đầu")
    print("2. Đo đọc 200 vị trí rải đều")
    choice = input("Chọn phép đo (1-2): ").strip()

    if choice == "1":
        print_bench_rows(bench_front(FRONT_SIZES))
    elif choice == "2":
        print_bench_rows(bench_index(INDEX_SIZES, probes=200))
    else:
        print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()
