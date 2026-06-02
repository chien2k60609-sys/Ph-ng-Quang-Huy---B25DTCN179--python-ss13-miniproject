staff_manager = [
    {"id" : 101,"name": "Nguyễn Văn A", "salary" : 10.0},
    {"id" : 102,"name": "Lê Thị B", "salary" : 15.5}
]

while True:
    print("""
        ====================================
            QUẢN LÝ NHÂN  - staff manager
        ====================================
          1. Thêm nhân viên mới 
          2. Danh sách nhân viên
          3. Tìm kiếm nhân viên (theo mã)
          4. Xóa nhân viên khỏi hệ thống
          5. Thoát chương trình
        ====================================

""")
    
    choice = input("Mời bạn nhạp lựa chọn (1-5): ")

    match choice:
        case "1":
            name = input("Nhập tên nhân viên mới:").strip().title()
            if name == " ":
                print("Tên nhân viên không được để trống !")
                continue
            while True :
                new_salary = float(input("Nhập lương nhân viên mới :")) 
                if new_salary < 0 or new_salary == " " :
                    print("Mức lương không hợp lệ !")
                    continue
                else :
                    break
            new_staff = {
                'id' : len(staff_manager) + 1,
                'name' : name ,
                'salary' : new_salary 
            }

            staff_manager.append(new_staff)
            print(f"Thêm nhân viên mới thành công ! ID : {new_staff['id']}")
        case 2:
            if staff_manager == "":
                print("Chưa có dữ liệu nhân sự!")
            else:
                print(f" ID | TÊN NHÂN VIÊN | MỨC LƯƠNG")
                print(f" {id} | {name} | {new_salary}")
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")
