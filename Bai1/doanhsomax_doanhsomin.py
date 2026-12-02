
def highest_lowest_income(staffs):
    max_staff = staffs[0]
    min_staff = staffs[0]

    for staff in staffs:
        if max_staff[2] < staff[2]:
            max_staff = staff
        if min_staff[2] > staff[2]:
            min_staff = staff

    print(f"Nhân viên có thu nhập cao nhất: {max_staff[1]} với thu nhập {max_staff[2]}")
    print(f"Nhân viên có thu nhập thấp nhất: {min_staff[1]} với thu nhập {min_staff[2]}")

if __name__ == "__main__":
    list_staffs = [
        ["NV01","Nguyễn Văn Bình",30000000],
        ["NV02","Trần Mạnh Cường",45000000],
        ["NV03","Lê Thanh Huyền",35000000],
        ["NV04","Nguyễn Đức Mạnh",20000000]
    ]
    highest_lowest_income(list_staffs)