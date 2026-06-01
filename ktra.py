list_car = [
    {
        "id" : 1,
        "type" : "xe may",
        "owner" : "Nguyen Van A"
    },

    {
        "id" : 2,
        "type" : "o to",
        "owner" : "Nguyen Van B"
    }
]





while True :
    choice = input('''
=========================================                
    QUẢN LÝ BAI XE - SMART PARKING
=========================================
    1. Thêm xe mới vào bãi
    2. Hien thị danh sach xe trong bai
    3. Tìm kiêm xe theo mã (id)
    4. Xóa xe khỏi bãi (khi xe ra)
    5. Thoat chưong trinh
=========================================
Mời nhập lựa chọn của bạn:                     
''')
    match choice:
        case '1':
            type_vehicle = input('Nhập loại xe cần thêm: ')
            vehicle_owner = input('Nhâp tên chủ xe: ')

            if type_vehicle == '' or vehicle_owner == '':
                print('Không được để trống thông tin')
            else :
                new_vehicle = {
                    'id' : len(list_car) + 1,
                    'type' : type_vehicle,
                    'owner' : vehicle_owner
                }
                list_car.append(new_vehicle)
                
        case '2':
            if list_car == '':
                print('Bãi xe hiện đang trống')
            else :
                print(f'{'ID':<3} | {'Loại xe':<8} | {'Chủ xe':<10}')
                for i,vehicle in enumerate(list_car):
                    print(f'{i :<3} | {vehicle["type"]:<8} | {vehicle["owner"]:<10}')
        case '3':
            input_id = int(input('Nhập ID xe muốn tìm: '))
            check = False
            for vehicle in list_car:
                if vehicle['id'] == input_id:
                    print(f'{vehicle['id']:<3} | {vehicle["type"]:<8} | {vehicle["owner"]:<10}')
                    check = True
            if not check:
                print(f'Không tìm thấy xe có ID :{input_id}')

        case '4':
            input_id = int(input('Nhập ID xe muốn xóa: '))
            check = False
            for vehicle in list_car:
                if vehicle['id'] == input_id:
                    list_car.pop(input_id)
                    print(f'Đã xóa xe ID {input_id} thành công!')
                    check = True
                    break
            if not check:
                print('Không tìm thấy xe để xóa!')

