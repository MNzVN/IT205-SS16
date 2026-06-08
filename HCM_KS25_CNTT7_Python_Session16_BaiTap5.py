er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]


def find_patient_index(patients, er_id):
    er_id = er_id.strip().upper()

    for index, patient in enumerate(patients):
        if patient.startswith(er_id + "|"):
            return index

    return -1


def display_dashboard(patients):
    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    print("\n--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------------")

    for index, patient in enumerate(patients, start=1):
        er_id, name, hr, temp = patient.split("|")

        print(
            f"{index}. [{er_id}] {name:<18} | "
            f"Nhịp tim: {hr[3:]} bpm | "
            f"Nhiệt độ: {temp[5:]} °C"
        )

    print("-----------------------------------------------------------------")


def input_hr():
    while True:
        hr = input("Nhập nhịp tim HR: ").strip()

        if not hr.isdigit():
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            continue

        hr = int(hr)

        if hr <= 0:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            continue

        return hr


def input_temp():
    while True:
        temp = input("Nhập nhiệt độ TEMP: ").strip()

        try:
            temp = float(temp)

            if temp < 36.5:
                print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
                continue

            return temp

        except:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")


def admit_patient(patients):
    print("\n--- TIẾP NHẬN CA CẤP CỨU MỚI ---")

    er_id = input("Nhập mã ER: ").strip().upper()

    if len(er_id) == 0:
        print("Mã ER không được để trống!")
        return

    if find_patient_index(patients, er_id) != -1:
        print("\nMã ca cấp cứu đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().title()

    if len(name) == 0:
        print("\nTên bệnh nhân không được để trống!")
        return

    hr = input_hr()
    temp = input_temp()

    new_patient = f"{er_id}|{name}|HR:{hr}|TEMP:{temp}"

    patients.append(new_patient)

    print("\nTiếp nhận ca cấp cứu mới thành công!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu là:")
    print(new_patient)


def update_vitals(patients):
    print("\n--- CẬP NHẬT LẠI SINH HIỆU ---")

    er_id = input(
        "Nhập mã ER cần cập nhật: "
    ).strip().upper()

    index = find_patient_index(patients, er_id)

    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    parts = patients[index].split("|")

    print(f"Tìm thấy bệnh nhân: {parts[1]}")
    print(f"Sinh hiệu hiện tại: {parts[2]} | {parts[3]}")

    print("Bạn muốn cập nhật:")
    print("1. Nhịp tim HR")
    print("2. Nhiệt độ TEMP")

    choice = input("Chọn loại sinh hiệu: ").strip()

    if choice == "1":
        while True:
            new_hr = input("Nhập nhịp tim mới: ").strip()

            if not new_hr.isdigit():
                print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
                return

            new_hr = int(new_hr)

            if new_hr <= 0:
                print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
                return

            parts[2] = f"HR:{new_hr}"
            patients[index] = "|".join(parts)

            print("\nCập nhật nhịp tim thành công!")
            break

    elif choice == "2":
        try:
            new_temp = float(input("Nhập nhiệt độ mới: ").strip())

            if new_temp < 36.5:
                print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
                return

            parts[3] = f"TEMP:{new_temp}"
            patients[index] = "|".join(parts)

            print("\nCập nhật nhiệt độ thành công!")

        except:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")

    else:
        print("\nLựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")


def trigger_red_alert(patients):
    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    critical_count = 0

    print("\n!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")

    for patient in patients:
        er_id, name, hr, temp = patient.split("|")

        hr_value = int(hr.split(":")[1])
        temp_value = float(temp.split(":")[1])

        if hr_value > 100 or temp_value >= 39.0:
            critical_count += 1

            print(
                f"{critical_count}. [{er_id}] {name} | "
                f"HR: {hr_value} bpm | "
                f"TEMP: {temp_value} °C | "
                f"CẦN XỬ LÝ KHẨN CẤP"
            )

    if critical_count == 0:
        print("\n--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
    else:
        print("-----------------------------------------------------")
        print(f"Tổng số ca nguy kịch: {critical_count}")


def discharge_patient(patients):
    print("\n--- XUẤT VIỆN / CHUYỂN KHOA ---")

    er_id = input(
        "Nhập mã ER cần xóa khỏi hệ thống: "
    ).strip().upper()

    if len(er_id) == 0:
        print("Mã ER không được để trống!")
        return

    index = find_patient_index(patients, er_id)

    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    patient_name = patients[index].split("|")[1]

    patients.pop(index)

    print(
        f"Đã chuyển khoa thành công cho bệnh nhân {patient_name}!"
    )


def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
        print("1. Bảng theo dõi bệnh nhân")
        print("2. Tiếp nhận ca cấp cứu mới")
        print("3. Cập nhật lại sinh hiệu")
        print("4. BÁO ĐỘNG ĐỎ - Lọc bệnh nhân nguy kịch")
        print("5. Xuất viện / Chuyển khoa")
        print("6. Thoát chương trình")
        print("=================================================")

        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                display_dashboard(er_patients)

            case "2":
                admit_patient(er_patients)

            case "3":
                update_vitals(er_patients)

            case "4":
                trigger_red_alert(er_patients)

            case "5":
                discharge_patient(er_patients)

            case "6":
                print("Kết thúc ca trực. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


main()