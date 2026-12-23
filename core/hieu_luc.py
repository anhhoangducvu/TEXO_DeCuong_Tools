# -*- coding: utf-8 -*-
"""SỔ HIỆU LỰC văn bản, tiêu chuẩn mà thư viện đề cương đang viện dẫn.
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư.

  python -m core.hieu_luc quet            quét thư viện, cập nhật sổ (giữ nguyên kết quả đã tra)
  python -m core.hieu_luc can-tra [số ngày]   liệt kê văn bản chưa tra hoặc đã tra quá số ngày (mặc định 90)
  python -m core.hieu_luc ghi "KÝ HIỆU" con|het|khong-ro "thay thế / ghi chú" "nguồn"

Sổ: core/data/so_hieu_luc.json. Sổ chỉ ghi nhận kết quả tra; sửa nội dung thư viện theo CAP_NHAT.md mục 5."""
import datetime as dt
import json
import os
import re
import sys

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
SO = os.path.join(D, "so_hieu_luc.json")
MAU = [r"(?:TCVN|TCXDVN|TCXD|QCVN|QCXDVN|TCN|TCCS)\s*(?:ISO\s*|IEC\s*)?\d+(?:[-–.]\d+)*\s*[:\-]\s*(?:19|20)\d{2}(?:\s*/\s*[A-ZĐ]{2,})?",
       r"\d+/(?:19|20)\d{2}/(?:QH\d+|N[ĐD]-CP|TT-[A-ZĐ]+|TTLT[-A-ZĐ]*|Q[ĐD]-[A-Za-zĐ]+)"]
TEN = {"con": "Còn hiệu lực", "het": "Hết hiệu lực", "khong-ro": "Chưa xác định", "": "Chưa tra"}


def chuan(x):
    x = re.sub(r"\s+", " ", x.replace("–", "-")).strip()
    x = re.sub(r"\s*([:/])\s*", r"\1", x)
    return re.sub(r"^(TCVN|TCXDVN|TCXD|QCVN|QCXDVN|TCN|TCCS)\s*", r"\1 ", re.sub(r"(?<=\d)\s*-\s*(?=(?:19|20)\d{2}$)", ":", x))


def doc():
    return json.load(open(SO, encoding="utf-8")) if os.path.exists(SO) else {"van_ban": {}}


def luu(s):
    json.dump(s, open(SO, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def _chuoi(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, (list, dict)):
        for v in (x.values() if isinstance(x, dict) else x):
            yield from _chuoi(v)


def quet():
    tai = lambda f: json.load(open(os.path.join(D, f), encoding="utf-8"))
    nguon = [(m["ten"], {k: v for k, v in m.items() if k not in ("nguon", "nhan_dien", "tu_khoa")}) for m in tai("thu_vien_hang_muc.json")["hang_muc"]]
    nguon += [("Mẫu Nâng cao: " + k, v) for k, v in tai("noi_dung_nang_cao.json").items()]
    nguon += [("Căn cứ pháp lý", tai("phap_ly.json")["hien_hanh"]), ("Thư viện QLDA", tai("qlda_noi_dung.json"))]
    dem = {}
    for ten, x in nguon:
        for t in _chuoi(x):
            for p in MAU:
                for r in re.findall(p, t):
                    e = dem.setdefault(chuan(r), {"so_lan": 0, "o": []})
                    e["so_lan"] += 1
                    if ten not in e["o"]:
                        e["o"].append(ten)
    s = doc(); cu = s["van_ban"]; moi = [k for k in dem if k not in cu]
    vb = {}
    for k in sorted(set(dem) | {k for k, v in cu.items() if v.get("ngay_tra")}):     # đã tra mà không còn dùng vẫn giữ để nhớ
        v = cu.get(k) or {"tinh_trang": "", "ghi_chu": "", "nguon": "", "ngay_tra": ""}
        vb[k] = {**v, **dem.get(k, {"so_lan": 0, "o": []})}
    s.update(ngay_quet=dt.date.today().isoformat(), van_ban=vb)
    luu(s)
    return s, moi


def can_tra(ngay=90):
    han = (dt.date.today() - dt.timedelta(days=ngay)).isoformat()
    return {k: v for k, v in doc()["van_ban"].items() if v["so_lan"] and (not v["ngay_tra"] or v["ngay_tra"] < han or v["tinh_trang"] in ("het", "khong-ro"))}


def ghi(ky_hieu, tinh_trang, ghi_chu="", nguon="", ngay=None):
    assert tinh_trang in ("con", "het", "khong-ro"), "Tình trạng: con | het | khong-ro"
    s = doc(); k = chuan(ky_hieu)
    v = s["van_ban"].setdefault(k, {"so_lan": 0, "o": []})
    v.update(tinh_trang=tinh_trang, ghi_chu=ghi_chu, nguon=nguon, ngay_tra=ngay or dt.date.today().isoformat())
    luu(s)
    return k


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["quet"]:
        s, moi = quet(); print(f"{len(s['van_ban'])} văn bản, tiêu chuẩn; mới: {len(moi)}")
    elif a[:1] == ["can-tra"]:
        c = can_tra(int(a[1]) if len(a) > 1 else 90)
        for k, v in sorted(c.items(), key=lambda x: (x[1]["tinh_trang"] != "het", -x[1]["so_lan"])):
            print(f"{k} | {TEN[v['tinh_trang']]} | {v['so_lan']} lần | {v['ghi_chu']} | {'; '.join(v['o'][:3])}")
        print(f"Cần xử lý: {len(c)}")
    elif a[:1] == ["ghi"] and len(a) >= 3:
        print("Đã ghi", ghi(*a[1:5]))
    else:
        print(__doc__)
