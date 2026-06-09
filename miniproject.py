def get_valid_string(prompt):
    while True:
        value = input(prompt)
        if value:
            return value 
        print("Lỗi: Dữ liệu bắt buộc nhập, không được để trống. Vui lòng nhập lại.")

def get_valid_price(prompt):
    while True:
        try:
            value = input(prompt).strip()
            value_int = int(value)
            if value_int > 0: 
                return value_int
            print("Lỗi: Giá trị phải là số nguyên lớn hơn 0. Vui lòng nhập lại.") 
        except ValueError:
            print("Sai định dạng. Vui lòng nhập lại số nguyên!!") 
            
def display_orders(orders_list):
    if not orders_list:
        print("Hệ thống hiện chưa có đơn hàng nào!")
        return 
    
    print("--- DANH SÁCH ĐƠN HÀNG ĐẠI LÝ ---") 
    print(f"{'Mã ĐH':<10} | {'Tên Đại Lý':<25} | {'Giá Trị (VNĐ)':>15} | {'Trạng Thái':<10}")
    print("-"*69)
    
    for order in orders_list:
        print(f"{order['id']:<10} | {order['name']:<25} | {order['price']:>15,} | {order['status']:<10}")
    print("-"*69)

def add_order(orders):
    print("--- TẠO MỚI ĐƠN HÀNG ---") 
    order_id = get_valid_string("Nhập mã đơn hàng: ") 
    
    for order in orders: 
        if order['id'] == order_id:
            print("Mã hàng đã tồn tại trong danh sách. Thao tác bị hủy.")
            return 
        
    name = get_valid_string("Nhập tên đại lý: ")
    price = get_valid_price("Nhập giá trị đơn hàng (VNĐ): ")
    
    new_order = {
        'id': order_id.upper(),
        'name': name.strip().title() ,
        'price': price,
        'status':"Unpaid" 
    }
    orders.append(new_order)
    print(f"[Thành công]: Đơn hàng {order_id.upper()} đã được tạo thành công")
   
def update_status_orders(orders):
    print("--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")
    update_id = get_valid_string("Nhập mã đơn hàng cần cập nhật: ")
    
    for order in orders:
        if order['id'].upper() == update_id.upper(): 
            if order['status'] == 'Unpaid':
                print(f"Tìm thấy đơn hàng của: {order['name']} (Giá trị: {order['price']})") 
                order['status'] = 'Paid'
                print(f"[Thành công]: Đơn hàng {order['id']} đã được cập nhật trạng thái ĐÃ THANH TOÁN!") 
                return 
            else:
                print("[Lỗi]: Đơn hàng này đã được thanh toán trước đó!") 
                return 
            
    print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã {update_id}") 
                
def calculate_revenue(orders):
    total_revenue = sum(order['price'] for order in orders if order['status'] == 'Paid') 
    discount_percent = 5 if total_revenue >= 100000000 else 0 
    discount_amount = (total_revenue * discount_percent) // 100 
    
    return total_revenue, discount_percent, discount_amount 
   
def main():
    orders = [
        {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
        {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
    ]

    while True:
        print("\n--- HỆ THỐNG QUẢN LÝ ĐƠN HÀNG ĐẠI LÝ ---")
        print("1. Xem danh sách đơn hàng hiện có")
        print("2. Tạo mới đơn hàng đại lý")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & Chiết khấu")
        print("5. Thoát chương trình") 
        
        choice = input("Nhập lựa chọn của bạn (1-5): ").strip() 
        
        match choice:
            case "1":
                display_orders(orders)
            case "2":
                add_order(orders) 
            case "3":
                update_status_orders(orders) 
            case "4":
                total, percent, amount = calculate_revenue(orders)
                print("--- BÁO CÁO TÀI CHÍNH DOANH NGHIỆP ---") 
                print(f"Tổng doanh thu thực tế: {total:,} VND")
                print(f"Phần trăm chiết khấu: {percent}%")
                print(f"Số tiền chiết khấu: {amount:,} VND")
            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống. Chào tạm biệt!")
                break
            case _:
                print("Lỗi: Lựa chọn không hợp lệ. Vui lòng nhập lại.") 
            
if __name__ == "__main__":
    main()