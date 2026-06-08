delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
delivery_orders.append("GE004")
delivery_orders.insert(0, "GE000")
# Sửa mã đơn hàng GE002 (lúc này đã bị đẩy xuống index 2)
delivery_orders[2] = "GE002-UPDATED"
# Trạng thái hiện tại: ["GE000", "GE001", "GE002-UPDATED", "GE003-CANCEL", "GE004"]
delivery_orders.remove("GE003-CANCEL")
# Xóa đơn hàng bị khách hủy theo đúng giá trị chuỗi
transferred_order = delivery_orders.pop()
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)