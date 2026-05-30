students = [
    {
        "id": "SV001",
        "ten": "Nguyen Van A",
        "diem_toan": 8.5,
        "diem_ly": 7.0,
        "diem_hoa": 9.0,
        "diem_tb": 8.17,
        "xep_loai": "Gioi"
    }
]

while True:
    print("\n========== QUẢN LÝ SINH VIÊN ==========")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm mới sinh viên")
    print("3. Cập nhật thông tin sinh viên")
    print("4. Xoá sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Sắp xếp danh sách sinh viên")
    print("7. Thống kê điểm TB")
    print("8. Liệt kê sinh viên có điểm TB cao nhất / thấp nhất")
    print("9. Phân loại học lực sinh viên")
    print("10. Thoát")

    choice = input("Nhập lựa chọn: ")

    match choice:
        case "1":

            if len(students) == 0:
                print("Danh sách rỗng")
            else:

                print("\n{:<10}{:<20}{:<8}{:<8}{:<8}{:<8}{:<15}".format(
                    "Ma SV",
                    "Ten",
                    "Toan",
                    "Ly",
                    "Hoa",
                    "DTB",
                    "Xep Loai"
                ))

                for sv in students:
                    print("{:<10}{:<20}{:<8}{:<8}{:<8}{:<8}{:<15}".format(
                        sv["id"],
                        sv["ten"],
                        sv["diem_toan"],
                        sv["diem_ly"],
                        sv["diem_hoa"],
                        sv["diem_tb"],
                        sv["xep_loai"]
                    ))

        case "2":

            ma = input("Nhập mã sinh viên: ")

            ton_tai = False

            for sv in students:
                if sv["id"] == ma:
                    ton_tai = True
                    break

            if ton_tai:
                print("Mã sinh viên đã tồn tại")

            else:
                ten = input("Nhập tên sinh viên: ")
                diem_toan = float(input("Nhập điểm Toán: "))
                diem_ly = float(input("Nhập điểm Lý: "))
                diem_hoa = float(input("Nhập điểm Hóa: "))

                if diem_toan < 0 or diem_toan > 10:
                    print("Điểm Toán không hợp lệ!")

                elif diem_ly < 0 or diem_ly > 10:
                    print("Điểm Lý không hợp lệ!")

                elif diem_hoa < 0 or diem_hoa > 10:
                    print("Điểm Hóa không hợp lệ!")

                else:

                    diem_tb = round(
                        (diem_toan + diem_ly + diem_hoa) / 3,
                        2
                    )

                    if diem_tb < 5:
                        xep_loai = "Yếu"
                    elif diem_tb < 7:
                        xep_loai = "Trung Bình"
                    elif diem_tb < 8:
                        xep_loai = "Khá"
                    else:
                        xep_loai = "Giỏi"

                    students.append({
                        "id": ma,
                        "ten": ten,
                        "diem_toan": diem_toan,
                        "diem_ly": diem_ly,
                        "diem_hoa": diem_hoa,
                        "diem_tb": diem_tb,
                        "xep_loai": xep_loai
                    })

                    print("Them sinh vien thanh cong!")

        case "3":

            ma = input("Nhập mã sinh viên cần sửa: ")

            found = False

            for sv in students:

                if sv["id"] == ma:

                    found = True

                    sv["diem_toan"] = float(input("Nhập điểm Toán mới: "))
                    sv["diem_ly"] = float(input("Nhập điểm Lý mới: "))
                    sv["diem_hoa"] = float(input("Nhập điểm Hóa mới: "))

                    sv["diem_tb"] = round(
                        (
                            sv["diem_toan"]
                            + sv["diem_ly"]
                            + sv["diem_hoa"]
                        ) / 3,
                        2
                    )

                    if sv["diem_tb"] < 5:
                        sv["xep_loai"] = "Yếu"
                    elif sv["diem_tb"] < 7:
                        sv["xep_loai"] = "Trung Bình"
                    elif sv["diem_tb"] < 8:
                        sv["xep_loai"] = "Khá"
                    else:
                        sv["xep_loai"] = "Giỏi"

                    print("Cập nhật thành công!")
                    break

            if found == False:
                print("Không tìm thấy sinh viên!")

        case "4":

            ma = input("Nhập mã sinh viên cần xóa: ")

            found = False

            for sv in students:

                if sv["id"] == ma:

                    found = True

                    xac_nhan = input("Bạn có chắc muốn xóa? (y/n): ")

                    if xac_nhan == "y":
                        students.remove(sv)
                        print("Da xoa sinh vien!")

                    break

            if found == False:
                print("Không tìm thấy sinh viên!")

        case "5":
            print("Tìm theo mã")

            ma = input("Nhập mã sinh viên: ")

            found = False

            for sv in students:
                if sv["id"] == ma:
                        print(sv)
                        found = True

                if found == False:
                    print("Không tìm thấy!")


        case "6":

            print("Sắp xếp điểm TB giảm dần")

            n = len(students)

            for i in range(n):
                for j in range(i + 1, n):
                        
                    if students[i]["diem_tb"] < students[j]["diem_tb"]:
                            temp = students[i]
                            students[i] = students[j]
                            students[j] = temp

                print("Đã sắp xếp điểm TB giảm dần!")


        case "7":
            if len(students) == 0:
                print("Danh sách rỗng")
            else:
                tong = 0

                for sv in students:
                    tong += sv["diem_tb"]

                diem_tb_lop = round(
                    tong / len(students),
                    2
                )

                print("Tổng số sinh viên:", len(students))
                print("Điểm trung bình của lớp: ", diem_tb_lop)

        case "8":
            if len(students) == 0:
                print("Danh sách rỗng!")

            else:
                max_sv = students[0]
                min_sv = students[0]

                for sv in students:
                    if sv["diem_tb"] > max_sv["diem_tb"]:
                        max_sv = sv
                    if sv["diem_tb"] < min_sv["diem_tb"]:
                        min_sv = sv

                print("\nSinh viên điểm cao nhất:")
                print(max_sv)

                print("\nSinh viên điểm thấp nhất:")
                print(min_sv)

        case "9":
            gioi = 0
            kha = 0
            trung_binh = 0
            yeu = 0

            for sv in students:

                if sv["diem_tb"] < 5:
                    yeu += 1

                elif sv["diem_tb"] < 7:
                    trung_binh += 1

                elif sv["diem_tb"] < 8:
                    kha += 1

                else:
                    gioi += 1

            print("Giỏi:", gioi)
            print("Khá:", kha)
            print("Trung Bình:", trung_binh)
            print("Yếu:", yeu)

        case "10":
            print("Thoát")
            break

        case _:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại")