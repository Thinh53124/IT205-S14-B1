# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    print("Đã tính xong tổng tiền:", total)
    return total
    # Hàm đang kết thúc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
order_total = calculate_final_price(100000,0.1,15000)
# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)
"""
1. Quan sát dòng gọi hàm: calculate_final_price(100000, 15000, 0.1). Theo định nghĩa hàm ban đầu, giá trị 15000 đang được gán cho tham số nào? Giá trị 0.1 đang được gán cho tham số nào?
- giá trị 15000 đang được gán cho tham số discount
- giá trị 0.1 đang được gán cho tham số shipping_fee

2. Việc gán sai tham số ở câu 1 đã dẫn đến công thức toán học bị sai lệch như thế nào khiến kết quả in ra là một số âm? (Gợi ý: giải thích phép nhân đang diễn ra).
- vì total = price - (price * discount) + shipping_fee mà gán sai tham số nên:
+ Từ total = 100000 - (100000 * 0.1) + 15000 thành total = 100000 - (100000 * 15000) + 0.1

3. Vì sao dòng lệnh final_payment = order_total + 5000 lại gây ra lỗi TypeError?
- Vì trong function ban đầu không có return để trả về giá trị => order_total = calculate_final_price() -> order_total = none

4. Biến order_total đang mang giá trị gì? Tại sao nó lại mang giá trị đó?
- Biến order_total đang mang giá trị none
- Vì trong function ban đầu không có return để trả về giá trị => giá trị của calculate_final_price() là none

5. Sự khác biệt giữa việc dùng print(total) và return total trong một hàm là gì?
- print(total) chỉ in ra giá trị trong hàm 
- return total sẽ lưu và trả về giá trị trong hàm để tránh việc giá trị hàm trả về none

6. Cần sửa đổi hàm calculate_final_price như thế nào để biến order_total nhận được kết quả tính toán chính xác thay vì gây lỗi?
- Cần thêm vào hàm calculate_final_price thêm return total để biến order_total nhận được kết quả tính toán chính xác
"""