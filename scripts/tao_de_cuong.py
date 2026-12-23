# -*- coding: utf-8 -*-
"""Lập đề cương TVGS, QLDA hoặc cả hai từ file thông tin dự án (JSON).
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư.
python tao_de_cuong.py thong_tin.json out.docx [--loai TVGS|QLDA|CA_HAI] [--gop] [--mau "Cơ bản|Nâng cao"]
  TVGS (mặc định)  một đề cương giám sát – mẫu: thong_tin_mau.json
  QLDA             một đề cương quản lý dự án – mẫu: thong_tin_mau_qlda.json
  CA_HAI           hai tập out_QLDA.docx, out_TVGS.docx; thêm --gop để ra một tập out.docx – mẫu: thong_tin_mau_qlda.json (có khóa "giam_sat")
"""
import argparse, json, os, sys
_h = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _h if os.path.isdir(os.path.join(_h, "core")) else os.path.dirname(_h))
from core import checker, generator as G, gop, qlda, qlda_checker as QC, version as V

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("info"); ap.add_argument("out"); ap.add_argument("--mau")
ap.add_argument("--loai", choices=[gop.TVGS, gop.QLDA, gop.CA_HAI]); ap.add_argument("--gop", action="store_true")
a = ap.parse_args()
info = json.load(open(a.info, encoding="utf-8"))
loai = info["loai"] = a.loai or info.get("loai") or gop.TVGS
mot_tap = a.gop or info.get("gop")
goc, duoi = os.path.splitext(a.out)
if loai == gop.CA_HAI and not (info.get("giam_sat") or {}).get("loai_ct"):
    sys.exit('Thiếu khóa "giam_sat" (loại công trình, cấp, số tầng, móng, kết cấu) – xem thong_tin_mau_qlda.json.')


def kiem_gs(f, mau, hm):
    r = checker.check_files([(os.path.basename(f), f)], {"muc_mau": mau, "hang_muc": hm})
    print(f"Tự kiểm phần giám sát: {r['diem']}/100 · {r['ket_luan']} · mẫu {mau} · {len(hm)} hạng mục")
    for t in r["tieu_chi"]:
        if t["muc_do"] in ("high", "mid"):
            print("  -", t["id"], t["ten"], "–", t["trang_thai"])


cb = []
if loai == gop.TVGS:
    f, mau, hm, ns = gop.chon_tvgs(info, a.mau)
    G.generate(f, mau, hm, ns, a.out)
    print("Đã tạo", a.out); print("Lý do chọn mẫu:", G.de_xuat_muc_mau(f)[1]); kiem_gs(a.out, mau, hm)
elif loai == gop.QLDA:
    if a.mau:
        info["muc"] = a.mau
    nhom, cb = qlda.lap(info, a.out)
    print(f"Đã tạo {a.out} · {len(nhom)} nhóm việc: " + ", ".join(m["ten"] for m in nhom)); QC.in_ket_qua(QC.kiem(a.out, info))
elif mot_tap:
    r = gop.lap_gop(info, a.out, a.mau); cb = r["canh_bao"]
    print("Đã tạo một tập:", a.out); QC.in_ket_qua(QC.kiem(a.out, info)); kiem_gs(a.out, r["mau"], r["hang_muc"])
else:
    q, g = goc + "_QLDA" + duoi, goc + "_TVGS" + duoi
    r = gop.lap_hai(info, q, g, a.mau); cb = r["canh_bao"]
    print("Đã tạo hai tập:", q, "và", g); QC.in_ket_qua(QC.kiem(q, info)); kiem_gs(g, r["mau"], r["hang_muc"])
if cb:
    print("\nNGƯỜI LẬP PHẢI XÁC NHẬN:"); [print("  -", x) for x in cb]
print("\n⚖️ ", V.LEGAL_NOTE)
