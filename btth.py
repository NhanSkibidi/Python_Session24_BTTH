class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

def display_menu():
    print("===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
    print("1. Xem danh sách đồ uống")
    print("2. Thêm đồ uống mới")
    print("3. Cập nhật trạng thái kinh doanh")
    print("4. Thoát chương trình")
    print("===================================================")

def appear_menu():
    print("--- DANH SÁCH ĐỒ UỐNG ---")
    print("Mã món | Tên món          | Giá bán | Trạng thái")
    if len(menu) == 0:
        print("Danh sách rỗng")
    else:
        for index, item in enumerate(menu, 1):
            status = "Đang bán" if item.is_available else "Ngừng bán"
            print(f"{index}. {item.code} | {item.name} | {item.price} | {status}")

def add_menu(product_list):
    code = input("Nhập mã món: ").strip().upper()
    if not code:
        print("Mã món không được để trống")
        return
    for item in product_list:
        if code == item.code:
            print("Mã món đã tồn tại trong hệ thống!")
            return
    name = input("Nhập tên món: ").strip()
    if not name:
        print("Tên món không được để trống")
        return
    try:
        price = int(input("Nhập giá bán: "))
        if price <= 0:
            print("Giá bán không hợp lệ!")
            return
    except ValueError:
        print("Giá bán không hợp lệ!")
        return
    new_drink = Drink(code, name, price)
    product_list.append(new_drink)
    print(f"Thành công: Đã thêm món {name} vào thực đơn!")

def update_business_status(product_list):
    code = input("Nhập mã món cần cập nhật: ").strip().upper()
    found_item = None
    for item in product_list:
        if item.code == code:
            found_item = item
            break
    if found_item:
        found_item.toggle_available()
        status = "Đang bán" if found_item.is_available else "Ngừng bán"
        print(f"Đã cập nhật trạng thái món {found_item.code}.")
        print(f"Trạng thái hiện tại: {status}")
    else:
        print("Không tìm thấy món có mã này!")


while True:
    display_menu()
    try:
        choice = int(input("Chọn chức năng (1-4): "))
    except ValueError:
        print("Chức năng không hợp lệ")
        continue

    match choice:
        case 1:
            appear_menu()
        case 2:
            add_menu(menu)
        case 3:
            update_business_status(menu)
        case 4:
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break
        case _:
            print("Chức năng không hợp lệ")
