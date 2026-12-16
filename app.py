GIA_TRANG = 1400
TRANG_TOI_DA = 20
giay_con = 30

hang_doi = []  # mỗi lệnh in: {"ma_sv": ..., "so_trang": ...}, theo thứ tự gửi


def gui_lenh_in(ma_sv, so_trang):
    if not ma_sv or not isinstance(so_trang, int) or isinstance(so_trang, bool):
        return False
    if so_trang < 1 or so_trang > TRANG_TOI_DA:
        return False
    for lenh in hang_doi:
        if lenh["ma_sv"] == ma_sv:
            return False

    hang_doi.append({
        "ma_sv": ma_sv,
        "so_trang": so_trang,
    })
    return True


def xem_hang_doi():
    if not hang_doi:
        print("Hàng đợi in hiện đang trống.")
        return 0

    tong_trang = 0
    for stt, lenh in enumerate(hang_doi, start=1):
        print(f"{stt}. Mã SV: {lenh['ma_sv']} | Số trang: {lenh['so_trang']}")
        tong_trang += lenh["so_trang"]
    return tong_trang


def in_tiep():
    global giay_con
    if not hang_doi:
        return -1
    if giay_con < hang_doi[0]["so_trang"]:
        return -1

    lenh_dau = hang_doi.pop(0)
    giay_con -= lenh_dau["so_trang"]
    return lenh_dau["so_trang"] * GIA_TRANG


if __name__ == "__main__":
    print("Hàng đợi in phòng máy")
    print("In tiếp khi hàng đợi trống:", in_tiep())
    print("Tổng số trang chờ ban đầu:", xem_hang_doi())
    print("Gửi lệnh 1 (hợp lệ):", gui_lenh_in("25S1080046", 5))
    print("Gửi lệnh trùng SV đang chờ:", gui_lenh_in("25S1080046", 3))
    print("Gửi lệnh số trang = 0:", gui_lenh_in("25S1080001", 0))
    print("Gửi lệnh vượt TRANG_TOI_DA:", gui_lenh_in("25S1080001", 21))
    print("Gửi lệnh 2 (hợp lệ):", gui_lenh_in("25S1080002", 12))
    print("Tổng số trang chờ hiện tại:", xem_hang_doi())

    print("In lệnh 1 (5 trang) - Tiền in:", in_tiep(), "| Giấy còn:", giay_con)
    print("In lệnh 2 (12 trang) - Tiền in:", in_tiep(), "| Giấy còn:", giay_con)
    print("Gửi lệnh 3 (15 trang):", gui_lenh_in("25S1080003", 15))
    print("In lệnh 3 (không đủ giấy):", in_tiep(), "| Giấy còn:", giay_con)
    print("Số trang vẫn còn trong hàng đợi:", xem_hang_doi())
