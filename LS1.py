# Sau khi chạy dòng lệnh thì delivery_orders sẽ tăng số lượng phần tử và mã đơn hàng GE000 sẽ được chèn ở đầu danh sách 

# Sửa sai đơn hàng cần cập nhật vì trước đó đã chèn phần tử vào vị index = 0 và các vị trí khác tăng lên 1 nên dòng code đang cập nhật đơn hàng GE001

# Phương thức remove() xóa phần tử theo giá trị

# Muốn xóa GE003-CANCEL thì câu lệnh là: delivery_orders.remove(GE003-CANCEL)

# Phương thức pop() có tác dụng xóa phần tử theo index và trả về giá trị vừa xóa

# Vì biến transferred_order chưa được khai báo

# Muốn lưu lại đơn hàng vừa lấy ra bằng pop(), cần viết lệnh: transferred_order = delivery_orders.pop()

# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
delivery_orders.remove('GE003-CANCEL')

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)