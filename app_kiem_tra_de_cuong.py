# -*- coding: utf-8 -*-
"""App 2 – KIỂM TRA ĐỀ CƯƠNG TVGS, QLDA của các đoàn theo khung chuẩn TEXO.
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư.
Chạy: streamlit run app_kiem_tra_de_cuong.py
"""
import datetime as dt
import io
import os
import tempfile

import pandas as pd
import streamlit as st

from core import ai as AI, checker, extract as ex, nhap_lieu as N, qlda_checker as QC, qlda_report as QR, report, ui

TITLE = "Kiểm tra đề cương TVGS, QLDA"
ui.setup(TITLE, "🔎")
ui.gate(TITLE, "Đối chiếu khung chuẩn, hợp đồng, hạng mục và căn cứ pháp lý")
ui.header(TITLE, "Phòng Kỹ thuật · Đối chiếu khung chuẩn, hợp đồng, hạng mục, căn cứ pháp lý 2026")
CFG = ui.sidebar(kiem_tra=True)

LIB = checker.load("thu_vien_hang_muc.json")["hang_muc"]
LIBD = {m["id"]: m for m in LIB}
MD = {"high": "🔴 Phải xử lý", "mid": "🟠 Nên xử lý", "ok": "🟢 Đạt", "info": "🔵 Lưu ý"}


def bang_phap_ly(pl):
    """Tình trạng mọi văn bản viện dẫn theo kho pháp lý, xét tại ngày lập đề cương. Chỉ báo, không sửa hồ sơ."""
    st.dataframe(pd.DataFrame([{"Văn bản": x["ten"], "Số lần": x["so_lan"], "Tình trạng": x["tinh_trang"], "Văn bản thay thế": x["thay_the"], "Ý kiến": x["y_kien"],
                                "Dữ liệu ngày": x["cap_nhat"], "Mức độ": MD[x["muc_do"]]} for x in pl["tat_ca"]]), width="stretch", hide_index=True)
    st.caption(f"Theo kho pháp lý, dữ liệu cập nhật ngày {pl['ngay_kho']}.")


tab_ck, tab_khung = st.tabs(["Kiểm tra đề cương", "Khung chuẩn tham chiếu"])

