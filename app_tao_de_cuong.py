# -*- coding: utf-8 -*-
"""App 1 – TẠO ĐỀ CƯƠNG TVGS, QLDA hoặc cả hai theo khung chuẩn TEXO.
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư.
Chạy: streamlit run app_tao_de_cuong.py
"""
import datetime as dt
import hashlib
import json
import os
import tempfile

import pandas as pd
import streamlit as st

from core import ai as AI, checker, doi_chieu_kho as DC, generator as G, gop, nhap_lieu as N, qlda as Q, qlda_checker as QC, ui

TITLE = "Tạo đề cương TVGS, QLDA"
ui.setup(TITLE, "📝")
ui.gate(TITLE, "Lập đề cương TVGS, QLDA theo quy mô công trình và phạm vi hợp đồng")
ui.header(TITLE, "Phòng Kỹ thuật · Giám sát theo quy mô công trình, quản lý dự án theo phạm vi hợp đồng · Căn cứ pháp lý 2026")
if "_ky_nap" in st.session_state:                  # người ký lấy từ file thông tin vừa mở
    st.session_state["nguoi_ky_tvgs"] = st.session_state.pop("_ky_nap")
CFG = ui.sidebar(kiem_tra=False)

LIB = G.load("thu_vien_hang_muc.json")["hang_muc"]
LIBD = {m["id"]: m for m in LIB}
LQ = Q.thu_vien()
NHOM = ["Chung", "Nền móng", "Kết cấu", "Hoàn thiện", "Cơ điện (MEP)", "Hạ tầng", "Công trình xử lý nước thải", "Chuyên đề"]
# Danh sách Trung tâm chỉ dùng nội bộ, KHÔNG in ra đề cương
TRUNG_TAM = [f"Trung tâm Tư vấn {i:02d}" for i in (1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 18, 19)] + ["Phòng/đơn vị khác"]
DOCX = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
LOAI = {"Giám sát (TVGS)": gop.TVGS, "Quản lý dự án (QLDA)": gop.QLDA, "Cả QLDA và TVGS": gop.CA_HAI}

# ---------------------------------------------------------------- mở lại thông tin đã lưu
with st.expander("Mở lại thông tin dự án đã lưu", expanded=False):
    up = st.file_uploader("Chọn file thông tin (.json) đã tải về từ lần nhập trước", type=["json"], key="file_tt")
    if up is not None:
        raw = up.getvalue()
        ma = hashlib.md5(raw).hexdigest()[:8]
        if st.session_state.get("_ma_tt") != ma:
            try:
                d = json.loads(raw.decode("utf-8-sig"))
                assert isinstance(d, dict)
            except Exception:
                st.error("File không đọc được. Chọn đúng file .json tải về từ app này.")
            else:
                st.session_state["_ma_tt"], st.session_state["_tt"] = ma, d
                st.session_state.pop("out", None)
                if (d.get("nguoi_ky") or {}).get("texo"):
                    st.session_state["_ky_nap"] = d["nguoi_ky"]["texo"]
                st.rerun()
        else:
            st.success("Đã nạp thông tin. Kiểm tra lại từng bước trước khi tạo đề cương.")
T0 = st.session_state.get("_tt") or {}
G0 = T0.get("giam_sat") or (T0 if T0.get("loai", gop.TVGS) == gop.TVGS else {})
V = st.session_state.get("_ma_tt", "0")            # đổi khóa ô nhập khi nạp file khác


def k(ten):
    return f"{ten}_{V}"


def chi_so(ds, x, md=0):
    return ds.index(x) if x in ds else md


# ---------------------------------------------------------------- chọn loại
st.markdown("**Loại đề cương**")
c1, c2 = st.columns([1.6, 1.4])
ten_loai = c1.radio("Loại đề cương", list(LOAI), index=chi_so(list(LOAI.values()), T0.get("loai")), horizontal=True, label_visibility="collapsed", key=k("loai"))
loai = LOAI[ten_loai]
co_gs, co_ql = loai != gop.QLDA, loai != gop.TVGS
mot_tap = False
if loai == gop.CA_HAI:
    mot_tap = c2.radio("Cách xuất", ["Hai tập riêng", "Một tập gộp"], index=1 if T0.get("gop") else 0, horizontal=True, label_visibility="collapsed", key=k("gop")) == "Một tập gộp"
    st.caption("Nên dùng hai tập riêng để dễ duyệt, dễ sửa. Chọn một tập khi hợp đồng hoặc Chủ đầu tư yêu cầu.")
