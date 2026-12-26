# -*- coding: utf-8 -*-
"""Lập đề cương Tư vấn Quản lý dự án – giai đoạn thực hiện dự án. Dùng chung lõi Word với bộ đề cương TVGS.
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư."""
import datetime as dt
import json
import os
import re

from docx.enum.section import WD_SECTION
from docx.enum.text import WD_ALIGN_PARAGRAPH as A
from docx.shared import Cm, Pt, Twips

from . import generator as G
from . import so_do
from . import texo_docx_kit as K

W = 9071
TEXO = "CÔNG TY CỔ PHẦN TEXO TƯ VẤN VÀ ĐẦU TƯ"


TEN_HAN = {"H_DU": "Kiểm tra hồ sơ đủ, thiếu", "H_RFI": "Thiết kế trả lời yêu cầu làm rõ", "H_BV": "Duyệt bản vẽ triển khai", "H_CDT": "Chủ đầu tư quyết định",
           "H_BU": "Nhà thầu nộp kế hoạch bù tiến độ", "H_NCR": "Nhà thầu trả lời phiếu không phù hợp", "H_NGHIEMTHU": "TVGS xác nhận hiện trường", "KY_TT": "Kỳ thanh toán",
           "H_TT_GS": "TVGS kiểm tra hồ sơ thanh toán", "H_TT_QL": "QLDA kiểm tra hồ sơ thanh toán", "H_TDOI": "Đánh giá thay đổi, phát sinh", "H_HOP": "Gửi nội dung, biên bản họp",
           "H_QT": "Kiểm tra hồ sơ quyết toán", "T_HOANTHIEN": "Lập kế hoạch bàn giao trước khi hoàn thành", "NG1": "Ngưỡng cảnh báo tiến độ, mức chậm", "NG2": "Ngưỡng cảnh báo tiến độ, việc găng", "NG_CP": "Ngưỡng cảnh báo vượt chi phí"}


def thu_vien():
    return json.load(open(os.path.join(G.DATA, "qlda_noi_dung.json"), encoding="utf-8"))


def chon_nhom(info, LIB):
    """Nhóm việc áp dụng: mặc định của thư viện, cộng 'them_nhom', trừ 'bo_nhom'; hoặc lấy đúng 'nhom_viec' nếu khai báo."""
    if info.get("nhom_viec"):
        ds = [m for m in LIB["nhom"] if m["ma"] in info["nhom_viec"]]
    else:
        bo, them = set(info.get("bo_nhom") or []), set(info.get("them_nhom") or [])
        ds = [m for m in LIB["nhom"] if (m["mac_dinh"] or m["ma"] in them) and m["ma"] not in bo]
    return [m for m in ds if viec(m, info)]          # bỏ hết việc thì bỏ cả nhóm


