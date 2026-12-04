"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                try:
                    k_in = int(input("Số giao dịch: "))

                    if k_in < 0:
                        raise ValueError
                    
                    result = latest_first(txs, k_in)

                    for tx in result:
                        print(f"{tx[0]} | {tx[1]} | {money(tx[2])}")

                except ValueError:
                    print("Lỗi: Số giao dịch phải là số nguyên không âm")

            case "2":
                content = input("Nội dung: ")

                amount_text = input("Số tiền (âm là tiền ra): ")

                try:
                    tx = add_tx(txs, content, amount_text)

                    print(f"Đã ghi {tx[0]}: {money(tx[2])}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")

            case "3":
                try:
                    n_in = int(input("Số phần tử (1-100): "))

                    if n_in < 1 or n_in > 100:
                        raise ValueError

                    result = capacity_steps(n_in)

                    print("số phần tử | getsizeof (byte)")

                    for count, size in result:
                        print(count, "|", size)

                except ValueError:
                    print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
            case "4":
                result = benchmark(SIZES)

                print("n | insert(0) (ms) | đọc từ cuối (ms)")

                for n, old_ms, new_ms in result:
                    print(n, "|", old_ms, "|", new_ms)
            case "5":
                print("Cảm ơn quý khách đã sử dụng MB Bank!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")



if __name__ == "__main__":
    main()
