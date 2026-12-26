# -*- coding: utf-8 -*-
"""Phiếu kiểm tra đề cương QLDA (Word, mẫu trình bày TEXO – Phòng Kỹ thuật).
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư."""
import datetime as dt

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH as A
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

from . import report        # nạp để dùng chung bảng mức độ
from . import texo_docx_kit as K

H, M, OK = report.MD["high"], report.MD["mid"], report.MD["ok"]


def viec(r):
    o = [["Số liệu so với hợp đồng", x, "Sửa đúng theo hợp đồng", H] for x in r["so_lieu"]]
    o += [["Lộ thông tin nội bộ", f"{a} ({n} lần)", "Xóa, chỉ ghi tên Công ty TEXO", H] for a, n in r["noi_bo"]]
    o += [["Văn bản hết hiệu lực", a, b, H] for a, b in r["phap_ly"]] + [["Văn bản cần xem lại", a, b, M] for a, b in r["phap_ly_xem"]]
    o += [[f"{t[0]} – {t[2]}", "Thiếu", "Bổ sung theo khung đề cương QLDA", M] for t in r["tieu_chi"] if not t[3]]
    o += [["Câu cam kết", f"“{a}” ({n} lần)", ly, M] for a, n, ly in r["cam_ket"]]
    return o


def make_report(r, meta, out, nguoi_kiem_tra="", nguoi_duyet=None):
    K.ORG["dept"] = "PHÒNG KỸ THUẬT"
    d = Document()
    ten = meta.get("ten") or r["file"]
    w = K.setup_section(d.sections[0], "A4P", "PHIẾU KIỂM TRA ĐỀ CƯƠNG QLDA", ten, "Tài liệu nội bộ · Phiếu kiểm tra đề cương QLDA")
    K.para(d, "PHIẾU KIỂM TRA ĐỀ CƯƠNG TƯ VẤN QUẢN LÝ DỰ ÁN", 16, b=True, c=K.C["navy"], align=A.CENTER, after=8)
    K.meta_table(d, [("Đề cương, dự án", ten), ("Đơn vị lập", meta.get("don_vi") or ""), ("File kiểm tra", r["file"]), ("Ngày kiểm tra", dt.date.today().strftime("%d/%m/%Y"))], w, .3)
    K.spacer(d, 6)
    v = viec(r); nang = sum(1 for x in v if x[3] == H); dat = sum(1 for t in r["tieu_chi"] if t[3])
    mau = {"Đạt khung": "green", "Phải chỉnh sửa": "orange"}.get(r["ket_luan"], "red")
    K.kpi_row(d, [(str(r["diem"]), "Điểm khung", "/100", mau), (str(nang), "Phải xử lý", "trước khi trình ký", "red" if nang else "green"),
                  (f"{dat}/{len(r['tieu_chi'])}", "Tiêu chí đạt", "theo khung QLDA", "blue"), (str(sum(x[1] for x in r["tu"])), "Từ cần sửa", "lượt dùng", "orange" if r["tu"] else "green")], w)
    K.spacer(d, 6)
    K.callout(d, "KẾT LUẬN", [r["ket_luan"] + "."] + ([" ".join(r["viec"])] if r["viec"] else []) +
              ["Điểm chỉ cho biết đề cương đủ khung. Nội dung phải được người có chuyên môn đọc và đối chiếu hợp đồng."], w, color=mau)
    K.h1(d, "1. Nội dung cần xử lý")
    if v:
        K.data_table(d, [520, 2450, 2700, 2001, 1400], ["#", "Nội dung", "Hiện trạng", "Yêu cầu sửa", "Mức độ"], [[str(i)] + x for i, x in enumerate(v, 1)], size=9.5, sev_col=4, center_cols=(0,))
    else:
        K.para(d, "Không có nội dung phải xử lý.", 11.5)
    K.h1(d, "2. Đối chiếu khung đề cương QLDA")
    K.data_table(d, [800, 1600, 5171, 1500], ["Mã", "Nhóm", "Tiêu chí", "Kết quả"], [[a, b, c, OK if k else M] for a, b, c, k in r["tieu_chi"]], size=9.5, sev_col=3)
    K.h1(d, "3. Câu chữ")
    if r["tu"]:
        K.data_table(d, [2600, 1200, 5271], ["Từ, cụm từ", "Số lần", "Gợi ý thay"], [[a, str(n), g] for a, n, g in r["tu"]], size=9.5, center_cols=(1,))
    K.para(d, f"Câu dài trên 60 chữ: {r['cau_dai']}. Chỗ còn trống: {r['cho_trong']}.", 11)
    K.h1(d, "4. Căn cứ pháp lý")
    report.bang_phap_ly(d, r["kho"], [2400, 600, 3671, 1250, 1150])
    K.spacer(d, 10)
    nd = nguoi_duyet or ("TRƯỞNG PHÒNG KỸ THUẬT", K.ORG["signer"])
    K.signature_block(d, w, dt.date.today(), ([("NGƯỜI KIỂM TRA", nguoi_kiem_tra)] if nguoi_kiem_tra else []) + [(nd[0].upper(), nd[1])], ["Trung tâm lập đề cương", "Lưu P.KT"])
    for tc in d.tables[-1]._tbl.iter(qn("w:p")):          # khối ký (kể cả bảng lồng) không tách sang hai trang
        Paragraph(tc, d).paragraph_format.keep_with_next = True
    for r_ in d.tables[-1].rows:
        K.no_split(r_)
    from .xuat_word import luu_word
    luu_word(d, out)
    return out