def canh_bao(info, LIB):
    """Những điểm người lập phải tự xác nhận trước khi trình."""
    o = []
    for k, n in (("du_an", "tên dự án"), ("dia_diem", "địa điểm"), ("chu_dau_tu", "Chủ đầu tư"), ("hop_dong", "số, ngày hợp đồng"), ("pham_vi_hd", "điều, phụ lục phạm vi của hợp đồng")):
        if not info.get(k) or "…" in str(info.get(k)):
            o.append(f"Chưa có {n}.")
    ns = [x for x in info.get("nhan_su") or [] if x.get("nhom", "QLDA") == "QLDA"]
    if not ns:
        o.append("Chưa có danh sách nhân sự QLDA theo hợp đồng.")
    for x in ns:
        co = sum(b - a + 1 for a, b in x.get("thang") or [])
        if x.get("so_thang") and co != x["so_thang"]:
            o.append(f"{x.get('ho_ten') or x['chuc_danh']}: phân bổ {co} tháng, hợp đồng {x['so_thang']} tháng.")
    if ns and not all(x.get("ho_ten") and x.get("thang") for x in ns):
        o.append("Nhân sự QLDA chưa đủ họ tên hoặc tháng huy động.")
    tong = info.get("tong_thang")
    if tong and ns and all(x.get("thang") for x in ns):
        trong = [t for t in range(1, tong + 1) if not any(a <= t <= b for x in ns for a, b in x["thang"])]
        if trong:
            o.append("Tháng không có nhân sự QLDA: " + ", ".join(map(str, trong)) + ". Phân bổ lại hoặc thống nhất với CĐT.")
        g = [x for x in ns if "giám đốc" in x["chuc_danh"].lower()]
        if g:
            t2 = [t for t in range(1, tong + 1) if not any(a <= t <= b for a, b in g[0]["thang"])]
            if t2:
                o.append("Tháng không có Giám đốc QLDA: " + ", ".join(map(str, t2)) + ". Cần văn bản giao người điều hành thay.")
    md = LIB["chung"]["thoi_han"]; kh = info.get("thoi_han") or {}
    gy = [k for k in ("H_RFI", "H_BV", "H_TT_GS", "H_TT_QL", "H_TDOI", "H_QT", "H_BU", "H_NCR") if k not in kh]
    if gy:
        o.append("Thời hạn đang dùng mức gợi ý, phải đối chiếu hợp đồng: " + "; ".join(f"{TEN_HAN[k]}: {md[k]}" for k in gy) + ".")
    if info.get("uy_quyen", "Không") != "Không" and not info.get("van_ban_uy_quyen"):
        o.append("Có ủy quyền nhưng chưa ghi số văn bản ủy quyền.")
    return o


class DocQ(G.Doc):
    ma_bm = "VI"

    def part(self, title):
        p = super().part(title)
        self.n[1:] = [0, 0, 0]                     # mỗi phần đánh số mục lại từ 1
        return p

    def h_mau(self, txt):
        """Tiêu đề biểu mẫu: dùng mã biểu mẫu, không đánh số mục."""
        self.d.add_paragraph(txt, style="Heading 2"); self.heads.append((2, txt))

    def fill(self, t):
        t = super().fill(t)
        for k, v in self.info["_tok"].items():
            t = t.replace("{" + k + "}", v)
        return t

    def anh(self, png, w=16.0, chu_thich=None):
        p = self.d.add_paragraph(); p.alignment = A.CENTER
        p.paragraph_format.space_after = Pt(4); p.paragraph_format.keep_with_next = bool(chu_thich)
        p.add_run().add_picture(png, width=Cm(w))
        if chu_thich:
            self.p(chu_thich, i=True, align=A.CENTER, size=11.5, after=6)

    def bang(self, w, head, rows, tt=False, size=11, center=(), dam=None):
        if tt:
            rows = [[str(i)] + list(r) for i, r in enumerate(rows, 1)]; center = (0,) + tuple(center)
        dam = (1 if tt else 0) if dam is None else dam
        rows = [[({"text": self.fill(c), "b": True, "size": size} if j == dam else (self.fill(c) if c else "–")) if isinstance(c, str) else c for j, c in enumerate(r)] for r in rows]
        s = sum(w); w = [round(x * W / s) for x in w]; w[-1] += W - sum(w)
        t = K.data_table(self.d, w, head, rows, size=size, center_cols=center)
        for r in (t.rows[:-1] if len(rows) <= 8 else t.rows[:2]):      # bảng ngắn không cắt sang trang khác
            for c in r.cells:
                for p in c.paragraphs:
                    p.paragraph_format.keep_with_next = True
        self.p("", after=3)


