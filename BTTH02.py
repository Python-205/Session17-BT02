import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000"
]


def tach_san_pham(san_pham):
    try:
        du_lieu = san_pham.split("-")

        ma_sp = du_lieu[0]
        ten_sp = du_lieu[1]
        gia_sp = du_lieu[2]
        rating = du_lieu[3]

        if not gia_sp.isdigit():
            raise ValueError

        return {
            "ma_sp": ma_sp,
            "ten_sp": ten_sp,
            "gia_sp": int(gia_sp),
            "rating": float(rating)
        }

    except IndexError:
        ma_loi = san_pham.split("-")[0]
        print(f"Bỏ qua sản phẩm [{ma_loi}] do sai cấu trúc dữ liệu")
        return None

    except ValueError:
        ma_loi = san_pham.split("-")[0]
        print(f"Dữ liệu giá không hợp lệ ở sản phẩm [{ma_loi}]")
        return None


def hien_thi_tem_nhan():
    print("\n--- DANH SÁCH TEM NHÃN ---")

    for san_pham in product_list:
        du_lieu = tach_san_pham(san_pham)

        if du_lieu is None:
            continue

        gia_format = f"{du_lieu['gia_sp']:,}"

        template = (
            "Mã: {ma_sp:<10}"
            "| Tên: {ten_sp:<22}"
            "| Giá: {gia}"
            " VND | Rating: {rating}*"
        )

        thong_tin = {
            "ma_sp": du_lieu["ma_sp"],
            "ten_sp": du_lieu["ten_sp"],
            "gia": gia_format,
            "rating": du_lieu["rating"]
        }

        print(template.format_map(thong_tin))


def lay_key_sap_xep(san_pham):
    du_lieu = tach_san_pham(san_pham)

    if du_lieu is None:
        return (9999, 999999999)

    rating = du_lieu["rating"]
    gia = du_lieu["gia_sp"]

    return (-rating, gia)


def sap_xep_san_pham():
    print("\n--- SẮP XẾP SẢN PHẨM ---")

    product_list.sort(key=lay_key_sap_xep)

    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for index, san_pham in enumerate(product_list, start=1):
        print(f"{index}. {san_pham}")


def tinh_tong_gia_tri():
    print("\n--- TỔNG GIÁ TRỊ KHO ---")

    danh_sach_gia = []

    for san_pham in product_list:
        du_lieu = tach_san_pham(san_pham)

        if du_lieu is not None:
            danh_sach_gia.append(du_lieu["gia_sp"])

    tong_tien = functools.reduce(
        lambda tong, gia: tong + gia,
        danh_sach_gia,
        0
    )

    print(f"Tổng giá trị các mặt hàng hiện tại là: {tong_tien:,} VND")


def hien_thi_menu():
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm")
        print("2. Sắp xếp sản phẩm thông minh")
        print("3. Tính tổng giá trị kho hàng")
        print("4. Đóng hệ thống")
        print("================================================")

        lua_chon = input("Chọn chức năng (1-4): ")

        if lua_chon == "1":
            hien_thi_tem_nhan()

        elif lua_chon == "2":
            sap_xep_san_pham()

        elif lua_chon == "3":
            tinh_tong_gia_tri()

        elif lua_chon == "4":
            print("Đóng hệ thống thành công!")
            break

        else:
            print("Lựa chọn không hợp lệ")


hien_thi_menu()