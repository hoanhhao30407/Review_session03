cart = [
   {"name": "Sách", "price": 50000, "quantity": 2},
   {"name": "Bút", "price": 5000, "quantity": 10},
   {"name": "Vở", "price": 12000, "quantity": 5}
]

total_cart = 0
for item in cart:
    total_item = item["price"] * item["quantity"]
    print(item["name"], ":", total_item)
    total_cart += total_item

print("Tổng tiền giỏ hàng:", total_cart)