def _phan1(D, nhom, LIB):
    f, C = D.info, LIB["chung"]
    D.part("Thông tin chung")
    D.h(2, "Dự án và gói thầu")
    pr = [("Tên dự án", f.get("du_an")), ("Địa điểm xây dựng", f.get("dia_diem")), ("Chủ đầu tư", f.get("chu_dau_tu")), ("Loại, cấp công trình", f.get("cap_ct")), ("Nguồn vốn", f.get("nguon_von")),
          ("Gói thầu", f.get("goi_thau")), ("Hợp đồng", f.get("hop_dong")), ("Giá trị hợp đồng", f.get("gia_tri")), ("Thời gian thực hiện", f.get("thoi_gian"))]
    K.meta_table(D.d, [(a, b) for a, b in pr if b], W, .3); D.p("", after=4)
    if f.get("quy_mo"):
        D.sub("Quy mô công trình:"); D.bullets(f["quy_mo"])
    for x in f.get("ghi_chu_du_an") or []:
        D.p(x)
    D.h(2, "Các bên tham gia")
    D.bang([2.6, 4, 2.6], ["Bên", "Đơn vị", "Vai trò"], [["Chủ đầu tư", f.get("chu_dau_tu", ""), "Quyết định, phê duyệt"], ["Tư vấn quản lý dự án", "Công ty Cổ phần TEXO Tư vấn và Đầu tư", "Điều phối, kiểm tra, kiến nghị"],
           ["Tư vấn giám sát", "Công ty Cổ phần TEXO Tư vấn và Đầu tư" if f["tvgs"] == "TEXO" else (f.get("tvgs_ten") or "Theo hợp đồng Chủ đầu tư ký"), "Giám sát, nghiệm thu"]] + (f.get("cac_ben") or []))
    D.h(2, "Giai đoạn áp dụng")
    D.p("Đề cương này dùng cho giai đoạn thực hiện dự án. Tại thời điểm TEXO bắt đầu thực hiện, dự án đã được phê duyệt và Chủ đầu tư đã hoặc đang ký hợp đồng với các nhà thầu. Công việc của TEXO bắt đầu từ rà soát hồ sơ đầu vào, điều kiện khởi công và kết thúc theo mốc nêu trong hợp đồng.")
    D.h(2, "Mục tiêu quản lý")
    D.bang([2.2, 7], ["Mục tiêu", "Kết quả cần đạt"], C["muc_tieu"])
    D.p("Kết quả của dự án phụ thuộc vào Chủ đầu tư, thiết kế, nhà thầu và TEXO. TEXO chịu trách nhiệm về chất lượng, thời hạn các sản phẩm tư vấn của mình.")
    D.h(2, "Căn cứ lập đề cương")
    D.sub("Hợp đồng và hồ sơ dự án:")
    D.bullets((["Hợp đồng " + f["hop_dong"] + " và các phụ lục."] if f.get("hop_dong") else []) + (f.get("can_cu_du_an") or ["Quyết định phê duyệt dự án, hồ sơ thiết kế được duyệt và các hợp đồng Chủ đầu tư đã ký."]))
    D.sub("Văn bản pháp luật chính:")
    PL = json.load(open(os.path.join(G.DATA, "phap_ly.json"), encoding="utf-8"))["hien_hanh"]
    vb = []
    if f.get("_gop"):              # bản gộp: một danh mục văn bản dùng chung cho cả hai phần
        vb = [x for x in PL if x.get("chi", "TVGS") == "TVGS"]
    for k in ([] if f.get("_gop") else C["can_cu"]) + (["22/2023/QH15"] if any(m["ma"] == "LUACHON" for m in nhom) else []):
        for x in PL:
            if k in x["ky_hieu"]:
                vb.append(x); break
    D.bang([3.2, 6], ["Văn bản", "Nội dung"], [[x["ky_hieu"], x["noi_dung"]] for x in G.DC.danh_muc(vb)], dam=9)
    D.p("Văn bản được sửa đổi, thay thế thì áp dụng bản mới nhất. Nội dung đề cương khác hợp đồng thì thực hiện theo hợp đồng.")


def viec(m, f):
    """Đầu việc của một nhóm: theo mức đề cương, đặc điểm dự án, trừ các việc người lập bỏ ('bo_viec' ghi đúng tên việc)."""
    bo = set(f.get("bo_viec") or [])
    muc = f.get("muc") or "Nâng cao"
    return [x for x in m["viec"] if x["v"] not in bo and (not x["nc"] or (x["nc"] == 1 and muc == "Nâng cao") or (isinstance(x["nc"], str) and f.get(x["nc"])))]


