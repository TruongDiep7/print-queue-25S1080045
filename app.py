
GIA_TRANG = 1200
TRANG_TOI_DA = 20
giay_con = 30

hang_doi = []


# 1. Gửi lệnh in
def gui_lenh_in(ma_sv, so_trang):
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False

    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False

    hang_doi.append({
        "ma_sv": ma_sv,
        "so_trang": so_trang
    })

    return True


# 2. Xem hàng đợi
def xem_hang_doi():
    tong_so_trang = 0

    for i, lenh in enumerate(hang_doi, start=1):
        print("Số thứ tự:", i)
        print("Mã sinh viên:", lenh["ma_sv"])
        print("Số trang:", lenh["so_trang"])
        print("--------------------")

        tong_so_trang += lenh["so_trang"]

    return tong_so_trang


# 3. In lệnh tiếp theo
# 3. In lệnh tiếp theo
def in_tiep():
    global giay_con

    if len(hang_doi) == 0:
        return -1

    lenh = hang_doi[0]
    so_trang = lenh["so_trang"]

    if giay_con < so_trang:
        return -1

    hang_doi.pop(0)
    giay_con -= so_trang

    tien_in = so_trang * GIA_TRANG

    return tien_in


if __name__ == "__main__":
    print("Hàng đợi in phòng máy")
