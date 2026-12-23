# -*- coding: utf-8 -*-
"""Kiểm tra đề cương TVGS, QLDA hoặc bản gộp từ dòng lệnh.
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư.
python kiem_tra.py <file1.docx|pdf> [file2 ...] [--loai TVGS|QLDA|CA_HAI] [--mau "Cơ bản|Nâng cao"] [--ten "Tên dự án"] [--cdt "Chủ đầu tư"]
        [--hang-muc EPCOC,BTCT] [--hop-dong thong_tin.json] [--out phieu.docx] [--json ketqua.json] [--nguoi "Người kiểm tra"] [--don-vi "Trung tâm …"]
Bỏ trống --loai: công cụ nhận theo tên trên bìa. --hop-dong: số liệu hợp đồng (gia_tri_so, phu_luc) để đối chiếu phần QLDA.
CA_HAI: chấm cả hai phần; phiếu ghi ra <out>_TVGS.docx và <out>_QLDA.docx.
"""
import argparse, json, os, sys
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _h if os.path.isdir(os.path.join(_h, "core")) else os.path.dirname(_h))
from core import checker, report, qlda_checker as QC, qlda_report as QR, version as V

ap = argparse.ArgumentParser()
ap.add_argument("files", nargs="+"); ap.add_argument("--loai", choices=["TVGS", "QLDA", "CA_HAI"])
ap.add_argument("--mau"); ap.add_argument("--ten", default=""); ap.add_argument("--cdt", default="")
ap.add_argument("--hang-muc", default=""); ap.add_argument("--hop-dong"); ap.add_argument("--out"); ap.add_argument("--json"); ap.add_argument("--nguoi", default="")
ap.add_argument("--don-vi", default="")
a = ap.parse_args()
loai = a.loai
if not loai:
    loai = QC.nhan_loai(a.files[0]) if a.files[0].lower().endswith((".docx", ".pdf")) else None
    print("Loại đề cương:", loai or "không nhận được trên bìa, chấm theo TVGS (đổi bằng --loai)")
    loai = loai or "TVGS"
ten = a.ten or os.path.splitext(os.path.basename(a.files[0]))[0]
kq = {}


def ten_phieu(k):
    g, d = os.path.splitext(a.out)
    return f"{g}_{k}{d}" if loai == "CA_HAI" else a.out


if loai in ("TVGS", "CA_HAI"):
    opts = {"ten_du_an": a.ten, "chu_dau_tu": a.cdt, "hang_muc": [x for x in a.hang_muc.split(",") if x]}
    if a.mau:
        opts["muc_mau"] = a.mau
    res = checker.check_files([(os.path.basename(f), f) for f in a.files], opts)
    todo = report.viec_phai_lam(res)
    print(f"[TVGS] Mẫu: {res['muc_mau']} (tự nhận {res['muc_mau_tu_nhan']}) · Điểm khung: {res['diem']}/100 · {res['ket_luan']}")
    for m, nd, ht, yc in todo:
        print(f"  [{report.MD[m]}] {nd} | {ht} | {yc}")
    kq["TVGS"] = res
    if a.out:
        report.make_report(res, {"ten": ten, "don_vi": a.don_vi}, ten_phieu("TVGS"), a.nguoi); print("Phiếu:", ten_phieu("TVGS"))
if loai in ("QLDA", "CA_HAI"):
    hd = json.load(open(a.hop_dong, encoding="utf-8")) if a.hop_dong else None
    r = QC.kiem(a.files if len(a.files) > 1 else a.files[0], hd)
    print("[QLDA]", end=" "); QC.in_ket_qua(r)
    kq["QLDA"] = r
    if a.out:
        QR.make_report(r, {"ten": ten, "don_vi": a.don_vi}, ten_phieu("QLDA"), a.nguoi); print("Phiếu:", ten_phieu("QLDA"))
if a.json:
    json.dump(kq if loai == "CA_HAI" else kq[loai], open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
print("⚖️ ", V.LEGAL_NOTE)