def _bieu_mau(m, f):
    return [b for b in m["bieu_mau"] if b not in (f.get("bo_bieu_mau") or [])]


def _phan2(D, nhom, LIB):
    f = D.info
    D.part("Phạm vi công việc")
    D.p(f"Phạm vi lấy theo {f.get('pham_vi_hd') or 'hợp đồng tư vấn quản lý dự án'}. Bảng dưới cụ thể hóa từng nhóm việc: nội dung, sản phẩm, thời điểm và người phụ trách.")
    dk = f.get("dan_chieu") or {}
    D.h(2, "Bảng đầu việc quản lý dự án")
    vt = {x.get("vai_tro"): x["chuc_danh"] for x in f.get("nhan_su", []) if x.get("vai_tro")}
    n = 0
    for m in nhom:
        n += 1
        D.sub(f"{n}. {m['ten']}" + (f" ({dk[m['ma']]})" if dk.get(m["ma"]) else ""))
        D.bang([.8, 3.8, 2.4, 1.7, 2.2], ["TT", "Công việc", "Sản phẩm", "Thời điểm", "Phụ trách"], [[f"{n}.{i}", x["v"], x["sp"], x["khi"], x["ai"]] for i, x in enumerate(viec(m, f), 1)], size=10.5, center=(0,), dam=9)
    D.p("Phụ trách ghi theo vai trò. Người đảm nhiệm từng vai trò nêu ở phần tổ chức thực hiện.", i=True, size=11.5)
    if f.get("viec_them"):
        D.sub("Việc khác theo hợp đồng:"); D.bullets(f["viec_them"])
    D.h(2, "Nội dung không thuộc phạm vi")
    kp = [r for r in LIB["chung"]["khong_pham_vi"] if not (r[0] == "Lựa chọn nhà thầu" and any(m["ma"] == "LUACHON" for m in nhom))]
    D.bang([2.4, 6.8], ["Nội dung", "Giải thích"], kp + (f.get("khong_pham_vi_them") or []))