if co_ql:
    st.caption("Phần QLDA chỉ dùng cho giai đoạn thực hiện dự án: dự án đã được phê duyệt, Chủ đầu tư đã hoặc đang ký hợp đồng với nhà thầu.")

# ---------------------------------------------------------------- bước 1
buoc = 1
st.markdown(f"**Bước {buoc} – Thông tin dự án, gói thầu**")
c1, c2 = st.columns(2)
du_an = c1.text_input("Tên dự án *", T0.get("du_an", ""), key=k("du_an"))
cong_trinh = c2.text_input("Công trình", G0.get("cong_trinh", ""), key=k("cong_trinh")) if co_gs else ""
GT = {gop.TVGS: "Tư vấn giám sát thi công xây dựng và lắp đặt thiết bị", gop.QLDA: "Tư vấn quản lý dự án",
      gop.CA_HAI: "Tư vấn quản lý dự án; Tư vấn giám sát thi công xây dựng và lắp đặt thiết bị"}[loai]
goi_thau = c1.text_input("Gói thầu", T0.get("goi_thau") or GT, key=k("goi_thau_" + loai))
dia_diem = c2.text_input("Địa điểm xây dựng", T0.get("dia_diem", ""), key=k("dia_diem"), help="Lấy theo hợp đồng. Tên dự án có thể nhắc nhiều ô đất hơn nơi xây dựng.")
cdt = c1.text_input("Chủ đầu tư *", T0.get("chu_dau_tu", ""), key=k("cdt"))
dd_cdt = c2.text_input("Đại diện Chủ đầu tư / BQLDA (nếu có)", G0.get("dai_dien_cdt", ""), key=k("dd_cdt")) if co_gs else ""
hop_dong = c1.text_input("Hợp đồng tư vấn (số, ngày)", T0.get("hop_dong", ""), placeholder="số …/2026/HĐTV ngày …", key=k("hop_dong"))
nguon_von = c2.text_input("Nguồn vốn", T0.get("nguon_von", ""), key=k("nguon_von"))
c3, c4, c5, c6 = st.columns(4)
tt = c3.selectbox("Đơn vị lập (nội bộ, không in ra)", TRUNG_TAM, index=8, key=k("tt"),
                  help="Chỉ để quản lý nội bộ. Đề cương phát hành cho Chủ đầu tư chỉ mang tên Công ty Cổ phần TEXO Tư vấn và Đầu tư.")
tvgs_truong = c4.text_input("TVGS trưởng", G0.get("tvgs_truong", ""), key=k("tvgs_truong")) if co_gs else ""
thang0 = N.so(T0.get("tong_thang") or G0.get("thoi_gian") or 0) or 12
tong_thang = c5.number_input("Thời gian thực hiện (tháng)", 0, 120, min(thang0, 120), key=k("tong_thang"))
try:
    ngay0 = dt.date.fromisoformat(str(T0.get("ngay"))[:10])
except ValueError:
    ngay0 = dt.date.today()
ngay = c6.date_input("Tháng lập đề cương", ngay0, key=k("ngay"))
ten_ngan = st.text_input("Tên ngắn của dự án (in ở đầu trang và tên file)", T0.get("ten_ngan") or G0.get("ten_ngan", ""), help="Để trống thì in đủ tên dự án.", key=k("ten_ngan"))
qm0 = "\n".join(T0["quy_mo"]) if T0.get("quy_mo") else G0.get("mo_ta_quy_mo", "")
mo_ta = st.text_area("Quy mô, công năng (mỗi dòng một ý, đưa nguyên vào mục Quy mô)", qm0, height=100, key=k("mo_ta"))
ben0 = "\n".join(" | ".join(str(y) for y in x if y) for x in T0.get("cac_ben") or G0.get("cac_ben") or [])
ben_txt = st.text_area("Các bên tham gia khác (mỗi dòng: Vai trò | Tên đơn vị | Công việc)", ben0, height=80, key=k("ben"),
                       placeholder="Tư vấn thiết kế | Công ty … | Thiết kế, giám sát tác giả\nTư vấn thẩm tra | Công ty … | Thẩm tra thiết kế")
ben = N.cac_ben(ben_txt)

