# -*- coding: utf-8 -*-
"""Kiểm tra đề cương Tư vấn Quản lý dự án (giai đoạn thực hiện dự án).
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư."""
import json
import os
import re
import unicodedata

import docx
from docx.oxml.ns import qn

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def doc_text(path):
    """Danh sách dòng văn bản theo thứ tự: đoạn, hàng bảng (nối bằng |), chữ trong hộp hình."""
    if isinstance(path, (list, tuple)):              # đề cương chia nhiều file
        return [x for p in path for x in doc_text(p)]
    out = []
    if path.lower().endswith(".pdf"):
        from . import extract
        return [unicodedata.normalize("NFC", b["t"]) for b in extract.read_pdf(path)[0]]
    d = docx.Document(path)

    def ptxt(p):
        return "".join(t.text or "" for t in p.iter(qn("w:t")))

    def di(el):
        for c in el:
            if c.tag == qn("w:p"):
                t = ptxt(c).strip()
                if t:
                    out.append(t)
            elif c.tag == qn("w:tbl"):
                for r in c.iter(qn("w:tr")):
                    out.append("| " + " | ".join(" ".join(ptxt(p) for p in tc.iter(qn("w:p"))) for tc in r.findall(qn("w:tc"))) + " |")
            elif c.tag == qn("w:sdt"):
                for s in c.findall(qn("w:sdtContent")):
                    di(s)
    di(d.element.body)
    return [unicodedata.normalize("NFC", x) for x in out]


def nhan_loai(path):
    """Loại đề cương theo tên trên bìa: TVGS, QLDA hoặc CA_HAI; None khi không rõ."""
    L = [x.lower() for x in doc_text(path)[:80]]
    for i, x in enumerate(L):
        if "đề cương" in x:
            t = " ".join(L[i:i + 3]) if len(x) < 25 else x
            q, g = bool(re.search(r"quản lý dự án|qlda", t)), bool(re.search(r"giám sát|tvgs", t))
            if q or g:
                return "CA_HAI" if q and g else "QLDA" if q else "TVGS"
    t = " ".join(L[:15])                    # bìa không ghi chữ "đề cương": chỉ kết luận khi có đúng một loại
    q, g = "quản lý dự án" in t, "giám sát" in t
    return None if q == g else "QLDA" if q else "TVGS"