def _phan3(D, nhom, LIB):
    f, C = D.info, LIB["chung"]
    D.part("Tổ chức thực hiện")
    D.h(2, "Sơ đồ tổ chức dự án")
    ns = f.get("nhan_su") or []
    q = [x for x in ns if x.get("nhom", "QLDA") == "QLDA"]; g = [x for x in ns if x.get("nhom") == "TVGS"]
    gd = next((x for x in q if "giám đốc" in x["chuc_danh"].lower()), None)
    dg = lambda x: (x.get("ngan") or x["chuc_danh"]) + (": " + x["ho_ten"] if x.get("ho_ten") else "")
    ben = f.get("so_do_ben") or [["Tư vấn thiết kế", ["Thiết kế, giám sát tác giả"]], ["Tư vấn khác", ["Thẩm tra, thí nghiệm, kiểm định, quan trắc"]], ["Nhà thầu thi công", ["Xây dựng, cơ điện, PCCC"]], ["Nhà cung cấp", ["Vật tư, thiết bị"]]]
    D.anh(so_do.to_chuc(f.get("chu_dau_tu") or "…", (gd or {}).get("ho_ten") or "Theo quyết định của Công ty", [dg(x) for x in q if x is not gd] or ["Chuyên gia xây dựng", "Chuyên gia cơ điện", "Chuyên gia kế hoạch, chi phí, hợp đồng"],
          f.get("so_do_tvgs") or [dg(x) for x in g] or ["TVGS trưởng", "Các giám sát viên"], [(a, b) for a, b in ben], None if f["tvgs"] == "TEXO" else (f.get("tvgs_ten") or "Theo hợp đồng riêng")), 15.8, "Sơ đồ tổ chức dự án")
    if f["tvgs"] == "TEXO":
        D.p("TEXO làm cả quản lý dự án và giám sát. Hai bộ phận có người phụ trách, hồ sơ và ý kiến riêng. TVGS xác nhận chất lượng, khối lượng trước. QLDA dùng kết quả đó để quản lý tiến độ, chi phí, hợp đồng. Không ai ký kiểm tra hồ sơ do chính mình lập.")
    D.h(2, "Nhân sự và nhiệm vụ")
    NV = {"GD": "Điều hành chung; đầu mối với Chủ đầu tư; phân việc; chủ trì họp; ký báo cáo, văn bản quản lý dự án", "XD": "Thiết kế, chất lượng, tiến độ phần xây dựng; an toàn chung; phối hợp TVGS xây dựng",
          "CD": "Thiết kế, tiến độ phần cơ điện, PCCC, thang máy; thiết bị đặt lâu ngày; chạy thử liên động", "KH": "Tiến độ tổng thể; hợp đồng, bảo lãnh; chi phí, thanh toán, phát sinh; rủi ro; quyết toán",
          "HS": "Ghi sổ, phân luồng, quét, lưu, giao nhận hồ sơ; theo dõi hạn xử lý; hồ sơ hoàn thành"}
    if q:
        D.bang([.6, 2.4, 2, 4.4], ["TT", "Vị trí", "Họ tên", "Nhiệm vụ"], [[x["chuc_danh"], x.get("ho_ten", ""), x.get("nhiem_vu") or NV.get(x.get("vai_tro"), "Theo phân công của Giám đốc QLDA")] for x in q], tt=True)
        if not any(x.get("vai_tro") == "HS" for x in q):
            D.p(f.get("phu_trach_ho_so") or "Việc quản lý hồ sơ do Giám đốc QLDA phân công một chuyên gia QLDA kiêm nhiệm và ghi tên trong thông báo bộ máy.")
    D.p("Thay đổi nhân sự được trình Chủ đầu tư chấp thuận theo hợp đồng trước khi thay.")
    if q and f.get("tong_thang") and all(x.get("thang") for x in q):
        D.h(2, "Kế hoạch huy động nhân sự")
        D.anh(so_do.nhan_su([(x.get("ho_ten") or "", x.get("ngan") or x["chuc_danh"], x["thang"]) for x in q], f["tong_thang"], [tuple(z) for z in f.get("moc_giai_doan") or []]), 15.8)
        D.p(f"Tổng cộng {sum(b - a + 1 for x in q for a, b in x['thang'])} tháng-người. Kế hoạch được điều chỉnh theo tiến độ thực tế khi Chủ đầu tư đồng ý.")
    D.h(2, "Phân công nhiệm vụ giữa các bên")
    ma = {m["ma"] for m in nhom}
    D.bang([.6, 1.9, 1.5, 1.9, 1.7, 1.5, 1.7], ["TT", "Công việc", "CĐT", "QLDA", "TVGS", "Thiết kế", "Nhà thầu"], [r[:6] for r in C["phan_cong"] if r[6] in ma], tt=True, size=10)
    D.h(2, "Thẩm quyền quyết định")
    uq = f.get("uy_quyen", "Không"); cot = {"Không": 1, "Một phần": 2, "Rộng": 3}[uq]
    D.p({"Không": "Hợp đồng không ủy quyền cho TEXO ký thay Chủ đầu tư. Thẩm quyền thực hiện như sau:", "Một phần": f"Chủ đầu tư ủy quyền một phần theo {f.get('van_ban_uy_quyen') or 'văn bản ủy quyền'}. Thẩm quyền thực hiện như sau:",
         "Rộng": f"Chủ đầu tư ủy quyền theo {f.get('van_ban_uy_quyen') or 'văn bản ủy quyền'}. Thẩm quyền thực hiện như sau:"}[uq])
    D.bang([.6, 5, 3.8], ["TT", "Công việc", "Thẩm quyền"], [[r[0], C["tq_nghia"][r[cot]]] for r in C["tham_quyen"]], tt=True, dam=9)
    D.h(2, "Nguyên tắc phối hợp")
    D.bang([2.4, 6.8], ["Nguyên tắc", "Cách thực hiện"], C["nguyen_tac"])
    D.h(2, "Xử lý vướng mắc và ý kiến khác nhau")
    D.bang([.8, 3, 4.2, 1.7], ["Mức", "Tính chất", "Cách xử lý", "Thời hạn"], C["vuong_mac"], center=(0,))
    D.p("Khi các bên khác ý kiến, TEXO ghi đủ ý kiến từng bên, yêu cầu nêu căn cứ, tổ chức họp và trình Chủ đầu tư phương án kèm phân tích ưu điểm, nhược điểm. Trong khi chờ quyết định, các phần việc không liên quan vẫn tiếp tục.")