loi = []
# ---------------------------------------------------------------- phần QLDA
ql = {}
if co_ql:
    buoc += 1
    st.markdown(f"**Bước {buoc} – Hợp đồng và thẩm quyền của QLDA**")
    c1, c2 = st.columns(2)
    ql["pham_vi_hd"] = c1.text_input("Điều, phụ lục ghi phạm vi QLDA", T0.get("pham_vi_hd", ""), placeholder="Phụ lục …, mục … của hợp đồng", key=k("pham_vi_hd"))
    ql["gia_tri"] = c2.text_input("Giá trị hợp đồng (ghi đúng số trong hợp đồng)", T0.get("gia_tri", ""), placeholder="… đồng, đã gồm thuế GTGT", key=k("gia_tri"))
    ql["gia_tri_so"] = N.so_tien(ql["gia_tri"])
    ql["thoi_gian"] = c1.text_input("Thời gian thực hiện, mốc bắt đầu", str(T0.get("thoi_gian") or "") if loai != gop.TVGS and "nhan_su" in T0 else "", placeholder="… tháng kể từ ngày …", key=k("thoi_gian"))
    ql["cap_ct"] = c2.text_input("Loại, cấp công trình", str(T0.get("cap_ct") or "") if co_ql and T0.get("loai") != gop.TVGS else "", placeholder="Loại công trình …; cấp …", key=k("cap_ct_ql"))
    c1, c2, c3 = st.columns([1, 2, 1.2])
    UQ = ["Không", "Một phần", "Rộng"]
    ql["uy_quyen"] = c1.selectbox("Mức ủy quyền của CĐT", UQ, index=chi_so(UQ, T0.get("uy_quyen")), key=k("uy_quyen"), help="Quyết định bảng thẩm quyền trong đề cương. Chọn theo hợp đồng hoặc văn bản ủy quyền.")
    ql["van_ban_uy_quyen"] = c2.text_input("Văn bản ủy quyền (số, ngày)", T0.get("van_ban_uy_quyen", ""), disabled=ql["uy_quyen"] == "Không", key=k("vb_uq"))
    MUC = ["Nâng cao", "Cơ bản"]
    ql["muc"] = c3.selectbox("Mức chi tiết phần QLDA", MUC, index=chi_so(MUC, T0.get("muc")), key=k("muc"), help="Cơ bản bỏ đường cong khối lượng và quản lý BIM.")
    c1, c2, c3, c4 = st.columns([1, 1, 1.2, 1.6])
    ql["noxh"] = c1.checkbox("Có nhà ở xã hội", bool(T0.get("noxh")), key=k("noxh"), help="Thêm việc tách chi phí nhà ở xã hội.")
    ql["ham"] = c2.checkbox("Có tầng hầm, hố đào sâu", bool(T0.get("ham")), key=k("ham"), help="Thêm rủi ro hố đào, công trình lân cận.")
    if loai == gop.QLDA:
        ql["tvgs"] = "TEXO" if c3.radio("Đơn vị giám sát", ["TEXO", "Đơn vị khác"], index=1 if T0.get("tvgs") == "Khác" else 0, horizontal=True, key=k("tvgs")) == "TEXO" else "Khác"
        if ql["tvgs"] == "Khác":
            ql["tvgs_ten"] = c4.text_input("Tên đơn vị giám sát", T0.get("tvgs_ten", ""), key=k("tvgs_ten"))

    buoc += 1
    st.markdown(f"**Bước {buoc} – Đầu mục quản lý dự án** (chọn đúng việc hợp đồng giao)")
    st.caption("Bỏ chọn cả nhóm thì đề cương không có nhóm đó. Bỏ chọn từng việc thì việc đó không vào bảng đầu việc.")
    chon0 = {m["ma"] for m in Q.chon_nhom(T0 if "nhan_su" in T0 or "bo_nhom" in T0 else {}, LQ)}
    bo_viec0, dan0 = set(T0.get("bo_viec") or []), T0.get("dan_chieu") or {}
    nhom_chon, bo_viec, dan_chieu = [], [], {}
    cols = st.columns(2)
    for i, m in enumerate(LQ["nhom"]):
        with cols[i % 2].container(border=True):
            on = st.checkbox(f"**{m['ten']}**", m["ma"] in chon0, key=k("nhom_" + m["ma"]))
            if on:
                ds = [x["v"] for x in Q.viec(m, {"muc": ql["muc"], "noxh": ql["noxh"]})]
                with st.expander(f"{len(ds)} việc"):
                    chon_v = [v for j, v in enumerate(ds) if st.checkbox(v, v not in bo_viec0, key=k(f"viec_{m['ma']}_{hashlib.md5(v.encode()).hexdigest()[:6]}"))]
                    dan_chieu[m["ma"]] = st.text_input("Điều, phụ lục hợp đồng", dan0.get(m["ma"], ""), key=k("dan_" + m["ma"]))
                bo_viec += [v for v in ds if v not in chon_v]
                if chon_v:
                    nhom_chon.append(m["ma"])
                else:
                    st.caption("Đã bỏ hết việc, nhóm này không vào đề cương.")
    ql["nhom_viec"], ql["bo_viec"] = nhom_chon, bo_viec
    ql["dan_chieu"] = {a: b for a, b in dan_chieu.items() if b}
    if not nhom_chon:
        loi.append("Chưa chọn nhóm việc QLDA nào.")
    bm_ds = [b["ma"] for b in LQ["bieu_mau"] if any(b["ma"] in m["bieu_mau"] for m in LQ["nhom"] if m["ma"] in nhom_chon)]
    bm_ten = {b["ma"]: f"{b['ma']}. {b['ten']}" for b in LQ["bieu_mau"]}
    bm = st.multiselect("Biểu mẫu kèm theo", bm_ds, default=[b for b in bm_ds if b not in (T0.get("bo_bieu_mau") or [])], format_func=bm_ten.get, key=k("bm_" + "_".join(bm_ds)))
    ql["bo_bieu_mau"] = [b for b in bm_ds if b not in bm]
    ql["viec_them"] = N.dong(st.text_area("Việc khác theo hợp đồng (mỗi dòng một việc)", "\n".join(T0.get("viec_them") or []), height=70, key=k("viec_them")))

    buoc += 1
    st.markdown(f"**Bước {buoc} – Nhân sự QLDA** (theo danh sách trong hợp đồng)")
    ns0 = [x for x in T0.get("nhan_su") or [] if x.get("nhom", "QLDA") == "QLDA" and x.get("vai_tro") is not None] or [
        dict(chuc_danh="Giám đốc quản lý dự án", vai_tro="GD"), dict(chuc_danh="Chuyên gia xây dựng", vai_tro="XD"), dict(chuc_danh="Chuyên gia cơ điện", vai_tro="CD"),
        dict(chuc_danh="Chuyên gia kế hoạch, chi phí, hợp đồng", vai_tro="KH")]
    df = pd.DataFrame([{"Chức danh": x["chuc_danh"], "Mảng việc": N.VAI_TRO.get(x.get("vai_tro"), None), "Họ và tên": x.get("ho_ten", ""), "Số tháng": N.so(x.get("so_thang")),
                        "Tháng huy động": N.ghi_khoang(x.get("thang"))} for x in ns0])
    ed = st.data_editor(df, num_rows="dynamic", width="stretch", key=k("ns_ql"), column_config={
        "Mảng việc": st.column_config.SelectboxColumn(options=list(N.VAI_TRO.values())),
        "Số tháng": st.column_config.NumberColumn("Số tháng", min_value=0, max_value=120, step=1, help="Theo hợp đồng"),
        "Tháng huy động": st.column_config.TextColumn(help="Ví dụ: 1-12, 15-18. Điền đủ mọi người thì đề cương có biểu đồ huy động nhân sự.")})
    ql["nhan_su"], l = N.nhan_su_qlda(ed.to_dict("records"), int(tong_thang)); loi += l

    buoc += 1
    st.markdown(f"**Bước {buoc} – Giai đoạn, báo cáo, thời hạn xử lý hồ sơ**")
    t1, t2, t3 = st.tabs(["Kế hoạch theo giai đoạn", "Chế độ báo cáo", "Thời hạn xử lý hồ sơ"])
    with t1:
        moc = {x[0]: (x[1], x[2]) for x in T0.get("moc_giai_doan") or []}
        gd = T0.get("giai_doan") or LQ["chung"]["giai_doan"]
        df = pd.DataFrame([{"Giai đoạn": a, "Từ tháng": moc.get(a, (None, None))[0], "Đến tháng": moc.get(a, (None, None))[1], "Thời gian khác": "" if a in moc else b, "Việc chính của QLDA": c} for a, b, c in gd])
        df[["Từ tháng", "Đến tháng"]] = df[["Từ tháng", "Đến tháng"]].astype("Int64")
        ed = st.data_editor(df, num_rows="dynamic", width="stretch", key=k("gd"), column_config={
            "Thời gian khác": st.column_config.TextColumn(help="Dùng khi giai đoạn không tính theo tháng hợp đồng.")})
        ql["giai_doan"], ql["moc_giai_doan"], l = N.giai_doan(ed.astype(object).where(ed.notna(), None).to_dict("records"), int(tong_thang)); loi += l
    with t2:
        st.caption("Sửa theo hợp đồng. Khi làm cả hai đề cương, bảng này dùng chung.")
        ed = st.data_editor(pd.DataFrame(T0.get("bao_cao") or LQ["chung"]["bao_cao"], columns=["Báo cáo", "Hạn nộp", "Nội dung"]), num_rows="dynamic", width="stretch", key=k("bc"))
        ql["bao_cao"] = [[N.chu(r["Báo cáo"]), N.chu(r["Hạn nộp"]), N.chu(r["Nội dung"])] for r in ed.to_dict("records") if N.chu(r["Báo cáo"])]
    with t3:
        st.caption("Mức gợi ý. Chỉ sửa những dòng hợp đồng quy định khác.")
        md, th0 = LQ["chung"]["thoi_han"], T0.get("thoi_han") or {}
        df = pd.DataFrame([{"Nội dung": Q.TEN_HAN[a], "Thời hạn, ngưỡng": th0.get(a, b)} for a, b in md.items()])
        ed = st.data_editor(df, disabled=["Nội dung"], hide_index=True, width="stretch", key=k("th"))
        gt = dict(zip(md, ed["Thời hạn, ngưỡng"]))
        ql["thoi_han"] = {a: N.chu(v) for a, v in gt.items() if N.chu(v) and (N.chu(v) != md[a] or a in th0)}
        da_doi = st.checkbox("Đã đối chiếu các thời hạn trên với hợp đồng", False, key=k("th_ok"))
        if da_doi:
            ql["thoi_han"] = {a: N.chu(v) or md[a] for a, v in gt.items()}

