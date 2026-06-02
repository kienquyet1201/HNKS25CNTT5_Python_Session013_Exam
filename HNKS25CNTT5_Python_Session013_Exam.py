staff_list = [
    {'id': 101, 'name': 'NGUYEN VAN A', 'salary': 10.0},
    {'id': 102, 'name': 'LE VAN B', 'salary': 15.5}
]

while True:
    print("\n--- QUẢN LÝ NHÂN SỰ - STAFF MANAGER ---")
    print("1. Thêm nhân viên mới")
    print("2. Danh sách nhân viên")
    print("3. Tìm kiếm nhân viên (theo mã)")
    print("4. Xóa nhân viên khỏi hệ thống")
    print("5. Thoát chương trình")

    choice = input("Mời bạn lựa chọn (1-5): ")

    if choice == "1":
        name_input = input("Mời bạn nhập tên: ")
        name_input_clean = name_input.strip().upper()
        
        if name_input_clean == "":
            print("Tên không được để trống, mời bạn nhập lại!")
            continue

        salary_input = input("Mời bạn nhập lương: ")
        salary_input_clean = int(salary_input.strip())

        salary_input = input("Mời bạn nhập lương: ").strip()
        
        if salary_input == "":
            print("Lương không được để trống!")
            continue
            
        try:
            salary_input_clean = float(salary_input)
            if salary_input_clean < 0:
                print("Số bạn nhập phải lớn hơn hoặc bằng 0!")
                continue
        except ValueError:
            print("Lương phải là một số hợp lệ!")
            continue

        if staff_list:
            next_id = staff_list[-1]['id'] + 1
        else:
            next_id = 101

        new_staff = {
            'id': next_id,
            'name': name_input_clean,
            'salary': salary_input_clean
        }
        staff_list.append(new_staff)

        print("=== THÊM NHÂN VIÊN THÀNH CÔNG ===")
        print(f"Mã nhân viên: {new_staff['id']}")
        print(f"Tên Nhân Viên: {new_staff['name']}")
        print(f"Mức lương: {new_staff['salary']}")

    elif choice == "2":
        print("=== DANH SÁCH NHÂN VIÊN ===")
        if not staff_list:
            print("Danh sách trống!")
        else:
            for staff in staff_list:
                print(f"ID: {staff['id']} | Tên: {staff['name']} | Lương: {staff['salary']}")
    
    elif choice == "3":
        next_id = input("Mời bạn nhập id cần tìm kiếm: ")
        next_id_clean = next_id.replace(" ","")

        found_id = None

        for id_true in staff_list:
            if id_true["id"] == next_id_clean:
                found_id = id_true
                print(f"ID: {found_id['id']} | Tên: {found_id['name']} | Lương: {found_id['salary']}")
        if found_id is None:
            print("Không tìm thấy id")

    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5.")