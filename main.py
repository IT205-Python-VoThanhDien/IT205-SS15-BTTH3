# ==========================================
# KHỞI TẠO DỮ LIỆU TOÀN CỤC (GLOBAL VARIABLES)
# ==========================================
available_seats = 50
flight_revenue = 0.0
BASE_PRICE = 2000.0

# ==========================================
# CÁC HÀM NGHIỆP VỤ (FUNCTIONS)
# ==========================================

def calculate_ticket_cost(quantity, ticket_class):
    """
    Hàm tính toán tổng chi phí đặt vé dựa trên số lượng và hạng vé.
    
    Args:
        quantity (int): Số lượng vé khách hàng muốn đặt.
        ticket_class (int): Hạng vé (1 cho Economy, 2 cho Business).
        
    Returns:
        float: Tổng số tiền cuối cùng (đã bao gồm 5% phí dịch vụ).
    """
    if ticket_class == 1:
        price_per_ticket = BASE_PRICE
    else:  # ticket_class == 2
        price_per_ticket = BASE_PRICE * 1.5
        
    subtotal = quantity * price_per_ticket
    service_fee = subtotal * 0.05
    total_cost = subtotal + service_fee
    
    return total_cost


def process_booking(quantity, ticket_class):
    """
    Hàm xử lý logic đặt vé, trừ số ghế trống và cộng doanh thu.
    """
    global available_seats, flight_revenue
    
    # Bẫy 1 - Overbooking: Kiểm tra sức chứa
    if quantity > available_seats:
        print(f"Rất tiếc, chuyến bay chỉ còn {available_seats} chỗ trống.")
        return
        
    # Gọi hàm tính tiền để lấy tổng chi phí
    total_cost = calculate_ticket_cost(quantity, ticket_class)
    
    # Cập nhật biến toàn cục
    available_seats -= quantity
    flight_revenue += total_cost
    
    # Tính toán ngược lại để in hóa đơn chi tiết
    subtotal = total_cost / 1.05
    service_fee = total_cost - subtotal
    class_name = "Economy" if ticket_class == 1 else "Business"
    
    print("\n-> Xác nhận đặt chỗ:")
    print(f"Số lượng: {quantity} | Hạng: {class_name}")
    print(f"Tạm tính: ${subtotal:.1f}")
    print(f"Phí dịch vụ (5%): ${service_fee:.1f}")
    print(f"Tổng thanh toán: ${total_cost:.1f}")
    print(f"Đặt vé thành công! Ghế trống còn lại: {available_seats}")


def process_refund(quantity):
    """
    Hàm xử lý logic hoàn vé, khôi phục số lượng ghế và trừ doanh thu.
    """
    global available_seats, flight_revenue
    
    # Bẫy 2 - Ghost Refund: Hủy khống vé
    if available_seats + quantity > 50:
        print("Lỗi: Số lượng vé hủy vượt quá số vé đã bán ra.")
        return 0.0
        
    # Tính tiền hoàn lại (80% giá vé cơ bản)
    refund_amount = quantity * (BASE_PRICE * 0.8)
    
    # Cập nhật trạng thái hệ thống
    available_seats += quantity
    flight_revenue -= refund_amount
    
    print(f"Hủy vé thành công. Hệ thống đã hoàn lại: ${refund_amount:.1f} (80% giá cơ bản).")
    print(f"Ghế trống hiện tại: {available_seats}")
    
    return refund_amount


def print_flight_status():
    """
    Hàm in ra tình trạng chuyến bay hiện tại.
    Bao gồm sức chứa tối đa, ghế đã đặt, ghế trống và tổng doanh thu.
    """
    booked_seats = 50 - available_seats
    print("\n--- TÌNH TRẠNG CHUYẾN BAY VN2026 ---")
    print(f"Sức chứa tối đa: 50")
    print(f"Ghế đã đặt: {booked_seats}")
    print(f"Ghế trống: {available_seats}")
    print(f"Tổng doanh thu hiện tại: ${flight_revenue:.1f}")


def get_valid_input(prompt, is_class_selection=False):
    """
    Hàm tiện ích xử lý Bẫy 3 - Dữ liệu rác: 
    Đảm bảo input nhập vào là số nguyên, lớn hơn 0 và đúng hạng vé nếu có.
    """
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Lỗi: Số lượng nhập vào phải lớn hơn 0.")
                continue
                
            if is_class_selection and value not in [1, 2]:
                print("Lỗi: Hạng vé không hợp lệ. Vui lòng nhập 1 (Economy) hoặc 2 (Business).")
                continue
                
            return value
        except ValueError:
            print("Lỗi: Dữ liệu không hợp lệ. Vui lòng nhập số.")

# ==========================================
# CHƯƠNG TRÌNH CHÍNH (MAIN LOOP)
# ==========================================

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
        
        if choice == '1':
            print("\n--- ĐẶT VÉ MÁY BAY ---")
            quantity = get_valid_input("Nhập số lượng vé: ")
            ticket_class = get_valid_input("Chọn hạng vé (1: Economy, 2: Business): ", is_class_selection=True)
            process_booking(quantity, ticket_class)
            
        elif choice == '2':
            print("\n--- HỦY VÉ & HOÀN TIỀN ---")
            quantity = get_valid_input("Nhập số lượng vé muốn hủy: ")
            process_refund(quantity)
            
        elif choice == '3':
            print_flight_status()
            
        elif choice == '4':
            print("Đóng hệ thống thành công. Tạm biệt!")
            break
            
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 4.")

# Kích hoạt chương trình
if __name__ == "__main__":
    main()