# ---------------------------------------------------------------- phần TVGS
gs, modules, staff, level = {}, [], [], None
if co_gs:
    buoc += 1
    st.markdown(f"**Bước {buoc} – Quy mô công trình (để chọn hạng mục giám sát)**")
    c1, c2, c3, c4, c5 = st.columns([2.2, 1, 1, 1, 1])
    ds_loai = G.LOAI_CT if loai == gop.TVGS else [x for x in G.LOAI_CT if x not in G.KHAO_SAT]      # gói khảo sát chỉ lập đề cương giám sát riêng
    lc = c1.selectbox("Loại công trình / gói thầu", ds_loai, index=chi_so(ds_loai, G0.get("loai_ct")), key=k("loai_ct_" + loai))
    ks = lc in G.KHAO_SAT
    xuong = lc.startswith("Công nghiệp")
    cap = c2.selectbox("Cấp công trình", G.CAP_CT, index=chi_so(G.CAP_CT, G0.get("cap_ct"), 2), key=k("cap"))
    if ks:
        so_tang, so_ham, dt_san, mong, ket_cau, chieu_cao = 0, 0, 0.0, [], [], 0.0
        noi_that = thang_may = tba = xlnt = htnn = cdt_cao = neo_dat = o_cell = cau_truc = False
        st.info("Gói giám sát khảo sát phục vụ thiết kế: phần chung, nhân sự, biểu mẫu viết theo khảo sát. Diện tích, tỷ lệ bản đồ, số hố khoan ghi ở ô Quy mô, công năng. "
                "Đo đạc, quan trắc trong lúc thi công thì chọn gói trắc đạc, quan trắc.")
        if goi_thau == GT:                      # người lập chưa sửa tên gói thầu: lấy tên đúng loại khảo sát
            goi_thau = "Tư vấn giám sát " + lc.split("–")[1].strip().replace("khoan khảo sát", "khảo sát")
            st.caption(f"Tên gói thầu in trên bìa: {goi_thau}. Sửa ở ô Gói thầu, bước 1, nếu hợp đồng ghi khác.")
    else:
        so_tang = c3.number_input("Số tầng nổi", 0, 120, N.so(G0.get("so_tang", 9)), key=k("so_tang"))
        so_ham = c4.number_input("Số tầng hầm", 0, 10, N.so(G0.get("so_ham", 0)), key=k("so_ham"))
        dt_san = c5.number_input("Tổng DT sàn (m²)", 0.0, 2_000_000.0, float(G0.get("dt_san") or (0 if G0 else 10000)), step=500.0, key=k("dt_san"))
        c1, c2, c3 = st.columns([1.3, 1.3, 1])
        mong = c1.multiselect("Giải pháp nền móng", G.MONG, default=[x for x in G0.get("mong", ["Cọc ép / cọc đóng BTCT"]) if x in G.MONG], key=k("mong"))
        ket_cau = c2.multiselect("Giải pháp kết cấu", G.KET_CAU, default=[x for x in G0.get("ket_cau", ["BTCT toàn khối"]) if x in G.KET_CAU], key=k("ket_cau"))
        chieu_cao = c3.number_input("Chiều cao công trình (m)", 0.0, 700.0, float(G0.get("chieu_cao") or 0), key=k("chieu_cao"))
        c1, c2, c3 = st.columns(3)
        neo_dat = c1.checkbox("Neo đất giữ tường hố đào", bool(G0.get("neo_dat")), key=k("neo_dat"))
        o_cell = c2.checkbox("Cọc thí nghiệm O-cell", bool(G0.get("o_cell")), key=k("o_cell"), help="Thí nghiệm cọc bằng hộp tải trọng đặt trong thân cọc.")
        cau_truc = c3.checkbox("Có cầu trục, bệ máy", bool(G0.get("cau_truc")), key=k("cau_truc")) if xuong else False
        c1, c2, c3, c4, c5, c6 = st.columns(6)
        noi_that = c1.checkbox("Bàn giao nội thất", bool(G0.get("noi_that")), key=k("noi_that"))
        thang_may = c2.checkbox("Có thang máy", bool(G0.get("thang_may", so_tang >= 6)), key=k("thang_may"))
        tba = c3.checkbox("Trạm biến áp, máy phát", bool(G0.get("tba")), key=k("tba"))
        xlnt = c4.checkbox("Xử lý nước thải", bool(G0.get("xlnt")), key=k("xlnt"))
        htnn = c5.checkbox("Hạ tầng ngoài nhà", bool(G0.get("ha_tang_ngoai_nha", True)), key=k("htnn"))
        cdt_cao = c6.checkbox("CĐT yêu cầu cao", bool(G0.get("cdt_yeu_cau_cao")), key=k("cdt_cao"))
    gs = dict(cong_trinh=cong_trinh, goi_thau=goi_thau if loai == gop.TVGS else "Tư vấn giám sát thi công xây dựng và lắp đặt thiết bị", dai_dien_cdt=dd_cdt,
              tvgs_truong=tvgs_truong, thoi_gian=int(tong_thang) or "", loai_ct=lc, cap_ct=cap, so_tang=so_tang, so_ham=so_ham, dt_san=dt_san, chieu_cao=chieu_cao or "",
              mong=mong, ket_cau=ket_cau, noi_that=noi_that, thang_may=thang_may, tba=tba, xlnt=xlnt, ha_tang_ngoai_nha=htnn, cdt_yeu_cau_cao=cdt_cao, mo_ta_quy_mo=mo_ta,
              neo_dat=neo_dat, o_cell=o_cell, cau_truc=cau_truc)

    buoc += 1
    st.markdown(f"**Bước {buoc} – Mẫu đề cương giám sát**")
    de_xuat, ly_do = G.de_xuat_muc_mau(gs)
    st.info(ly_do)
    level = st.radio("Mẫu", ["Cơ bản", "Nâng cao"], index=["Cơ bản", "Nâng cao"].index(G0.get("mau") or de_xuat), horizontal=True, key=k("mau_" + de_xuat),
                     help="Cơ bản: đủ thành phần bắt buộc theo khung chuẩn. Nâng cao: thêm hệ thống quản lý chất lượng công tác giám sát "
                          "(ma trận trách nhiệm, ITP, NCR, RFI, thời hạn xử lý hồ sơ, cảnh báo sớm tiến độ, kế hoạch an toàn, phiếu kiểm tra chi tiết).")

    buoc += 1
    st.markdown(f"**Bước {buoc} – Hạng mục giám sát chi tiết** (đã gợi ý theo quy mô, chỉnh thêm hoặc bớt)")
    goi_y = [x for x in G0.get("hang_muc") or [] if x in LIBD] or G.de_xuat_hang_muc(gs)
    khoa = hashlib.md5(json.dumps([lc, cap, so_tang, so_ham, dt_san, mong, ket_cau, noi_that, thang_may, tba, xlnt, htnn, neo_dat, o_cell, cau_truc], ensure_ascii=False).encode()).hexdigest()[:8]
    if G0.get("hang_muc"):
        st.caption("Đang dùng danh sách hạng mục trong file đã lưu.")
    chon = []
    KS_ID = {"NANGLUC_KS", "ATLD_KS", "KSDIAHINH", "KHOANKS"}
    ds_hm = [m for m in LIB if (m["id"] in KS_ID if ks else m["id"] not in ("NANGLUC_KS", "ATLD_KS"))]
    goi_y = [x for x in goi_y if x in {m["id"] for m in ds_hm}] or G.de_xuat_hang_muc(gs)
    cols = st.columns(2)
    for i, nh in enumerate([n for n in NHOM if any(m["nhom"] == n for m in ds_hm)]):
        ms = [m for m in ds_hm if m["nhom"] == nh]
        with cols[i % 2].expander(f"{nh} ({sum(1 for m in ms if m['id'] in goi_y)}/{len(ms)} gợi ý)", expanded=ks):
            chon += st.multiselect(nh, [m["id"] for m in ms], default=[m["id"] for m in ms if m["id"] in goi_y],
                                   format_func=lambda i: LIBD[i]["ten"], key=k(khoa + nh), label_visibility="collapsed")
    modules = [x["id"] for x in LIB if x["id"] in chon]
    st.caption(f"Đã chọn {len(modules)} hạng mục.")

    buoc += 1
    st.markdown(f"**Bước {buoc} – Nhân sự đoàn TVGS** (gợi ý theo cấp công trình, sửa trực tiếp trong bảng)")
    COT = {"chuc_danh": "Chức danh", "ho_ten": "Họ và tên", "chuyen_mon": "Chuyên môn, chứng chỉ", "nhiem_vu": "Nhiệm vụ chính"}
    df = pd.DataFrame(G0.get("nhan_su") or G.de_xuat_nhan_su(gs, modules, level), columns=list(COT)).rename(columns=COT)
    ed = st.data_editor(df, num_rows="dynamic", width="stretch", key=k("staff_" + level + khoa))
    staff = [{a: N.chu(r.get(b)) for a, b in COT.items()} for r in ed.to_dict("records") if N.chu(r.get("Chức danh"))]
    gs.update(mau=level, hang_muc=modules, nhan_su=staff)
    if not modules:
        loi.append("Chưa chọn hạng mục giám sát nào.")

