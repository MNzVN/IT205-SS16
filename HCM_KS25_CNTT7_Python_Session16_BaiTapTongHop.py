blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def find_blood_index(blood_id):
    for i in range(len(blood_inventory)):
        if blood_inventory[i].startswith(blood_id + "-"):
            return i
    return -1


def display_inventory():
    if len(blood_inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print("--- DANH SÁCH KHO MÁU ---")
    print("Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("-" * 62)

    total_volume = 0

    for i in range(len(blood_inventory)):
        data = blood_inventory[i].split("-")

        if len(data) == 6:
            blood_id = data[0]
            donor = data[1]
            blood_group = data[2] + "-"
            volume = data[4]
            expiry = data[5]
        else:
            blood_id = data[0]
            donor = data[1]
            blood_group = data[2]
            volume = data[3]
            expiry = data[4]

        total_volume += int(volume)

        print(
            f"{blood_id:<7} | "
            f"{donor:<18} | "
            f"{blood_group:<9} | "
            f"{volume} ml".ljust(10) + " | "
            f"{expiry}"
        )

    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag():
    print("--- NHẬP TÚI MÁU MỚI ---")

    blood_id = input("Nhập mã túi máu mới: ").strip().upper()

    if len(blood_id) == 0:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    if find_blood_index(blood_id) != -1:
        print(f"Lỗi: Mã túi máu {blood_id} đã tồn tại! Vui lòng nhập mã khác.")
        return

    donor = input("Nhập tên người hiến: ").strip().title()

    if len(donor) == 0:
        print("Lỗi: Tên người hiến không được để trống!")
        return

    blood_group = input("Nhập nhóm máu: ").strip().upper()

    volume = input("Nhập thể tích (ml): ").strip()

    if not volume.isdigit() or int(volume) <= 0:
        print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    new_bag = "-".join(
        [blood_id, donor, blood_group, volume, expiry]
    )

    blood_inventory.append(new_bag)

    print(f"\nThành công: Đã nhập túi máu {blood_id} vào kho!")
    print(new_bag)


def update_expiry():
    print("--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    blood_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()

    if len(blood_id) == 0:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_index(blood_id)

    if index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {blood_id} trong kho!")
        return

    new_expiry = input("Nhập ngày hết hạn mới: ").strip()

    temp = blood_inventory[index].split("-")

    temp[-1] = new_expiry

    blood_inventory[index] = "-".join(temp)

    print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {blood_id}!")


def remove_blood_bag():
    print("--- XUẤT / HỦY TÚI MÁU ---")

    blood_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

    if len(blood_id) == 0:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_index(blood_id)

    if index == -1:
        print(f"Lỗi: Không tìm thấy túi máu {blood_id} trong kho!")
        return

    blood_inventory.pop(index)

    print(f"Thành công: Đã xuất túi máu {blood_id} khỏi kho!")


while True:
    title = " HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ".center(50, "=")

    choice = input(f"""
{title}
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình
{"=" * len(title)}
Chọn chức năng (1-5): """)

    match choice:
        case "1":
            display_inventory()

        case "2":
            add_blood_bag()

        case "3":
            update_expiry()

        case "4":
            remove_blood_bag()

        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")