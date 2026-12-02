def show_orders_money(orders):
	print("Danh sách đơn hàng:")
	total_money = 0
	for order in orders:
		print (f"Mã đơn: {order["order_id"]}, Khách hàng: {order["customer_name"]}, Địa chỉ: {order["address"]}, Tiền thu hộ: {order["money"]}")
		total_money += order["money"]
	print("Tổng tiền: ",total_money)
	

def add_order(order, orders):
	if order and orders:
		orders.append(order)
	print(f"Đơn có mã: {order["order_id"]}, đã được thêm vào danh sách")
	print(f"Hiện có: {len(orders)} đơn")
	print("Danh sách đơn hàng sau khi thêm:")   
	

SAMPLE_ORDERS = [
        {"order_id": "GH1001", "customer_name": "Nguyễn Văn An", "address": "Cầu Giấy", "money": 350000},
        {"order_id": "GH1002", "customer_name": "Trần Thị Bình", "address": "Đống Đa", "money": 0},
        {"order_id": "GH1003", "customer_name": "Lê Minh Châu", "address": "Hà Đông", "money": 1250000},
        {"order_id": "GH1004", "customer_name": "Phạm Thu Dung", "address": "Cầu Giấy", "money": 89000},
        {"order_id": "GH1005", "customer_name": "Hoàng Văn Em", "address": "Thanh Xuân", "money": 460000},
    ]
show_orders_money(SAMPLE_ORDERS)

order_id = input("Nhập mã đơn hàng: ").strip().upper()
customer_name = input("Nhập tên khách hàng: ").strip()
address = input("Nhập địa chỉ: ").strip()
money = int(input("Nhập tiền thu hộ: ").strip())

new_order = {"order_id": order_id, "customer_name": customer_name, "address": address, "money": money}
add_order(new_order, SAMPLE_ORDERS)
print("Danh sách đơn hàng sau khi thêm:")
show_orders_money(SAMPLE_ORDERS)
