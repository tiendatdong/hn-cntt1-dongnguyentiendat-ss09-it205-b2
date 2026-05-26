"""
Lỗi sai trong code cũ
Sửa sai vị trí đơn hàng  
Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" nằm ở index 2,
nhưng code lại sửa phần tử ở index 1 → làm "GE101" bị đổi thành "GE102-UPDATED".
Xóa sai đơn hàng  
Code dùng pop(3) để xóa, thực chất lại xóa phần tử ở vị trí 3 (lúc đó là "GE103-CANCEL"),
nhưng cách này phụ thuộc vào index, dễ sai khi danh sách thay đổi. Yêu cầu là phải xóa theo giá trị "GE103-CANCEL".

Lấy sai đơn hàng để giao  
Code dùng pop() (không truyền index) nên mặc định lấy phần tử cuối cùng "GE104".
Yêu cầu là phải lấy phần tử đầu tiên "GE100-FAST" bằng pop(0).
"""
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
express_orders.append("GE104")
express_orders.insert(0, "GE100-FAST")
express_orders[2] = "GE102-UPDATED"
express_orders.remove("GE103-CANCEL")
current_order = express_orders.pop(0)
print(f"đơn hàng gần nhất là: {current_order}")
