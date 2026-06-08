products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]

def show_products(products_list):
    print("\n=== DANH SÁCH SẢN PHẨM HIỆN CÓ ===")
    if not products_list:
        print("Cửa hàng hiện chưa có sản phẩm nào!")
        return
    print(f"{'ID':<10} | {'Tên sản phẩm':<25} | {'Giá bán':<20}")
    print("-" * 50)
    for i in products_list:
        print(f"{i['id']:<10} | {i['name']:<25} | {i['price']:<20}")
        
def add_product(products_list):    
    print("\n=== THÊM SẢN PHẨM ===")
    while True:
        id_product = input("Vui lòng nhập mã sản phẩm: ").strip()
        if not id_product:
            print("Mã sản phẩm không được để trống")
            continue
        same = False
        for i in products_list:
            if i['id'].upper() == id_product.upper():
                same = True
                break
        if same:
            print("Mã sản phẩm đã tồn tại trong hệ thống. Vui lòng nhập mã khác")
            continue
        break
    while True:
        product_name = input("Vui lòng nhập tên sản phẩm: ").strip()
        if not product_name:
            print("Tên sản phẩm không được để trống!")
            continue
        break
    while True:
        try:
            product_price = int(input("Vui lòng nhập giá sản phẩm: "))
        except ValueError:
            print("Giá bán phải là số nguyên")
            continue
        if product_price <= 0:
            print("Giá bán phải lớn hơn 0")
            continue
        break
    new_product = {
        'id' : id_product,
        'name' : product_name,
        'price' : product_price
    }
    products_list.append(new_product)
    print("Thêm sản phẩm thành công")
    
def update_price(products_list):    
    print("\n=== CẬP NHẬT GIÁ SẢN PHẨM ===")
    
    if not products_list:
        print("Cửa hàng hiện chưa có sản phẩm nào!")
        return
    while True:
        product_id = input("Vui lòng nhập mã sản phẩm muốn cập nhật: ").strip()

        if not product_id:
            print("Mã sản phẩm không được để trống!")
            continue

        found = None

        for product in products_list:
            if product['id'].upper() == product_id.upper():
                found = product
                break

        if not found:
            print(f"Không tìm thấy sản phẩm có mã [{product_id}]")
            continue
        break
    print(f"Cập nhật giá cho sản phẩm {found['name']} - {found['id']}")

    while True:
        try:
            product_price = int(input(f"Vui lòng nhập giá mới cho sản phẩm {found['name']}: "))
        except ValueError:
            print("Giá bán phải là số nguyên")
            continue

        if product_price <= 0:
            print("Giá bán phải lớn hơn 0")
            continue

        break
    found['price'] = product_price
    print("Cập nhật giá thành công!")
    
while True:
    print("\n=========================")
    print("QUẢN LÝ CỬA HÀNG - MINI STORE")
    print("=========================")
    print("1. Xem danh sách sản phẩm hiện có")
    print("2. Thêm mới một sản phẩm")
    print("3. Cập nhật giá sản phẩm theo ID")
    print("4. Thoát chương trình")
    
    choice = input("Mời chọn chức năng(1-4): ")
    
    if choice == "1":
        show_products(products)
    elif choice == "2":
        add_product(products)
    elif choice == "3":
        update_price(products)
    elif choice == "4":
        print("Thoát chương trình...")
        break
    else:
        print("Lựa chọn không hợp lệ!")
        