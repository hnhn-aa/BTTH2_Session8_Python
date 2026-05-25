# Khởi tạo dữ liệu mẫu ban đầu cho sản phẩm Shopee
shop_name = ""
product_name = ""
product_description = ""
category = ""
search_keywords_list = []

choice = ""
while choice != "5":
    choice = input('''\n
        =======================================================
        |          HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE  |
        =======================================================
        |  1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê   |
        |  2. Chuẩn hóa tên Shop                              |
        |  3. Kiểm tra mã giảm giá hợp lệ                     |
        |  4. Tìm kiếm và thay thế từ khóa trong mô tả        |
        |  5. Thoát chương trình                              |
        =======================================================
        => Mời bạn chọn chức năng (1-5): ''').strip()

    match choice:
        case "1":
            raw_shop_name = input("Nhập tên shop: ")
            raw_product_name = input("Nhập tên sản phẩm: ")
            raw_description = input("Nhập mô tả sản phẩm: ")
            raw_category = input("Nhập danh mục sản phẩm: ")
            raw_keywords = input("Nhập danh sách từ khóa tìm kiếm (cách nhau bởi dấu phẩy): ")

            if raw_shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue

            if raw_description.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            shop_name = raw_shop_name.strip()
            product_description = raw_description.strip()
            
            product_name = " ".join([word.capitalize() for word in raw_product_name.strip().split()])
            
            category = raw_category.strip().lower()
            
            search_keywords_list = []
            if raw_keywords.strip() != "":
                raw_list = raw_keywords.split(",")
                for k in raw_list:
                    if k.strip() != "":
                        search_keywords_list.append(k.strip())

            print(f"\n- Tên shop sau khi loại bỏ khoảng trắng đầu và cuối: {shop_name}")
            print(f"- Tên sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ: {product_name}")
            print(f"- Mô tả sản phẩm sau khi loại bỏ khoảng trắng đầu và cuối: {product_description}")
            print(f"- Độ dài mô tả sản phẩm: {len(product_description)}")
            print(f"- Danh mục sản phẩm sau khi chuẩn hóa khoảng trắng, chuyển thành chữ thường: {category}")
            print(f"- Danh sách từ khóa sau khi chuẩn hóa khoảng trắng: {search_keywords_list}")
            print(f"- Số lượng từ khóa tìm kiếm: {len(search_keywords_list)}")
            print(f"- Mô tả sản phẩm được chuyển toàn bộ sang chữ thường: {product_description.lower()}")
            print(f"- Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa: {product_description.upper()}")

        case "2":
            if shop_name == "":
                print("Vui lòng chạy chức năng 1 để nhập thông tin sản phẩm trước.")
                continue

            print(f"Tên shop ban đầu: \"{shop_name}\"")
            
            normalized_shop = shop_name.lower()
            
            normalized_shop = "-".join(normalized_shop.split())
            
            if len(normalized_shop) < 5 or normalized_shop[0:5] != "shop-":
                normalized_shop = "shop-" + normalized_shop
                
            print(f"Tên shop sau khi được chuẩn hóa: \"{normalized_shop}\"")

        case "3":
            voucher_code = input("Nhập một mã giảm giá để kiểm tra: ").strip()

            if voucher_code == "":
                print("Mã giảm giá không hợp lệ (Không được rỗng)")
                continue
            if " " in voucher_code:
                print("Mã giảm giá không hợp lệ (Không được chứa khoảng trắng)")
                continue
            if len(voucher_code) < 6 or len(voucher_code) > 12:
                print("Mã giảm giá không hợp lệ (Độ dài phải từ 6 đến 12 ký tự)")
                continue
            if voucher_code != voucher_code.upper():
                print("Mã giảm giá không hợp lệ (Phải viết hoa toàn bộ)")
                continue
            if voucher_code[0:4] != "SALE":
                print("Mã giảm giá không hợp lệ (Phải bắt đầu bằng chuỗi SALE)")
                continue
            if not voucher_code.isalnum():
                print("Mã giảm giá không hợp lệ (Chỉ chứa chữ cái và chữ số)")
                continue

            print("Mã giảm giá hợp lệ")

        case "4":
            if product_description == "":
                print("Vui lòng chạy chức năng 1 để nhập mô tả sản phẩm trước.")
                continue

            search_word = input("Từ khóa cần tìm: ")
            replace_word = input("Từ khóa thay thế: ")

            if search_word in product_description:
                count_appear = product_description.count(search_word)
                product_description = product_description.replace(search_word, replace_word)
                
                print(f"-> Hiển thị mô tả mới sau khi thay thế: {product_description}")
                print(f"-> Hiển thị số lần từ khóa cần tìm xuất hiện trong mô tả: {count_appear}")
            else:
                print("Không tìm thấy từ khóa cần tìm, hiển thị thông báo phù hợp.")
        case "5":
            print("Thoát chương trình")
        case _:
            print("Lựa chọn không hợp lệ và yêu cầu nhập lại.")