description_product = ""

while True:
    print("\n========== MENU ==========")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5")
        continue

    choice = int(choice)
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5")
        continue
    if choice == 1:
        print("\n---nhập thông tin sản phẩm---")

        shop_name = input("Nhập tên shop: ")
        product_name = input("Nhập tên sản phẩm: ")
        description_product = input("Nhập mô tả sản phẩm: ")
        category = input("Nhập danh mục sản phẩm: ")
        keywords = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ")

        if shop_name.strip() == "":
            print("Tên shop không được bỏ trống")
            continue

        if description_product.strip() == "":
            print("Mô tả sản phẩm không được rỗng")
            continue
        shop_name_clean = shop_name.strip()
        product_name_clean = product_name.strip().title()
        description_clean = description_product.strip()
        category_clean = " ".join(category.strip().split()).lower()
        keyword_list = [keyword.strip() for keyword in keywords.split(
            ",") if keyword.strip() != ""]

        print("\n===== BÁO CÁO THỐNG KÊ =====")
        print("Tên shop:", shop_name_clean)
        print("Tên sản phẩm:", product_name_clean)
        print("Mô tả sản phẩm:", description_clean)
        print("Độ dài mô tả sản phẩm:", len(description_clean))
        print("Danh mục sản phẩm:", category_clean)
        print("Danh sách từ khóa:", keyword_list)
        print("Số lượng từ khóa:", len(keyword_list))
        print("Mô tả viết thường:")
        print(description_clean.lower())

        print("Mô tả viết hoa:")
        print(description_clean.upper())
    elif choice == 2:
        print("\n--- CHUẨN HÓA TÊN SHOP ---")

        shop_name = input("Nhập tên shop: ")

        if shop_name.strip() == "":
            print("Tên shop không được bỏ trống")
            continue

        original_name = shop_name

        normalized_name = shop_name.strip().lower()

        normalized_name = "-".join(normalized_name.split())

        if not normalized_name.startswith("shop-"):
            normalized_name = "shop-" + normalized_name

        print("Tên shop ban đầu:", original_name)
        print("Tên shop sau chuẩn hóa:", normalized_name)
    elif choice == 3:
        print("\n--- kiểm tra mã giảm giá ---")

        discount_code = input("Nhập mã giảm giá: ").strip()
        discount_list = ''
        if discount_code == "":
            print("Mã giảm giá không được rỗng")

        elif " " in discount_code:
            print("Mã giảm giá không được chứa khoảng trắng")

        elif len(discount_code) < 6 or len(discount_code) > 12:
            print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")

        elif not discount_code.isupper():
            print("Mã giảm giá phải viết hoa toàn bộ")

        elif not discount_code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

        elif not discount_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")

        else:
            print("Mã giảm giá hợp lệ")
            discount_list += ' - '
            discount_list += discount_code
            print("Danh sách mã giảm giá hiện tại:")
            print(discount_list)
    elif choice == 4:
        print("\n--- tìm kiếm và thay thế từ khóa ---")

        if description_product.strip() == "":
            print("Chưa có mô tả sản phẩm để xử lý")
            continue

        find_keyword = input("Nhập từ khóa cần tìm: ").strip()
        replace_keyword = input("Nhập từ khóa thay thế: ").strip()
        count_keyword = description_product.count(find_keyword)

        if count_keyword > 0:
            new_description = description_product.replace(
                find_keyword,
                replace_keyword
            )
            print("Số lần xuất hiện của từ khóa:", count_keyword)
            print("Mô tả sau khi thay thế:")
            print(new_description)

        else:
            print("Không tìm thấy từ khóa trong mô tả sản phẩm")
    elif choice == 5:
        print("Thoát chương trình")
        break
