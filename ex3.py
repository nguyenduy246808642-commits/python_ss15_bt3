available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0

def calculate_ticket_price(quantity, ticket_class):
    if ticket_class == 1:
        ticket_price = BASE_PRICE
        class_name = "Economy"
    else:
        ticket_price = BASE_PRICE * 1.5
        class_name = "Business"

    subtotal = quantity * ticket_price
    service_fee = subtotal * 0.05
    final_total = subtotal + service_fee

    return final_total, subtotal, service_fee, class_name


def book_ticket(quantity, total_amount):
    global available_seats
    global flight_revenue

    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return False

    available_seats -= quantity
    flight_revenue += total_amount

    return True


def cancel_ticket(quantity):
    global available_seats
    global flight_revenue

    if available_seats + quantity > 50:
        return None

    refund_amount = quantity * BASE_PRICE * 0.8

    available_seats += quantity
    flight_revenue -= refund_amount

    return refund_amount


def display_flight_status():
    booked_seats = 50 - available_seats
    print("--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print("Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue}")
def main():
    while True:
        print("\n============= SKYBOOKING SYSTEM =============")
        print("Chuyến bay: VN2026 | Khởi hành: Hà Nội")
        print("1. Đặt vé máy bay")
        print("2. Hủy vé & Hoàn tiền")
        print("3. Xem tình trạng chuyến bay")
        print("4. Đóng hệ thống")
        print("=============================================")

        choice = input("Chọn chức năng (1-4): ")

        match choice:
            case "1":
                print("--- ĐẶT VÉ MÁY BAY ---")

                try:
                    quantity = int(input("Nhập số lượng vé: "))

                    if quantity <= 0:
                        print("Số lượng vé phải lớn hơn 0.")
                        continue

                    ticket_class = int(
                        input("Chọn hạng vé (1: Economy, 2: Business): ")
                    )

                    if ticket_class not in [1, 2]:
                        print("Hạng vé không hợp lệ.")
                        continue

                    final_total, subtotal, service_fee, class_name = (
                        calculate_ticket_price(quantity, ticket_class)
                    )

                    if book_ticket(quantity, final_total):
                        print("-> Xác nhận đặt chỗ:")
                        print(f"Số lượng: {quantity} | Hạng: {class_name}")
                        print(f"Tạm tính: ${subtotal}")
                        print(f"Phí dịch vụ (5%): ${service_fee}")
                        print(f"Tổng thanh toán: ${final_total}")
                        print(
                            f"Đặt vé thành công! Ghế trống còn lại: {available_seats}"
                        )
                except ValueError:
                    print("Dữ liệu nhập không hợp lệ.")

            case "2":
                print("--- HỦY VÉ & HOÀN TIỀN ---")

                try:
                    quantity = int(input("Nhập số lượng vé muốn hủy: "))

                    if quantity <= 0:
                        print("Số lượng vé phải lớn hơn 0.")
                        continue

                    refund_amount = cancel_ticket(quantity)

                    if refund_amount is None:
                        print(
                            "Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra."
                        )
                    else:
                        print(
                            f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount} (80% giá cơ bản)."
                        )
                        print(
                            f"Ghế trống hiện tại: {available_seats}"
                        )

                except ValueError:
                    print("Dữ liệu nhập không hợp lệ.")

            case "3":
                display_flight_status()

            case "4":
                print("Đóng hệ thống thành công.")
                print("Kết thúc phiên làm việc.")
                break
            case _:
                print("Lựa chọn không hợp lệ.")
main()