data = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n--- MENU ---")
    print("1. Xem gio hang")
    print("2. Them san pham")
    print("3. Cap nhat so luong")
    print("4. Xoa san pham")
    print("5. Thoat")
    
    c = input("Nhap lua chon: ")
    
    match c:
        case '1':
            tt = 0
            tsl = 0
            for i in data:
                print(i[0], i[1], i[2], i[3])
                tt = tt + i[2] * i[3]
                tsl = tsl + i[2]
            print("Tong tien:", tt, "Tong SL:", tsl)
            
        case '2':
            mid = input("Ma: ")
            mten = input("Ten: ")
            msl = input("SL: ")
            mgia = input("Gia: ")
            
            if msl.isdigit() and mgia.isdigit():
                msl = int(msl)
                mgia = int(mgia)
                if msl <= 0 or mgia < 0:
                    print("Loi du lieu")
                else:
                    found = False
                    for i in data:
                        if i[0] == mid:
                            i[2] = i[2] + msl
                            found = True
                    if found == False:
                        data.append([mid, mten, msl, mgia])
            else:
                print("Loi nhap so")
                
        case '3':
            mid = input("Ma: ")
            msl = input("SL moi: ")
            if msl.isdigit():
                msl = int(msl)
                if msl <= 0:
                    print("Loi SL")
                else:
                    check = False
                    for i in data:
                        if i[0] == mid:
                            i[2] = msl
                            check = True
                    if check == False:
                        print("Khong tim thay")
            else:
                print("Loi nhap so")
                
        case '4':
            mid = input("Ma xoa: ")
            ok = False
            for i in range(len(data)):
                if data[i][0] == mid:
                    data.pop(i)
                    ok = True
                    break
            if ok == False:
                print("Khong co ma")
            
        case '5':
            break
        case _:
            print("Lua chon sai!")