with tab_ck:
    files = st.file_uploader("Tải đề cương (.docx hoặc .pdf). Đề cương chia nhiều file thì chọn tất cả – công cụ ghép theo thứ tự tên file.",
                             type=["docx", "pdf"], accept_multiple_files=True)
    LOAI = {"Tự nhận theo bìa": None, "Giám sát (TVGS)": "TVGS", "Quản lý dự án (QLDA)": "QLDA", "Gộp QLDA và TVGS": "CA_HAI"}
    chon_loai = LOAI[st.radio("Loại đề cương", list(LOAI), horizontal=True)]
    c1, c2, c3, c4 = st.columns([1, 1.6, 1.6, 1])
    mau = c1.selectbox("Mẫu đăng ký (phần TVGS)", ["Tự nhận", "Cơ bản", "Nâng cao"])
    ten = c2.text_input("Tên dự án (để soát lẫn tên)", "")
    cdt = c3.text_input("Chủ đầu tư (để soát lẫn tên)", "")
    don_vi = c4.selectbox("Đơn vị lập (nội bộ)", [""] + [f"Trung tâm Tư vấn {i:02d}" for i in (1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 18, 19)] + ["Phòng/đơn vị khác"])
    if chon_loai != "TVGS":
        c1, c2 = st.columns([1.6, 1])
        hd_gt = c1.text_input("Giá trị hợp đồng (đối chiếu phần QLDA)", "", placeholder="Ghi đủ chữ số, nhiều giá trị cách nhau bằng dấu chấm phẩy")
        hd_pl = c2.text_input("Các phụ lục của hợp đồng", "", placeholder="Ký hiệu, cách nhau bằng dấu phẩy")
    else:
        hd_gt = hd_pl = ""
    hm = st.multiselect("Hạng mục công trình bắt buộc phải có đề cương chi tiết (để trống: công cụ tự suy từ phần quy mô)",
                        [m["id"] for m in LIB], format_func=lambda i: f"{LIBD[i]['nhom']} · {LIBD[i]['ten']}")
    if st.button("🔎 Kiểm tra", type="primary", disabled=not files):
        tmp = tempfile.mkdtemp()
        ds = []
        for f in sorted(files, key=lambda f: f.name):
            p = os.path.join(tmp, os.path.basename(f.name))
            open(p, "wb").write(f.getvalue()); ds.append(p)
        base = os.path.splitext(files[0].name)[0]
        ten_file = base if len(base) <= 60 else base[:60].rsplit(" ", 1)[0]
        loai = chon_loai or QC.nhan_loai(ds)
        if not loai:
            st.warning("Bìa không ghi rõ loại đề cương nên đang chấm theo TVGS. Nếu là đề cương QLDA, chọn lại loại ở trên rồi bấm Kiểm tra.")
            loai = "TVGS"
        for x in ("res", "res_ql"):
            st.session_state.pop(x, None)
        if loai != "TVGS":
            with st.spinner("Đang chấm phần QLDA…"):
                r = QC.kiem(ds, {"gia_tri_so": N.so_tien(hd_gt), "phu_luc": [x.strip() for x in hd_pl.replace(";", ",").split(",") if x.strip()]})
                out = os.path.join(tmp, f"Phieu_kiem_tra_de_cuong_QLDA_{ten_file}.docx")
                QR.make_report(r, {"ten": ten or base, "don_vi": don_vi}, out, CFG.get("nguoi_kiem_tra", ""),
                               (CFG.get("chuc_danh_duyet") or "Trưởng phòng Kỹ thuật", CFG.get("nguoi_duyet", "")))
                st.session_state["res_ql"] = (r, open(out, "rb").read(), os.path.basename(out))
        if loai != "QLDA":
            with st.spinner("Đang đọc và đối chiếu…"):
                opts = {"ten_du_an": ten, "chu_dau_tu": cdt, "hang_muc": hm}
                if mau != "Tự nhận":
                    opts["muc_mau"] = mau
                blocks, meta = ex.read_any([(f.name, f.getvalue()) for f in files])
                res = checker.check(blocks, meta, opts)
                res["files"] = meta.get("files", [])
                ai_data = None
                if CFG.get("ai"):
                    with st.spinner("AI đang đọc thẩm định nội dung (20–90 giây)…"):
                        r = AI.kiem_tra(blocks, res, CFG["ai"])
                    if r.get("ok"):
                        ai_data = r["data"]
                        if r.get("truncated"):
                            st.warning("Phản hồi AI có thể bị cắt phần cuối.")
                    else:
                        st.error("AI lỗi – phiếu vẫn xuất theo bộ quy tắc. " + r.get("error", ""))
                out = os.path.join(tmp, f"Phieu_kiem_tra_de_cuong_{ten_file}.docx")
                report.make_report(res, {"ten": ten or base, "don_vi": don_vi}, out, CFG.get("nguoi_kiem_tra", ""),
                                   (CFG.get("chuc_danh_duyet") or "Trưởng phòng Kỹ thuật", CFG.get("nguoi_duyet", "")), ai_data)
                st.session_state["res"] = (res, open(out, "rb").read(), os.path.basename(out), ai_data)

    if "res_ql" in st.session_state and "res" in st.session_state:
        ok = st.session_state["res_ql"][0]["ket_luan"] == "Đạt khung" and st.session_state["res"][0]["mau"] == "green"
        ui.callout("<b>Đề cương gộp QLDA và TVGS.</b> " + ("Cả hai phần đều đạt khung." if ok else "Chưa đủ điều kiện trình ký: còn phần chưa đạt, xem kết luận từng phần bên dưới."), "green" if ok else "red")
    if "res_ql" in st.session_state:
        r, data, fn = st.session_state["res_ql"]
        v = QR.viec(r)
        nang = sum(1 for x in v if x[3] == QR.H)
        mau_ql = {"Đạt khung": "green", "Phải chỉnh sửa": "orange"}.get(r["ket_luan"], "red")
        st.markdown("#### Phần quản lý dự án")
        c1, c2, c3, c4 = st.columns(4)
        ui.kpi(c1, r["diem"], "Điểm khung", "/100", mau_ql)
        ui.kpi(c2, nang, "Phải xử lý", "trước khi trình ký", "red" if nang else "green")
        ui.kpi(c3, f"{sum(1 for t in r['tieu_chi'] if t[3])}/{len(r['tieu_chi'])}", "Tiêu chí đạt", "theo khung QLDA")
        ui.kpi(c4, sum(x[1] for x in r["tu"]), "Từ cần sửa", "lượt dùng", "orange" if r["tu"] else "green")
        ui.callout(f"<b>Kết luận: {r['ket_luan']}.</b> " + " ".join(r["viec"]) + " Điểm chỉ cho biết đề cương đủ khung; nội dung phải được người có chuyên môn đọc và đối chiếu hợp đồng.", mau_ql)
        st.download_button("⬇️ Tải phiếu kiểm tra QLDA (.docx)", data, file_name=fn, type="primary", key="tai_ql",
                           mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")
        t1, t2, t4, t3 = st.tabs(["Nội dung cần xử lý", "Khung QLDA", "Pháp lý", "Câu chữ"])
        with t4:
            bang_phap_ly(r["kho"])
        t1.dataframe(pd.DataFrame(v, columns=["Nội dung", "Hiện trạng", "Yêu cầu sửa", "Mức độ"]), width="stretch", hide_index=True)
        t2.dataframe(pd.DataFrame([{"Mã": a, "Nhóm": b, "Tiêu chí": c, "Kết quả": "🟢 Đạt" if d else "🟠 Thiếu"} for a, b, c, d in r["tieu_chi"]]), width="stretch", hide_index=True)
        t3.dataframe(pd.DataFrame(r["tu"], columns=["Từ, cụm từ", "Số lần", "Gợi ý thay"]), width="stretch", hide_index=True)
        t3.caption(f"Câu dài trên 60 chữ: {r['cau_dai']}. Chỗ còn trống: {r['cho_trong']}.")

    if "res" in st.session_state:
        res, data, fn, ai_data = st.session_state["res"]
        todo = report.viec_phai_lam(res)
        n_high = sum(1 for x in todo if x[0] == "high")
        if "res_ql" in st.session_state:
            st.markdown("#### Phần giám sát")
        c1, c2, c3, c4 = st.columns(4)
        ui.kpi(c1, res["diem"], "Điểm khung", f"/100 · mẫu {res['muc_mau']}", res["mau"])
        ui.kpi(c2, n_high, "Phải xử lý", "trước khi trình ký", "red" if n_high else "green")
        ui.kpi(c3, sum(1 for h in res["hang_muc"] if h["trang_thai"].startswith("Có mục")), "Hạng mục chi tiết", "có mục riêng")
        ui.kpi(c4, len(res["phap_ly"]["het"]), "Căn cứ hết hiệu lực", "xét tại ngày lập", "red" if res["phap_ly"]["het"] else "green")
        if res.get("khao_sat"):
            ui.callout("Đề cương giám sát khảo sát phục vụ thiết kế: chấm theo tiêu chí riêng, không đòi các mục chỉ có ở thi công.", "blue")
        ui.callout(f"<b>Kết luận: {res['ket_luan']}.</b> Mẫu tự nhận: {res['muc_mau_tu_nhan']} · "
                   f"thời điểm lập: {res.get('ngay') or 'không xác định'}", res["mau"])
        st.download_button("⬇️ Tải phiếu kiểm tra TVGS (.docx)", data, file_name=fn, type="primary", key="tai_gs",
                           mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")
        if ai_data:
            with st.expander("🤖 Nhận xét chuyên môn (AI hỗ trợ)", expanded=True):
                if ai_data.get("nhan_xet_chung"):
                    st.write(ai_data["nhan_xet_chung"])
                st.dataframe(pd.DataFrame([{"Mức độ": MD.get(x.get("muc_do"), MD["info"]), "Phát hiện": x.get("noi_dung", ""),
                                            "Vị trí": x.get("vi_tri", ""), "Đề xuất": x.get("de_xuat", "")}
                                           for x in ai_data.get("phat_hien", []) if isinstance(x, dict)]), width="stretch", hide_index=True)
        t1, t2, t3, t4, t5 = st.tabs(["Việc cần xử lý", "Khung chuẩn", "Hạng mục", "Pháp lý", "Trình bày"])
        with t1:
            st.dataframe(pd.DataFrame([{"Mức độ": MD[x[0]], "Nội dung": x[1], "Hiện trạng": x[2], "Yêu cầu sửa": x[3]} for x in todo]),
                         width="stretch", hide_index=True)
        with t2:
            nh = {n["id"]: n["ten"] for n in res["nhom"]}
            df = pd.DataFrame([{"Nhóm": nh[r["nhom"]], "Mã": r["id"], "Tiêu chí": r["ten"], "Cấp": "Bắt buộc" if r["cap"] == "B" else "Nâng cao",
                                "Kết quả": r["trang_thai"], "Bằng chứng": r["bang_chung"], "Mức độ": MD[r["muc_do"]]} for r in res["tieu_chi"]])
            loc = st.radio("Lọc", ["Tất cả", "Chưa đạt"], horizontal=True)
            if loc == "Chưa đạt":
                df = df[df["Kết quả"] != "Đạt"]
            st.dataframe(df, width="stretch", hide_index=True, height=520)
        with t3:
            st.dataframe(pd.DataFrame([{"Nhóm": h["nhom"], "Hạng mục": h["ten"], "Hiện trạng": h["trang_thai"], "Mục tìm thấy": h["bang_chung"],
                                        "Cần có": "Có" if h["can_co"] else "", "Mức độ": MD[h["muc_do"]]} for h in res["hang_muc"]]),
                         width="stretch", hide_index=True)
        with t4:
            pl = res["phap_ly"]
            st.write("Văn bản mới đã viện dẫn: " + " · ".join(f"{k} {'✅' if v else '❌'}" for k, v in pl["co_moi"].items()))
            bang_phap_ly(pl)
        with t5:
            cl = res["chat_luong"]
            st.write(f"{cl['so_tu']:,} từ · {cl['so_tieu_de']} tiêu đề · {cl['so_bang']} bảng · {cl['so_hinh']} hình".replace(",", "."))
            st.write("**Tên dự án tìm thấy:** " + ("; ".join(cl["ten_du_an"]) or "—"))
            st.write("**Chủ đầu tư tìm thấy:** " + ("; ".join(cl["chu_dau_tu"]) or "—"))
            if cl["nghi_lan_ten"]:
                st.error("Nghi lẫn tên dự án/CĐT khác: " + "; ".join(cl["nghi_lan_ten"]))
            if cl["cho_trong"]:
                st.warning(f"{cl['so_cho_trong']} chỗ trống chờ điền")
                for x in cl["cho_trong"][:15]:
                    st.code(x)

with tab_khung:
    st.markdown("**Khung QLDA** – giai đoạn thực hiện dự án")
    st.dataframe(pd.DataFrame([{"Mã": t["ma"], "Nhóm": t["nhom"], "Tiêu chí": t["ten"], "Điểm": t["diem"]} for t in checker.load("qlda_tieu_chi.json")["tieu_chi"]]), width="stretch", hide_index=True)
    st.markdown("**Khung TVGS**")
    K = checker.load("khung_tieuchi.json")
    nh = {n["id"]: n["ten"] for n in K["nhom"]}
    st.markdown("Khung chuẩn rút từ 16 bộ đề cương của các Trung tâm (TT02, 03, 05, 06, 08, 09, 10, 12). **Bắt buộc** áp dụng mọi đề cương; "
                "**Nâng cao** áp dụng cho công trình cấp I trở lên, có tầng hầm, cao tầng hoặc theo yêu cầu Chủ đầu tư.")
    st.dataframe(pd.DataFrame([{"Nhóm": nh[c["nhom"]], "Mã": c["id"], "Tiêu chí": c["ten"], "Cấp": "Bắt buộc" if c["cap"] == "B" else "Nâng cao"}
                               for c in K["tieu_chi"]]), width="stretch", hide_index=True, height=600)
    st.markdown("**Thư viện hạng mục giám sát chi tiết**")
    st.dataframe(pd.DataFrame([{"Nhóm": m["nhom"], "Hạng mục": m["ten"], "Nguồn": ", ".join(m["nguon"]), "Số dòng nội dung": len(m["hang"]),
                                "Phiếu kiểm tra": len(m["checklist"])} for m in LIB]), width="stretch", hide_index=True)