def _phan4(D, nhom, LIB):
    f = D.info
    D.part("Nội dung và cách thực hiện")
    for m in nhom:
        D.h(2, m["ten"])
        D.p(m["muc_tieu"])
        for x in m["noi_dung"]:
            dk = x.get("dk")
            if dk == "tvgs_ngoai" and f["tvgs"] == "TEXO" or dk == "noxh" and not f.get("noxh"):
                continue
            D.h(3, x["h"])
            if x.get("p"):
                D.p(x["p"])
            if x.get("b"):
                D.bullets(x["b"])
            if x.get("t"):
                D.bang(x["t"]["w"], x["t"]["head"], x["t"]["rows"], size=10.5, dam=9 if m["ma"] == "THANHTOAN" else 0)
        for q in m["quy_trinh"]:
            D.h(3, q["ten"])
            D.anh(so_do.luu_do(q["buoc"]), 15.2)
            D.bang([.95, 1.4, 5.2, 1.9], ["Bước", "Người làm", "Cách làm", "Thời hạn"], [[so_do.TEN[b["ai"]], b["cach"], b["han"]] for b in q["buoc"]], tt=True, size=10.5)
        if m["quy_trinh"] and any(b["han"].startswith("{H") for q in m["quy_trinh"] for b in q["buoc"]):
            D.p("Thời hạn tính từ khi nhận đủ hồ sơ hợp lệ.", i=True, size=11.5)
        if m["kiem_soat"]:
            D.h(3, "Điểm kiểm soát"); D.bullets([x for x in m["kiem_soat"] if f["tvgs"] == "TEXO" or "cùng thuộc TEXO" not in x])
        if _bieu_mau(m, f):
            D.p("Biểu mẫu sử dụng: " + ", ".join(_bieu_mau(m, f)) + " (Phần " + D.ma_bm + ").", size=12)