# ---------------------------------------------------------------- gom thông tin
info = dict(loai=loai, gop=mot_tap, du_an=du_an, dia_diem=dia_diem, chu_dau_tu=cdt, goi_thau=goi_thau, hop_dong=hop_dong, nguon_von=nguon_von, ngay=ngay.isoformat(),
            tong_thang=int(tong_thang), quy_mo=N.dong(mo_ta), cac_ben=ben, nguoi_ky={"cdt": "", "texo": CFG.get("nguoi_ky_tvgs", "")},
            ten_ngan=ten_ngan, ma_du_an=T0.get("ma_du_an", ""))
if co_ql:
    info.update(ql)
    for x in ("ghi_chu_du_an", "phu_luc", "so_do_ben", "hop", "can_cu_du_an", "khong_pham_vi_them"):       # phần app chưa có ô nhập: giữ theo file đã nạp
        if T0.get(x):
            info[x] = T0[x]
if co_gs:
    info["giam_sat"] = gs

st.divider()
for x in loi:
    st.error(x)
c1, c2 = st.columns([1, 1])
tao = c1.button("📄 Tạo đề cương", type="primary", disabled=not (du_an and cdt) or bool(loi))
ten_file = "".join(ch for ch in (ten_ngan or cong_trinh or du_an) if ch.isalnum() or ch in " -_").strip()
if len(ten_file) > 45:
    ten_file = ten_file[:45].rsplit(" ", 1)[0]
