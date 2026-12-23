# -*- coding: utf-8 -*-
"""Gói QLDA và TVGS: một bộ thông tin dự án → hai đề cương riêng (mặc định) hoặc một tập gộp.
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư.

Thông tin dùng chung (dự án, địa điểm, hợp đồng, CĐT, quy mô, báo cáo, người ký) khai một lần ở mức ngoài.
Riêng giám sát khai trong khóa "giam_sat" (loại công trình, số tầng, móng, kết cấu, hạng mục, nhân sự…)."""
import datetime as dt

from . import generator as G
from . import qlda as Q

TVGS, QLDA, CA_HAI = "TVGS", "QLDA", "CA_HAI"
TEXO = "Công ty Cổ phần TEXO Tư vấn và Đầu tư"
CHUNG = ("du_an", "ten_ngan", "dia_diem", "chu_dau_tu", "hop_dong", "nguon_von", "ngay", "noi_lap", "bao_cao")


def tach_tvgs(info):
    """Thông tin cho đề cương TVGS. File kiểu cũ (không có 'giam_sat') dùng nguyên."""
    if "giam_sat" not in info:
        f = dict(info)
    else:
        f = {k: info[k] for k in CHUNG if info.get(k)}
        f.update({k: v for k, v in info["giam_sat"].items() if v not in ("", None, [])})
        f.setdefault("goi_thau", "Tư vấn giám sát thi công xây dựng và lắp đặt thiết bị")
        f.setdefault("thoi_gian", info.get("tong_thang") or "")
        f.setdefault("mo_ta_quy_mo", "\n".join(info.get("quy_mo") or []))
        f.setdefault("nguoi_ky_tvgs", (info.get("nguoi_ky") or {}).get("texo", ""))
        ben = [(b[0], b[1]) for b in info.get("cac_ben") or [] if not b[0].startswith("Nhà thầu")]
        f.setdefault("cac_ben", ([("Tư vấn quản lý dự án", TEXO)] if info.get("loai") == CA_HAI else []) + ben)
    if isinstance(f.get("ngay"), str) and f["ngay"]:
        f["ngay"] = dt.date.fromisoformat(f["ngay"])
    f["ngay"] = f.get("ngay") or dt.date.today()
    return f


def chon_tvgs(info, mau=None):
    """(thông tin, mẫu, hạng mục, nhân sự) của đề cương TVGS; phần bỏ trống dùng gợi ý theo quy mô."""
    f = tach_tvgs(info)
    mau = mau or f.get("mau") or G.de_xuat_muc_mau(f)[0]
    hm = f.get("hang_muc") or G.de_xuat_hang_muc(f)
    return f, mau, hm, f.get("nhan_su") or G.de_xuat_nhan_su(f, hm, mau)


def _so_do_tvgs(ns):
    """Các dòng ô TVGS trong sơ đồ tổ chức: trưởng đoàn và số người theo chuyên môn."""
    t = next((x for x in ns if "trưởng" in x["chuc_danh"].lower() and "phó" not in x["chuc_danh"].lower()), None)
    dem = {}
    for x in ns:
        if x is t:
            continue
        c = x["chuc_danh"].lower()
        k = "an toàn" if "an toàn" in c else "cơ điện" if "cơ điện" in c or "mep" in c else "xây dựng" if "xây dựng" in c else "khác"
        dem[k] = dem.get(k, 0) + 1
    return ["TVGS trưởng" + (": " + t["ho_ten"] if t and t.get("ho_ten") else "")] + ([", ".join(f"{k} {v:02d}" for k, v in dem.items()).capitalize()] if dem else [])


def _cho_qlda(info, ns_gs):
    f = dict(info)
    f["tvgs"] = "TEXO"
    f.setdefault("so_do_tvgs", _so_do_tvgs(ns_gs))
    t = next((x for x in ns_gs if "trưởng" in x["chuc_danh"].lower()), {})
    f.setdefault("tvgs_truong", t.get("ho_ten", ""))
    return f


class DocGop(Q.DocQ):
    """Tài liệu gộp: tiêu đề phần do bản gộp đặt; bỏ được mục trùng (cắt nguyên mục, đánh số lại)."""
    ma_bm = "E"

    def __init__(self, info, level):
        self.bo, self._cat, self._cam_phan, self._doi = set(), None, False, {}
        super().__init__(info, level)

    def phan(self, ma, ten):
        self._het_cat()
        if ma != "A":
            G.Doc.page_break(self)
        txt = f"PHẦN {ma}. {ten.upper()}"
        p = self.d.add_paragraph(txt, style="Heading 1"); p.alignment = Q.A.CENTER
        self.heads.append((1, txt)); self.n = [0, 0, 0, 0]

    def part(self, title):
        self._het_cat()

    def page_break(self):
        if not self._cam_phan:          # phần giám sát nằm trong một phần, không ngắt trang giữa chừng
            super().page_break()

    def h(self, lv, title):
        if self._cat and lv <= self._cat[0]:
            self._het_cat()
        if not self._cat and (lv, title) in self.bo:
            self._cat = (lv, len(self.d.element.body) - 1, len(self.heads), list(self.n))
        super().h(lv, DOI_TEN.get(title, title) if lv == 2 else title)

    def _het_cat(self):
        if self._cat:
            _, tu, nh, n = self._cat
            b = self.d.element.body
            for el in list(b)[tu:-1]:
                b.remove(el)
            self.heads, self.n, self._cat = self.heads[:nh], n, None

    def fill(self, t):
        t = super().fill(t)
        for a, b in self._doi.items():
            t = t.replace(a, b)
        return t