def _phan5(D, nhom, LIB):
    f, C = D.info, LIB["chung"]
    D.part("Kế hoạch triển khai, họp và báo cáo")
    D.h(2, "Kế hoạch theo giai đoạn")
    D.bang([2.2, 2, 5], ["Giai đoạn", "Thời gian", "Việc chính của QLDA"], f.get("giai_doan") or C["giai_doan"])
    D.h(2, "Công việc hoàn thành trong tháng đầu")
    D.bang([.6, 5.6, 1.6, 2], ["TT", "Sản phẩm", "Hạn", "Phụ trách"], [
        ["Văn bản thông báo bộ máy, nhiệm vụ, quyền hạn", "Tuần 1", "Giám đốc QLDA"], ["Biên bản giao nhận hồ sơ, danh mục hồ sơ thiếu", "Tuần 2", "Phụ trách hồ sơ"], ["Họp khởi động, danh bạ, quy định hồ sơ và biểu mẫu", "Tuần 2", "Giám đốc QLDA"],
        ["Bảng theo dõi gói thầu, hợp đồng, bảo lãnh", "Tuần 3", "Chuyên gia kế hoạch, chi phí, hợp đồng"], ["Quy định quản lý chất lượng, kế hoạch an toàn chung", "Tuần 4", "Chuyên gia xây dựng"], ["Tiến độ tổng thể, bảng kế hoạch chi phí, sổ rủi ro", "Tuần 4", "Chuyên gia kế hoạch, chi phí, hợp đồng"]], tt=True, dam=9)
    D.h(2, "Chế độ báo cáo")
    D.bang([2, 3, 4.2], ["Báo cáo", "Hạn nộp", "Nội dung"], f.get("bao_cao") or C["bao_cao"])
    if f.get("_gop"):
        D.p("TVGS lập phần chất lượng, khối lượng, an toàn trong các báo cáo trên. QLDA tổng hợp phần tiến độ, hợp đồng, chi phí. Khi kết thúc, TVGS lập báo cáo hoàn thành công tác giám sát theo mẫu của Nghị định số 207/2026/NĐ-CP.")
    D.h(2, "Chế độ họp")
    D.bang([2.2, 1.7, 2.6, 2.7], ["Cuộc họp", "Định kỳ", "Chủ trì", "Thành phần"], f.get("hop") or [["Giao ban công trường", "Hằng tuần", "Giám đốc QLDA", "TVGS, nhà thầu, thiết kế khi cần"], ["Điều phối thiết kế, cơ điện", "Hằng tuần hoặc khi cần", "Chuyên gia QLDA", "Thiết kế, TVGS, nhà thầu liên quan"], ["Họp với Chủ đầu tư", "Hằng tháng", "Chủ đầu tư hoặc Giám đốc QLDA", "Lãnh đạo TEXO, TVGS trưởng"], ["Họp đột xuất", "Khi có việc", "Theo yêu cầu", "Bên liên quan"]])
    D.h(2, "Bảo đảm chất lượng dịch vụ của TEXO")
    D.bullets(["Báo cáo, văn bản quan trọng có người lập và người kiểm tra khác nhau.", "Công ty TEXO kiểm tra việc thực hiện hợp đồng tại công trường theo kế hoạch và khi Chủ đầu tư yêu cầu.",
               "Hằng tháng Giám đốc QLDA rà lại các hạn trả lời hồ sơ. Việc trễ do TEXO được nêu nguyên nhân và cách khắc phục trong báo cáo."])


def _phan6(D, nhom, LIB):
    f = D.info
    D.part("Biểu mẫu")
    D.p("Biểu mẫu dưới đây là mẫu đề nghị, áp dụng sau khi Chủ đầu tư đồng ý tại họp khởi động." + ("" if f.get("_gop") else " Biểu mẫu nghiệm thu theo quy định về quản lý chất lượng nằm trong đề cương giám sát."))
    dung = {b for m in nhom for b in _bieu_mau(m, f)}
    if not dung:
        D.p("Các biểu mẫu quản lý dự án được thống nhất tại họp khởi động.")
    ma = {m["ma"] for m in nhom}
    for b in LIB["bieu_mau"]:
        if b["ma"] not in dung:
            continue
        D.h_mau(f"{b['ma']}. {b['ten']}")
        if b["loai"] == "bang":
            D.bang(b["w"], b["head"], [[str(i)] + [" "] * (len(b["head"]) - 1) for i in range(1, b["trong"] + 1)], size=10.5, center=(0,), dam=9)
        elif b["loai"] == "kiem":
            D.bang(b["w"], b["head"], [[str(i), r] + [" "] * (len(b["head"]) - 2) for i, r in enumerate(b["rows"], 1)], size=10.5, center=(0,), dam=9)
            for c in b.get("cuoi", []):
                D.p(c, after=2)
        elif b["loai"] == "phieu":
            D.bang([3.4, 5.8], ["Mục", "Nội dung"], [[a, c or " "] for a, c in b["rows"]], size=11)
        elif b["loai"] == "dan":
            D.bullets(b["rows"])
        elif b["loai"] == "ruiro":
            rr = [r for r in LIB["chung"]["rui_ro"] if r[4] in ma or (r[4] in ("ham", "noxh") and f.get(r[4]))]
            D.bang(b["w"], b["head"], [r[:4] + [" "] for r in rr], tt=True, size=10.5, dam=9)


