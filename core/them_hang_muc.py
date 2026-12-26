# -*- coding: utf-8 -*-
"""Đưa hạng mục soạn tay vào thư viện đề cương. Chạy lại nhiều lần vẫn cho cùng kết quả.
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư.

  python -m core.them_hang_muc kiem    kiểm tra khuôn dạng, câu chữ của data/hang_muc_soan_tay.json
  python -m core.them_hang_muc ghep    kiểm rồi ghép vào data/thu_vien_hang_muc.json

Nguồn sửa: data/hang_muc_soan_tay.json. Sau mỗi lần chạy 'dung-lai' ở bộ công cụ phải chạy lại 'ghep'.
  hang_muc: hạng mục đủ nội dung; trùng mã thì thay nội dung, giữ nguyên vị trí; mã mới đứng sau hạng mục ghi ở "sau".
  kem:      câu chỉ in ra khi đề cương có hạng mục đi kèm.
  bo_dong:  dòng bóc nhầm cần bỏ khỏi hạng mục cũ (đầu tên dòng hoặc tên nhóm)."""
import datetime as dt
import json
import os
import re
import sys

from . import doi_chieu_kho as DC

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
TV, ST = os.path.join(D, "thu_vien_hang_muc.json"), os.path.join(D, "hang_muc_soan_tay.json")
KHOA = ("id", "ten", "nhom", "tu_khoa", "nguon", "tieu_chuan_tham_chieu", "tieu_chuan", "hang", "checklist", "bang_phu")
DIEM = {"", "HP", "WP", "RP", "HP/WP", "WP/HP", "RP/HP"}
CAM = [(r"\(TK\)|mức đang dùng|mức hay gặp|thường gặp", "trị số, mức tham khảo không rõ nguồn"),
       (r"\bshop ?drawing|\bbracket\b|\bjacking\b|\bcheck ?list\b|\bprecast\b", "từ tiếng Anh có từ tiếng Việt thay được"),
       (r"giao diện|khép kín", "từ không dùng trong đề cương"), (r"Trung tâm \d|VPĐT|MACE", "tên đơn vị nội bộ, đơn vị khác"),
       (r"\{[A-Z_]+\}|\.\.\.\.|…{2,}", "mã hoặc chỗ trống chưa điền")]


def _doc(f):
    return json.load(open(f, encoding="utf-8"))


def _chuoi(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, (list, dict)):
        for v in (x.values() if isinstance(x, dict) else x):
            yield from _chuoi(v)


def kiem(s=None):
    s, loi = s or _doc(ST), []
    kho, nay = DC.lay_kho(), dt.date.today()
    co = {m["id"] for m in _doc(TV)["hang_muc"]} | {m["id"] for m in s["hang_muc"]}
    for m in s["hang_muc"]:
        ma = m.get("id", "?")
        loi += [f"{ma}: thiếu khóa {k}" for k in KHOA if k not in m]
        if m["id"] not in {x["id"] for x in _doc(TV)["hang_muc"]} and m.get("sau") not in co:
            loi.append(f"{ma}: chưa ghi đúng 'sau' (đứng sau hạng mục nào)")
        if not re.match(r"(Giám sát|Kiểm tra) ", m["ten"]):
            loi.append(f"{ma}: tên phải bắt đầu bằng 'Giám sát' hoặc 'Kiểm tra'")
        for h in m["hang"]:
            if not h.get("muc") or not h.get("pp"):
                loi.append(f"{ma}: dòng '{h.get('muc')}' trống nội dung")
            if h.get("diem", "") not in DIEM:
                loi.append(f"{ma}: điểm kiểm soát '{h['diem']}' không dùng HP, WP, RP")
        for t in _chuoi({k: v for k, v in m.items() if k not in ("nguon", "tu_khoa", "id", "sau")}):
            loi += [f"{ma}: {ly_do} – {t[:70]}" for p, ly_do in CAM if re.search(p, t, re.I)]
            loi += [f"{ma}: {ky} đã hết hiệu lực – {t[:70]}" for _, _, ky, v in DC.tim_so_hieu(kho, t) if v and DC.tinh_trang(kho, v, nay) == DC.KHO.HET]
    return loi


def ghep():
    s = _doc(ST)
    loi = kiem(s)
    if loi:
        sys.exit("Chưa ghép, còn lỗi:\n  - " + "\n  - ".join(loi))
    tv = _doc(TV)
    ds = tv["hang_muc"]
    for m in s["hang_muc"]:
        moi = {k: m[k] for k in KHOA}
        moi["soan_tay"] = True
        i = next((i for i, x in enumerate(ds) if x["id"] == m["id"]), None)
        if i is not None:
            ds[i] = moi
        else:
            ds.insert(next(i for i, x in enumerate(ds) if x["id"] == m["sau"]) + 1, moi)
    LIB = {x["id"]: x for x in ds}
    for ma, bo in s.get("bo_dong", {}).items():
        LIB[ma]["hang"] = [h for h in LIB[ma]["hang"] if not any(h["muc"].startswith(b) or (h.get("nhom") or "").startswith(b) for b in bo)]
    for ma, doi in s.get("doi_tieu_chuan", {}).items():
        for k in ("tieu_chuan", "tieu_chuan_tham_chieu"):
            LIB[ma][k] = [doi.get(x, x) for x in LIB[ma][k]]
        for h in LIB[ma]["hang"]:
            h["tc"] = [doi.get(x, x) for x in h["tc"]]
    thieu = []
    for ma, dong in s.get("kem", {}).items():
        for dau, k in dong:
            h = next((h for h in LIB[ma]["hang"] if h["muc"].startswith(dau)), None)
            if h is None:
                thieu.append(f"{ma}: không thấy dòng '{dau}'")
            else:
                h["kem"] = k
    json.dump(tv, open(TV, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return len(s["hang_muc"]), len(ds), thieu


if __name__ == "__main__":
    lenh = sys.argv[1] if len(sys.argv) > 1 else "kiem"
    if lenh == "ghep":
        n, tong, thieu = ghep()
        print(f"Đã ghép {n} hạng mục soạn tay; thư viện có {tong} hạng mục.")
        for x in thieu:
            print("  - CẦN XEM LẠI:", x)
    else:
        loi = kiem()
        print("Đạt, ghép được." if not loi else "Còn lỗi:\n  - " + "\n  - ".join(loi))
