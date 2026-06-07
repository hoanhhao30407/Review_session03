products = [
   {"name": "Laptop", "price": 15000000},
   {"name": "Mouse", "price": 200000},
   {"name": "Keyboard", "price": 500000}
]

name = input("Nhập tên sản phẩm: ")
found = False
for p in products:
    if p["name"].lower() == name.lower():
        print("Giá:", p["price"])
        found = True
        break

if not found:
    print("Không tìm thấy")