def chuan_bi(info, LIB):
    """Điền mặc định, chọn nhóm việc, thời hạn. Trả (thông tin, nhóm việc)."""
    f = dict(info)
    if isinstance(f.get("ngay"), str) and f["ngay"]:
        f["ngay"] = dt.date.fromisoformat(f["ngay"])
    f["ngay"] = f.get("ngay") or dt.date.today()
    f.setdefault("tvgs", "TEXO"); f["muc"] = f.get("muc") or "Nâng cao"
    tok = dict(LIB["chung"]["thoi_han"]); tok.update(f.get("thoi_han") or {})
    tok["VD_MA"] = f"{f['ngay']:%y%m%d}.{f.get('ma_du_an') or 'DA'}.TEXO.BC.001.0 là báo cáo số 001 của TEXO, phát hành lần đầu"
    f["_tok"] = tok
    return f, chon_nhom(f, LIB)


def mo_dau(D, viet_tat, ten_tat, dau_trang, loai):
    """Khổ giấy, bìa, trang phê duyệt, mục lục, viết tắt; mở phần thân có đầu trang, chân trang TEXO."""
    f, d = D.info, D.d
    s0 = d.sections[0]
    s0.page_width, s0.page_height = Twips(11906), Twips(16838)
    s0.left_margin, s0.right_margin, s0.top_margin, s0.bottom_margin = Twips(1701), Twips(1134), Twips(1134), Twips(1134)
    f["nguoi_ky_tvgs"] = (f.get("nguoi_ky") or {}).get("texo") or f.get("nguoi_ky_tvgs") or ""
    G._cover(D, approval=False); G._cover(D, approval=True)      # cùng mẫu bìa, tờ lót với đề cương TVGS
    G._toc(D); G.Doc.page_break(D)
    D.p("TỪ NGỮ VIẾT TẮT", align=A.CENTER, b=True, size=13.5, after=6)
    D.bang([2.2, 6.8], ["Viết tắt", "Diễn giải"], viet_tat)
    K.ORG["dept"] = ten_tat
    sec = d.add_section(WD_SECTION.NEW_PAGE)
    K.setup_section(sec, "A4P", dau_trang, G.ten_dau_trang(f), G.chan_trang(loai, f))
    s0.header.is_linked_to_previous = False; s0.footer.is_linked_to_previous = False


def ket_thuc(D, tieu_de, out):
    f, d = D.info, D.d
    G.doi_so_hieu(D)
    D.heads = [h for h in D.heads if h[0] <= 2]    # mục lục hai cấp cho gọn
    for i in d.element.body.iter(G.qn("w:instrText")):
        if "TOC" in (i.text or ""):
            i.text = i.text.replace("1-3", "1-2")
    G._fill_toc(D)
    d.core_properties.title = tieu_de + " – " + (f.get("du_an") or ""); d.core_properties.author = "Công ty Cổ phần TEXO Tư vấn và Đầu tư"
    G.luu_word(d, out, D.muc_luc)


def lap(info, out):
    LIB = thu_vien()
    f, nhom = chuan_bi(info, LIB)
    f["_bia"] = {"ten": "TƯ VẤN QUẢN LÝ DỰ ÁN", "vai_tro": "TƯ VẤN QLDA", "ky": "ĐẠI DIỆN TƯ VẤN QUẢN LÝ DỰ ÁN"}
    D = DocQ(f, f["muc"])
    mo_dau(D, LIB["chung"]["viet_tat"], "TƯ VẤN QUẢN LÝ DỰ ÁN", "ĐỀ CƯƠNG TƯ VẤN QUẢN LÝ DỰ ÁN", "Đề cương QLDA")
    for fn in (_phan1, _phan2, _phan3, _phan4, _phan5, _phan6):
        fn(D, nhom, LIB)
    ket_thuc(D, "Đề cương tư vấn quản lý dự án", out)
    return nhom, canh_bao(f, LIB)
