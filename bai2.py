express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
express_orders.append("GE104")
# Trạng thái mảng: ["GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"]
express_orders.insert(0, "GE100-FAST")
# Trạng thái mảng: ["GE100-FAST", "GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"]
#  Cập nhật lại mã đơn hàng bị nhập sai 
# Do có phần tử chèn vào đầu, "GE102-WRONG" hiện tại dịch chuyển xuống vị trí Index 2
express_orders[2] = "GE102-UPDATED"
# Trạng thái mảng: ["GE100-FAST", "GE101", "GE102-UPDATED", "GE103-CANCEL", "GE104"]
express_orders.remove("GE103-CANCEL")
# Trạng thái mảng: ["GE100-FAST", "GE101", "GE102-UPDATED", "GE104"]
# Lấy đơn hàng đầu tiên (Index 0) ra khỏi danh sách để bàn giao giao đi
current_order = express_orders.pop(0)
# Trạng thái mảng còn lại: ["GE101", "GE102-UPDATED", "GE104"]
print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)
