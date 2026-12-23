# -*- coding: utf-8 -*-
"""Đọc các ô nhập dạng chữ, dạng bảng của app Tạo đề cương thành dữ liệu cho lõi. Không phụ thuộc Streamlit.
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư."""
import re

VAI_TRO = {"GD": "Giám đốc QLDA", "XD": "Xây dựng", "CD": "Cơ điện", "KH": "Kế hoạch, chi phí, hợp đồng", "HS": "Hồ sơ"}


def chu(x):
    """Chuỗi sạch; ô trống của bảng (None, NaN) thành ''."""
    return "" if x is None or x != x else str(x).strip()


def so(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return 0


def dong(t):
    return [x.strip().lstrip("-• ").strip() for x in (t or "").splitlines() if x.strip()]


def khoang_thang(t, tong=0):
    """'1-12, 15-18, 26' → [[1,20],[23,24],[26,26]]. Trả (danh sách, lỗi)."""
    o = []
    for p in re.split(r"[,;]", chu(t)):
        p = p.strip()
        if not p:
            continue
        m = re.fullmatch(r"(\d{1,3})\s*(?:[-–]\s*(\d{1,3}))?", p)
        if not m:
            return o, f"“{p}” chưa đúng cách ghi, ví dụ: 1-12, 15-18"
        a, b = int(m.group(1)), int(m.group(2) or m.group(1))
        if a < 1 or b < a or (tong and b > tong):
            return o, f"“{p}” nằm ngoài thời gian hợp đồng" + (f" ({tong} tháng)" if tong else "")
        o.append([a, b])
    o.sort()
    if any(o[i][1] >= o[i + 1][0] for i in range(len(o) - 1)):
        return o, "các khoảng tháng bị trùng nhau"
    return o, ""


def ghi_khoang(ds):
    return ", ".join(str(a) if a == b else f"{a}-{b}" for a, b in ds or [])


def cac_ben(t):
    """Mỗi dòng 'Vai trò | Tên đơn vị | Công việc' (phần công việc có thể bỏ)."""
    o = []
    for x in dong(t):
        p = [y.strip() for y in x.split("|")]
        if len(p) >= 2 and p[0]:
            o.append([p[0], p[1], p[2] if len(p) > 2 else ""])
    return o


def so_tien(t):
    """Các số tiền trong dòng giá trị hợp đồng, để đối chiếu."""
    return [re.sub(r"\D", "", x) for x in re.findall(r"\d{1,3}(?:[.,]\d{3}){2,}|\d{7,}", chu(t))]


def nhan_su_qlda(rows, tong=0):
    """rows: dict có các cột Chức danh, Mảng việc, Họ và tên, Số tháng, Tháng huy động. Trả (nhân sự, lỗi)."""
    ma = {v: k for k, v in VAI_TRO.items()}
    o, loi = [], []
    for r in rows:
        cd = chu(r.get("Chức danh"))
        if not cd:
            continue
        th, l = khoang_thang(r.get("Tháng huy động"), tong)
        if l:
            loi.append(f"{chu(r.get('Họ và tên')) or cd}: {l}.")
        vt = ma.get(chu(r.get("Mảng việc")), "")
        o.append(dict(nhom="QLDA", vai_tro=vt, chuc_danh=cd, ngan=chu(r.get("Mảng việc")) or cd, ho_ten=chu(r.get("Họ và tên")), so_thang=so(r.get("Số tháng")), thang=th))
    return o, loi


def giai_doan(rows, tong=0):
    """rows: Giai đoạn, Từ tháng, Đến tháng, Việc chính. Trả (bảng giai đoạn, mốc vẽ biểu đồ, lỗi)."""
    b, m, loi = [], [], []
    for r in rows:
        t = chu(r.get("Giai đoạn"))
        if not t:
            continue
        x, y = so(r.get("Từ tháng")), so(r.get("Đến tháng"))
        tg = chu(r.get("Thời gian khác"))
        if x and y:
            if y < x or (tong and y > tong):
                loi.append(f"Giai đoạn “{t}”: tháng {x}–{y} không hợp lệ.")
            else:
                m.append([t, x, y])
            tg = f"Tháng {x}" if x == y else f"Tháng {x}–{y}"
        b.append([t, tg, chu(r.get("Việc chính của QLDA"))])
    return b, m, loi