ten_file = ten_file.replace(" ", "_") or "du_an"
hn = f"{dt.date.today():%y%m%d}"
c2.download_button("💾 Lưu thông tin đã nhập (.json)", json.dumps(info, ensure_ascii=False, indent=1).encode("utf-8"), file_name=f"{hn}_Thong_tin_{ten_file}.json", mime="application/json",
                   help="Lần sau mở lại ở đầu trang để sửa và xuất lại, không phải nhập từ đầu.")
if not (du_an and cdt):
    st.caption("Nhập tên dự án và Chủ đầu tư để tạo đề cương.")

if tao:
    chay = json.loads(json.dumps(info, ensure_ascii=False))
    if CFG.get("ai") and co_gs:
        with st.spinner("AI đang soạn phần đặc điểm công trình và trọng tâm giám sát…"):
            r = AI.lap(dict(gs, du_an=du_an, dia_diem=dia_diem), modules, LIB, CFG["ai"])
        if r.get("ok"):
            chay["giam_sat"]["_ai"] = r["data"]
            them = [m for m in (r["data"].get("hang_muc_bo_sung") or []) if m in LIBD and m not in modules]
            if them:
                st.info("AI gợi ý cân nhắc bổ sung: " + "; ".join(LIBD[m]["ten"] for m in them) + " (chọn thêm ở bước hạng mục nếu phù hợp).")
        else:
            st.error("AI lỗi, đề cương vẫn tạo theo bộ quy tắc. " + r.get("error", ""))
    with st.spinner("Đang dựng đề cương…"), DC.ghi_nhan() as pl:
        tmp = tempfile.mkdtemp()
        duong = lambda t: os.path.join(tmp, f"{hn}_De_cuong_{t}_{ten_file}.docx")
        cb, files = [], []
        if loai == gop.TVGS:
            f, mau, hm, ns = gop.chon_tvgs(chay)
            p = duong("TVGS"); G.generate(f, mau, hm, ns, p); files = [("Đề cương TVGS", p, "gs")]
        elif loai == gop.QLDA:
            p = duong("QLDA"); _, cb = Q.lap(chay, p); files = [("Đề cương QLDA", p, "ql")]
        elif mot_tap:
            p = duong("QLDA_TVGS"); cb = gop.lap_gop(chay, p)["canh_bao"]; files = [("Đề cương QLDA và TVGS", p, "ql gs")]
        else:
            p, q = duong("QLDA"), duong("TVGS"); cb = gop.lap_hai(chay, p, q)["canh_bao"]
            files = [("Đề cương QLDA", p, "ql"), ("Đề cương TVGS", q, "gs")]
        kq = []
        for ten, p, phan in files:
            x = dict(ten=ten, fn=os.path.basename(p), data=open(p, "rb").read())
            if "gs" in phan:
                x["gs"] = checker.check_files([(x["fn"], p)], {"muc_mau": level, "ten_du_an": du_an, "chu_dau_tu": cdt, "hang_muc": modules, "ngay": dt.date(ngay.year, ngay.month, 1)})
            if "ql" in phan:
                x["ql"] = QC.kiem(p, chay)
            kq.append(x)
        st.session_state["out"] = dict(kq=kq, cb=cb, pl=DC.tom_tat(pl), dau=json.dumps(info, ensure_ascii=False, sort_keys=True))