def kiem(path, info=None):
    info = info or {}
    T = json.load(open(os.path.join(DATA, "qlda_tieu_chi.json"), encoding="utf-8"))
    L = doc_text(path)
    low = [x.lower() for x in L]
    full = "\n".join(low)
    r = dict(file=", ".join(os.path.basename(p) for p in ([path] if isinstance(path, str) else path)), tieu_chi=[], viec=[], tu=[], cam_ket=[], noi_bo=[], phap_ly=[], so_lieu=[], cau_dai=0, cho_trong=0)
    d = m = 0
    for t in T["tieu_chi"]:
        k = re.search(t["mau"], full)
        m += t["diem"]; d += t["diem"] if k else 0
        r["tieu_chi"].append((t["ma"], t["nhom"], t["ten"], bool(k)))
    r["diem"] = round(100 * d / m)
    chu = full.replace("giao diện phần mềm", "")          # nghĩa đúng, không tính là lỗi
    for k, v in T["tu_can_sua"].items():
        n = len(re.findall(r"(?<!\w)" + re.escape(k) + r"(?!\w)", chu))
        if n:
            r["tu"].append((k, n, v))
    r["tu"].sort(key=lambda x: -x[1])
    for p, ly in T["cam_ket_rui_ro"]:
        h = [x for x in low if re.search(p, x) and not (p.startswith("(thay") and re.search(r"ủy quyền|không (ký )?thay", x))]
        if h:
            k = re.search(p, h[0]); r["cam_ket"].append((h[0][max(0, k.start() - 30):k.end() + 50].strip(), len(h), ly))
    for p in T["noi_bo"]:
        h = [x for x in low if re.search(r"(?<!\w)" + p, x)]
        if h:
            k = re.search(p, h[0]); r["noi_bo"].append((h[0][max(0, k.start() - 20):k.end() + 40].strip(), len(h)))
    from . import checker
    bl = [{"k": "p", "t": x} for x in L[:150]]
    r["ngay"] = info.get("ngay_lap") or checker.detect_date(bl)
    r["kho"] = checker.phap_ly_theo_kho("\n".join(L), r["ngay"], bl)
    r["phap_ly"] = [(x["ten"], x["y_kien"]) for x in r["kho"]["het"] if x["muc_do"] == "high"]
    r["phap_ly_xem"] = [(x["ten"], x["y_kien"]) for x in r["kho"]["het"] if x["muc_do"] == "mid"]
    # số liệu theo hợp đồng
    if info.get("gia_tri_so"):
        ok = {re.sub(r"\D", "", str(v)) for v in (info["gia_tri_so"] if isinstance(info["gia_tri_so"], list) else [info["gia_tri_so"]])}
        for x in L:
            if re.search(r"giá trị (hợp đồng|hđ)", x, re.I):
                for s in re.findall(r"\d{1,3}(?:\.\d{3}){2,}", x):
                    if re.sub(r"\D", "", s) not in ok:
                        r["so_lieu"].append(f"Giá trị hợp đồng ghi {s}, không có trong hợp đồng.")
    if info.get("phu_luc"):
        sai = sorted({a.upper() for a in re.findall(r"phụ lục (?:số )?([0-9]{1,2}|[a-z])\b(?=.{0,12}hợp đồng)", full)} - {str(x).upper() for x in info["phu_luc"]})
        if sai:
            r["so_lieu"].append("Dẫn phụ lục không có trong hợp đồng: " + ", ".join(sai) + ".")
    tg = {int(x) for x in re.findall(r"thời gian thực hiện[^\n|]{0,40}?(\d{1,2}) tháng", full)}
    if len(tg) > 1:
        r["so_lieu"].append("Thời gian thực hiện ghi nhiều số khác nhau: " + ", ".join(map(str, sorted(tg))) + " tháng.")
    r["cau_dai"] = sum(1 for x in L if not x.startswith("|") for c in re.split(r"(?<=[.;:!?])\s", x) if len(c.split()) > 60)
    r["cho_trong"] = sum(1 for x in L if re.search(r"…|\.{5,}|\?\?", x))
    if r["noi_bo"]: r["viec"].append("Xóa thông tin nội bộ.")
    if r["phap_ly"]: r["viec"].append("Thay văn bản hết hiệu lực.")
    if r["so_lieu"]: r["viec"].append("Sửa số liệu theo hợp đồng.")
    if r["cam_ket"]: r["viec"].append("Xem lại câu cam kết, câu làm thay Chủ đầu tư.")
    if sum(x[1] for x in r["tu"]) > 10: r["viec"].append("Viết lại câu chữ khó hiểu, thay từ tiếng Anh.")
    r["ket_luan"] = "Đạt khung" if r["diem"] >= 90 and not (r["noi_bo"] or r["phap_ly"] or r["so_lieu"]) else ("Phải chỉnh sửa" if r["diem"] >= 60 else "Phải viết lại")
    return r


def in_ket_qua(r):
    print(f"{r['file']}: {r['diem']}/100 – {r['ket_luan']}")
    tv = [t for t in r["tieu_chi"] if not t[3]]
    if tv: print("Thiếu:"); [print(f"  - {a} {c}") for a, b, c, _ in tv]
    for k, t in (("so_lieu", "Số liệu"), ("noi_bo", "Thông tin nội bộ"), ("phap_ly", "Văn bản hết hiệu lực"), ("phap_ly_xem", "Văn bản cần xem lại theo tháng lập"), ("cam_ket", "Câu cam kết cần xem lại"), ("tu", "Từ cần sửa")):
        if r[k]: print(t + ":"); [print("  -", " | ".join(map(str, x)) if isinstance(x, tuple) else x) for x in r[k][:14]]
    print(f"Câu trên 60 chữ: {r['cau_dai']}. Chỗ còn trống: {r['cho_trong']}.")
    print("Đọc thẩm định vẫn phải do người có chuyên môn làm. Rà văn bản bằng Công cụ Rà soát căn cứ pháp lý trước khi trình ký.")
