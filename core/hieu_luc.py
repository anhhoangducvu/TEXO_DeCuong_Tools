# -*- coding: utf-8 -*-
"""SỔ THEO DÕI văn bản, tiêu chuẩn mà thư viện đề cương đang viện dẫn: dùng ở hạng mục nào, bao nhiêu lần.
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư.

  python -m core.hieu_luc quet      quét thư viện, lấy tình trạng từ kho pháp lý dùng chung, ghi vào sổ
  python -m core.hieu_luc can-tra   liệt kê văn bản thư viện đang dùng mà kho chưa có, chưa rõ hoặc báo hết hiệu lực
  Thêm --kho <tệp .csv, .json> khi máy không vào được mạng.

Sổ: core/data/so_hieu_luc.json. Tình trạng trong sổ chỉ là bản chép lúc quét; khác kho thì theo kho.
Tra xong một văn bản thì ghi vào kho (skill texo-rasoat-phaply), không ghi vào sổ này."""
import datetime as dt
import json
import os
import sys

from . import doi_chieu_kho as DC

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
SO = os.path.join(D, "so_hieu_luc.json")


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
    dem, kho, nay = {}, DC.lay_kho(), dt.date.today()
    for ten, x in nguon:
        for t in _chuoi(x):
            for _, _, ky, _ in DC.tim_so_hieu(kho, t):
                e = dem.setdefault(ky, {"so_lan": 0, "o": []})
                e["so_lan"] += 1
                if ten not in e["o"]:
                    e["o"].append(ten)
    s = doc(); cu = s["van_ban"]; moi = [k for k in dem if k not in cu]
    vb = {}
    for k in sorted(dem):
        v = DC.KHO.tim(kho, k)
        thay = ", ".join(DC.KHO.thay_the(v))
        vb[k] = dict(tinh_trang=DC.tinh_trang(kho, v, nay), thay_the=thay, ngay_tra=v["Ngày tra"] if v else "", **dem[k])
    s = dict(ghi_chu="Bản chép từ kho pháp lý lúc quét, chỉ để biết văn bản dùng ở đâu. Khác kho thì theo kho.", ngay_quet=nay.isoformat(), ngay_kho=kho["ngay"], van_ban=vb)
    luu(s)
    return s, moi


def can_tra():
    """Văn bản đang dùng mà kho chưa có, chưa rõ hoặc báo hết hiệu lực."""
    return {k: v for k, v in quet()[0]["van_ban"].items() if v["tinh_trang"] != DC.KHO.CON}


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--kho" in a:
        DC.dat_kho(a[a.index("--kho") + 1])
    if a[:1] == ["quet"]:
        s, moi = quet(); print(f"{len(s['van_ban'])} văn bản, tiêu chuẩn; mới: {len(moi)}; kho cập nhật {s['ngay_kho']}")
    elif a[:1] == ["can-tra"]:
        c = can_tra()
        for k, v in sorted(c.items(), key=lambda x: (x[1]["tinh_trang"] != DC.KHO.HET, -x[1]["so_lan"])):
            print(f"{k} | {v['tinh_trang']} | {v['so_lan']} lần | {v['thay_the']} | {'; '.join(v['o'][:3])}")
        print(f"Cần xử lý: {len(c)}")
    else:
        print(__doc__)