if "out" in st.session_state:
    out = st.session_state["out"]
    if out["dau"] != json.dumps(info, ensure_ascii=False, sort_keys=True):
        st.warning("Thông tin đã thay đổi sau lần tạo gần nhất. Bấm Tạo đề cương để cập nhật file.")
    for x in out["kq"]:
        st.success(f"Đã tạo {x['fn']}")
        o = []
        if "ql" in x:
            r = x["ql"]
            o += [(f"{r['diem']}", "Phần QLDA", "tự kiểm theo khung, /100", "green" if r["diem"] >= 90 else "orange")]
        if "gs" in x:
            r = x["gs"]
            o += [(r["diem"], "Phần TVGS", "tự kiểm theo khung, /100", r["mau"]), (sum(1 for h in r["hang_muc"] if h["trang_thai"].startswith("Có mục")), "Hạng mục chi tiết", "có mục giám sát riêng", "blue"),
                  (len(r["phap_ly"]["het"]), "Căn cứ hết hiệu lực", "xem mục giữ nguyên bên dưới" if r["phap_ly"]["het"] else "đã đối chiếu kho pháp lý", "green" if not r["phap_ly"]["het"] else "red")]
        for c, a in zip(st.columns(4), o):
            ui.kpi(c, *a)
        st.download_button(f"⬇️ Tải {x['ten']} (.docx)", x["data"], file_name=x["fn"], type="primary", mime=DOCX, key="tai_" + x["fn"])
    if out["cb"]:
        ui.callout("<b>Người lập phải xác nhận trước khi trình:</b><br>" + "<br>".join("– " + c for c in out["cb"]), "orange")
    doi, giu = out["pl"]
    if giu:
        ui.callout("<b>Văn bản đã hết hiệu lực nhưng giữ nguyên, người soạn xem và quyết:</b><br>" + "<br>".join("– " + c for c in giu), "orange")
    if doi:
        ui.callout("Đã đổi sang văn bản hiện hành: " + "; ".join(doi) + ".", "green")
    ui.callout("⚖️ Trước khi trình ký: rà soát văn bản pháp luật, tiêu chuẩn bằng Công cụ Rà soát căn cứ pháp lý. "
               "Đề cương chỉ mang tên Công ty TEXO, không thêm tên Trung tâm.", "blue")
    st.caption("Mục lục chưa có số trang thì bấm vào mục lục trong Word rồi nhấn F9. "
               "Rà lại thông số kỹ thuật theo hồ sơ thiết kế, chỉ dẫn kỹ thuật của dự án trước khi trình ký.")
