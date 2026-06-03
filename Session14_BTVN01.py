#1. 15000: discount, 0.1: shipping_fee
#2. total = price - (price * discount) + shipping_fee = -1499899999.9 (Nguyên nhân là do 15000 bị gán nhầm cho discount thay vì shipping_fee.)
#3. Vì order_total đang có giá trị là None
#4. Biến order_total đang mang giá trị là None vì hàm calculate_final_price() ko có lệnh return
#5. print(total): Chỉ hiển thị dữ liệu ra màn hình, không trả dữ liệu về nơi gọi hàm. return total: Trả kết quả về nơi gọi hàm, có thể tiếp tục tính toán hoặc lưu vào biến.
#6. Thêm return, truyền tham số đúng thứ tự

def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

order_total = calculate_final_price(100000, 0.1, 15000)
final_payment = order_total + 5000
print("Khách hàng cần thanh toán:", final_payment)