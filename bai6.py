inventory = [
    {"id": 1, "name": "Laptop", "quantity": 5},
    {"id": 2, "name": "Mouse", "quantity": 20},
    {"id": 3, "name": "Keyboard", "quantity": 10}
]

while True:
    print("\n=== MENU QUẢN LÝ KHO HÀNG ===")
    print("1. Xem danh sách kho hàng")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm")
    print("5. Thoát")
    
    choice = input("Chọn chức năng (1-5): ")
    
    match choice:
        case "1":
            print("\n=== Danh sách kho hàng ===")
            for i in range(len(inventory)):
                print("ID: " + str(inventory[i]["id"]) + 
                      ", Sản phẩm: " + inventory[i]["name"] + 
                      ", Số lượng: " + str(inventory[i]["quantity"]))
        
        case "2":
            print("\n--- Thêm sản phẩm mới ---")
            product_name = input("Nhập tên sản phẩm: ")
            product_quantity = int(input("Nhập số lượng: "))
            product_id = len(inventory) + 1
            inventory.append({"id": product_id, "name": product_name, "quantity": product_quantity})
            print("Thêm thành công!")
        
        case "3":
            print("\n--- Cập nhật số lượng ---")
            update_id = int(input("Nhập ID sản phẩm cần cập nhật: "))
            new_quantity = int(input("Nhập số lượng mới: "))
            found = False
            for i in range(len(inventory)):
                if inventory[i]["id"] == update_id:
                    inventory[i]["quantity"] = new_quantity
                    print("Cập nhật thành công!")
                    found = True
            if not found:
                print("Không tìm thấy sản phẩm với ID này")
        
        case "4":
            print("\n--- Xóa sản phẩm ---")
            delete_id = int(input("Nhập ID sản phẩm cần xóa: "))
            found = False
            for i in range(len(inventory)):
                if inventory[i]["id"] == delete_id:
                    inventory.pop(i)
                    print("Xóa thành công!")
                    found = True
                    break
            if not found:
                print("Không tìm thấy sản phẩm với ID này")
        
        case "5":
            print("Thoát chương trình")
            break
        
        case _:
            print("Lựa chọn không hợp lệ")