# Mục của đề cương TVGS đã có ở phần dùng chung của bản gộp
BO_TRUNG = {(2, "Mục tiêu của đề cương"), (2, "Thông tin dự án, gói thầu"), (2, "Quy mô và giải pháp thiết kế chính"),
            (3, "Văn bản quy phạm pháp luật"), (3, "Hồ sơ pháp lý của gói thầu"),
            (3, "Chế độ báo cáo"), (3, "Thời hạn nộp báo cáo"), (3, "Tổ chức các cuộc họp")}


# Tên mục phải rõ nghĩa khi hai phần nằm chung một tập
DOI_TEN = {"Dự án và gói thầu": "Thông tin dự án, gói thầu và quy mô công trình", "Chế độ báo cáo": "Chế độ và thời hạn nộp báo cáo",
           "Chế độ họp": "Tổ chức các cuộc họp",
           "Chế độ báo cáo và tổ chức các cuộc họp": "Trao đổi thông tin và hồ sơ giám sát", "Nguyên tắc áp dụng": "Đề cương giám sát chi tiết các công tác: nguyên tắc áp dụng"}


def lap_gop(info, out, mau=None):
    """Một tập: A Thông tin chung và tổ chức · B QLDA · C Giám sát · D Kế hoạch, họp, báo cáo · E Biểu mẫu."""
    fg, mau, hm, ns = chon_tvgs(info, mau)
    LQ = Q.thu_vien()
    f, nhom = Q.chuan_bi(_cho_qlda(info, ns), LQ)
    if not f.get("thoi_gian") and fg.get("thoi_gian"):
        f["thoi_gian"] = f"{fg['thoi_gian']} tháng"
    if not f.get("cap_ct") and fg.get("loai_ct"):
        f["cap_ct"] = f"{fg['loai_ct']}; cấp {fg.get('cap_ct') or '…'}"
    f.setdefault("cac_ben", [])                    # các bên của phần QLDA có cách ghi riêng, không lấy theo phần giám sát
    for k, v in fg.items():
        f.setdefault(k, v)
    f["_gop"], f["_staff"] = True, ns
    f["_bia"] = {"ten": "TƯ VẤN QUẢN LÝ DỰ ÁN VÀ TƯ VẤN GIÁM SÁT", "co": 16, "vai_tro": "ĐƠN VỊ TƯ VẤN", "ky": "ĐẠI DIỆN ĐƠN VỊ TƯ VẤN"}
    LG = {m["id"]: m for m in G.load("thu_vien_hang_muc.json")["hang_muc"]}
    D = DocGop(f, mau)
    vt = LQ["chung"]["viet_tat"] + [["TVTK", "Tư vấn thiết kế"], ["NT", "Nhà thầu thi công xây dựng"], ["BQLDA", "Ban quản lý dự án của Chủ đầu tư"],
         ["HSTK, BPTC", "Hồ sơ thiết kế; biện pháp thi công"], ["ATLĐ, VSMT", "An toàn lao động; vệ sinh môi trường"], ["ITP", "Kế hoạch kiểm tra và thí nghiệm"],
         ["MIR, WIR", "Yêu cầu nghiệm thu vật liệu; yêu cầu nghiệm thu công việc"], ["NCR", "Phiếu không phù hợp"], ["RFI", "Phiếu yêu cầu làm rõ thiết kế"]]
    Q.mo_dau(D, vt, "TƯ VẤN QLDA VÀ GIÁM SÁT", "ĐỀ CƯƠNG TƯ VẤN QLDA VÀ TVGS", "Đề cương QLDA và TVGS")
    D.phan("A", "Thông tin chung và tổ chức thực hiện"); Q._phan1(D, nhom, LQ); Q._phan3(D, nhom, LQ)
    D.phan("B", "Quản lý dự án"); Q._phan2(D, nhom, LQ); Q._phan4(D, nhom, LQ)
    D.phan("C", "Giám sát thi công xây dựng")
    D.bo, D._doi, D._cam_phan = BO_TRUNG, {"Phần III": "Phần C"}, True
    f["cac_ben"] = fg.get("cac_ben") or []
    if (f.get("_ai") or {}).get("dac_diem") or (f.get("_ai") or {}).get("trong_tam"):
        D.h(2, "Đặc điểm công trình và trọng tâm giám sát"); G.trong_tam(D, f["_ai"])
    G._phan_1(D, hm, LG, G.load("phap_ly.json")); D._het_cat()
    G._phan_2(D, hm); D._het_cat()
    G._phan_3(D, hm, LG)
    D.bo = set()
    D.phan("D", "Kế hoạch triển khai, họp và báo cáo"); Q._phan5(D, nhom, LQ)
    D.phan("E", "Biểu mẫu"); Q._phan6(D, nhom, LQ)
    D.h_mau("Biểu mẫu giám sát, nghiệm thu"); G._phan_4(D)
    Q.ket_thuc(D, "Đề cương tư vấn quản lý dự án và tư vấn giám sát", out)
    return dict(nhom=nhom, mau=mau, hang_muc=hm, nhan_su=ns, canh_bao=Q.canh_bao(f, LQ))


def lap_hai(info, out_qlda, out_tvgs, mau=None):
    """Hai tập từ một bộ thông tin."""
    fg, mau, hm, ns = chon_tvgs(info, mau)
    nhom, cb = Q.lap(_cho_qlda(info, ns), out_qlda)
    G.generate(fg, mau, hm, ns, out_tvgs)
    return dict(nhom=nhom, mau=mau, hang_muc=hm, nhan_su=ns, canh_bao=cb)
