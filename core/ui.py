# -*- coding: utf-8 -*-
"""Giao diện dùng chung cho 2 app Streamlit: màn hình đăng nhập (cùng hình thức app Lập Biên bản Hiện trường), thanh bên (người ký kiểm, AI), CSS."""
import base64
import hmac
import json
import os

import streamlit as st

from . import doi_chieu_kho as DC
from . import llm
from . import version as V

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LOGO = os.path.join(HERE, "assets", "logo_texo.png")
SECRETS = os.path.join(ROOT, ".secrets_ai.json")
CSS = """
<style>
.block-container {padding-top: 3.6rem !important; max-width: 1250px;}
.texo-head {display:flex; align-items:center; gap:16px; border-bottom:3px solid #2E5496; padding-bottom:8px; margin-bottom:14px;}
.texo-head img {height:42px;}
.texo-head .t1 {font-size:1.45rem; font-weight:700; color:#0C0150; line-height:1.2;}
.texo-head .t2 {font-size:.9rem; color:#595959;}
.kpi {border-top:4px solid #2E5496; background:#EAF0F7; padding:10px 12px; border-radius:4px; text-align:center;}
.kpi .v {font-size:1.9rem; font-weight:700;} .kpi .l {font-weight:600; color:#1F3864;} .kpi .s {font-size:.8rem; color:#595959;}
.ket-luan {border-left:6px solid; padding:10px 14px; border-radius:4px; margin:8px 0 14px 0;}
</style>
"""
COLORS = {"red": ("#C00000", "#FDE4E1"), "orange": ("#C45911", "#FFF1DE"), "green": ("#2E7D32", "#E4F3E6"), "blue": ("#2E5496", "#EAF0F7")}


def _password():
    try:
        return st.secrets.get("APP_PASSWORD", None) or os.environ.get("APP_PASSWORD", "texo2026")
    except Exception:
        return os.environ.get("APP_PASSWORD", "texo2026")


def setup(title, icon="📘"):
    st.set_page_config(page_title=title, page_icon=icon, layout="wide",
                       initial_sidebar_state="expanded" if st.session_state.get("_ok") else "collapsed")


LOGIN_CSS = """
<style>
.stApp {background: linear-gradient(160deg, #fff 0%, #eef1fa 60%, #e1f4fa 100%);}
.block-container {padding:9vh 1rem 2rem !important; max-width: 430px !important;}
header[data-testid="stHeader"] {background: transparent;}
[data-testid="InputInstructions"] {display:none;}
[data-testid="stForm"] [data-baseweb="input"] button, [data-testid="stForm"] [data-baseweb="input"] > div {background:#fff !important;}
[data-testid="stForm"] {background:#fff; border:1px solid #dfe2ec !important; border-radius:16px; padding:26px 22px 18px;
  box-shadow:0 10px 30px rgba(12,1,80,.08);}
.lg-logo {display:block; height:46px; margin:0 auto 14px;}
.lg-t {text-align:center; color:#0C0150; font-size:21px; font-weight:700; line-height:1.3; margin:0 0 4px;}
.lg-s {text-align:center; color:#6b6f80; font-size:13.5px; margin-bottom:18px;}
.lg-by {text-align:center; color:#6b6f80; font-size:12px; margin-top:6px;}
[data-testid="stForm"] label p {font-size:13px !important; font-weight:600; color:#6b6f80;}
[data-testid="stForm"] input {font-size:16px;}
[data-testid="stForm"] [data-baseweb="input"], [data-testid="stForm"] [data-baseweb="base-input"], [data-testid="stForm"] input {border-radius:9px; border-color:#cdd2e0; background:#fff !important;}
[data-testid="stForm"] [data-baseweb="input"]:focus-within {border-color:#01A0C7; box-shadow:0 0 0 3px rgba(1,160,199,.15);}
[data-testid="stForm"] button[kind="primaryFormSubmit"], [data-testid="stForm"] [data-testid="stBaseButton-primaryFormSubmit"] {
  background:#0C0150; border:0; border-radius:10px; padding:11px 14px; font-weight:700; font-size:15px;}
[data-testid="stForm"] button[kind="primaryFormSubmit"]:hover, [data-testid="stForm"] [data-testid="stBaseButton-primaryFormSubmit"]:hover {background:#1a0f75;}
</style>
"""


def gate(title, sub="Phòng Kỹ thuật · Công ty CP TEXO Tư vấn và Đầu tư"):
    """Màn hình đăng nhập cùng hình thức app Lập Biên bản Hiện trường: thẻ giữa nền sáng, logo, tên app, mật khẩu.
    Chưa đăng nhập thì không hiện thanh bên."""
    if st.session_state.get("_ok"):
        return True
    st.markdown(LOGIN_CSS, unsafe_allow_html=True)
    logo = ""
    if os.path.exists(LOGO):
        logo = f'<img class="lg-logo" src="data:image/png;base64,{base64.b64encode(open(LOGO, "rb").read()).decode()}" alt="TEXO"/>'
    with st.form("login"):
        st.markdown(f'{logo}<div class="lg-t">{title}</div><div class="lg-s">{sub}</div>', unsafe_allow_html=True)
        pw = st.text_input("Mật khẩu", type="password", placeholder="Nhập mật khẩu")
        try:
            ok = st.form_submit_button("Đăng nhập", type="primary", width="stretch")
        except TypeError:
            ok = st.form_submit_button("Đăng nhập", type="primary", use_container_width=True)
        if ok:
            if hmac.compare_digest(pw, _password()):
                st.session_state["_ok"] = True
                st.rerun()
            else:
                st.error("Mật khẩu chưa đúng.")
        st.markdown('<div class="lg-by">Người xây dựng: Hoàng Đức Vũ – Phòng Kỹ thuật</div>', unsafe_allow_html=True)
    st.stop()


def header(title, subtitle):
    st.markdown(CSS, unsafe_allow_html=True)
    logo = ""
    if os.path.exists(LOGO):
        logo = f'<img src="data:image/png;base64,{base64.b64encode(open(LOGO, "rb").read()).decode()}"/>'
    st.markdown(f'<div class="texo-head">{logo}<div><div class="t1">{title}</div><div class="t2">{subtitle}</div></div></div>',
                unsafe_allow_html=True)


# --------------------------------------------------------------------------- kho pháp lý
def dong_kho():
    """Số văn bản, ngày cập nhật của kho pháp lý. Kho tự lấy bản mới khi mở app, người dùng không phải bấm gì."""
    try:
        ma = st.secrets.get("KHO_PHAP_LY_ID")
    except Exception:       # không có tệp secrets
        ma = None
    if ma:
        os.environ["KHO_PHAP_LY_ID"] = ma
    return DC.dong_kho()


# --------------------------------------------------------------------------- thanh bên
def _load_saved():
    try:
        return json.load(open(SECRETS, encoding="utf-8"))
    except Exception:
        return {}


def sidebar(kiem_tra=True):
    """Thanh bên sau đăng nhập: người ký kiểm + cấu hình AI. Trả dict cấu hình."""
    vi = V.info()
    out = {}
    with st.sidebar:
        st.markdown("### ✍️ Người ký kiểm")
        if kiem_tra:
            out["nguoi_kiem_tra"] = st.text_input("Người kiểm tra", key="nguoi_kiem_tra")
            out["chuc_danh_duyet"] = st.text_input("Chức danh người duyệt", "Trưởng phòng Kỹ thuật", key="cd_duyet")
            out["nguoi_duyet"] = st.text_input("Người duyệt", "Hoàng Đức Vũ", key="nguoi_duyet")
        else:
            out["nguoi_ky_tvgs"] = st.text_input("Đại diện TEXO ký trang phê duyệt", key="nguoi_ky_tvgs",
                                                 help="In ở ô ký của Công ty TEXO trên trang phê duyệt. Để trống nếu ký tay.")
            out["nguoi_lap"] = st.text_input("Người lập (nội bộ, không in)", key="nguoi_lap")

        st.markdown("### 🤖 Trợ lý AI (tùy chọn)")
        saved = _load_saved()
        names = {k: v["label"] for k, v in llm.PROVIDERS.items()}
        keys = list(names)
        pv = st.selectbox("Nhà cung cấp", ["(Không dùng AI)"] + keys,
                          index=(keys.index(saved["provider"]) + 1) if saved.get("provider") in keys else 0,
                          format_func=lambda k: names.get(k, k))
        if pv == "(Không dùng AI)":
            st.caption("Đang chạy bằng bộ quy tắc – miễn phí, dữ liệu không rời máy.")
            out["ai"] = None
        else:
            key = st.text_input("API key", saved.get("key", "") if saved.get("provider") == pv else "", type="password")
            base = ""
            if llm.PROVIDERS[pv]["needs_base_url"]:
                base = st.text_input("Base URL", saved.get("base_url", ""), placeholder="https://openrouter.ai/api/v1")
            mk = f"_models_{pv}"
            if st.button("Lấy danh sách model", disabled=not key):
                ok, res = llm.list_models(pv, key, base or None)
                if ok:
                    st.session_state[mk] = res
                else:
                    st.error(res)
            models = st.session_state.get(mk) or ([saved["model"]] if saved.get("provider") == pv and saved.get("model") else [])
            model = None
            if models:
                pref = next((i for i, m in enumerate(models) if any(t in m for t in ("sonnet", "gpt-4o", "flash-latest", "flash"))), 0)
                if saved.get("model") in models:
                    pref = models.index(saved["model"])
                model = st.selectbox("Model", models, index=pref)
                if st.button("Kiểm tra kết nối"):
                    ok, msg = llm.test_connection(pv, model, key, base or None)
                    (st.success if ok else st.error)(("Kết nối được: " if ok else "") + msg)
            st.caption(llm.PROVIDERS[pv]["note"])
            luu = st.checkbox("Lưu key trên máy này", value=bool(saved.get("key")))
            if luu and key and model:
                if saved != {"provider": pv, "key": key, "model": model, "base_url": base}:
                    json.dump({"provider": pv, "key": key, "model": model, "base_url": base}, open(SECRETS, "w", encoding="utf-8"))
            elif not luu and os.path.exists(SECRETS):
                os.remove(SECRETS)
            st.caption("⚠️ Bật AI thì nội dung tài liệu được gửi tới nhà cung cấp đã chọn. Chỉ lưu key trên máy cá nhân.")
            out["ai"] = {"provider": pv, "key": key, "model": model, "base_url": base} if key and model else None
            if not out["ai"]:
                st.info("Nhập key và chọn model để bật AI.")
        st.divider()
        st.caption("⚖️ Rà soát văn bản pháp luật, tiêu chuẩn bằng Công cụ Rà soát căn cứ pháp lý trước khi trình ký.")
        st.caption(dong_kho())
        st.caption(f"Bản {vi['phien_ban']} · Xây dựng: Hoàng Đức Vũ")
    return out


def kpi(col, value, label, sub="", color="blue"):
    fg, bg = COLORS.get(color, COLORS["blue"])
    col.markdown(f'<div class="kpi" style="border-top-color:{fg}; background:{bg}"><div class="v" style="color:{fg}">{value}</div>'
                 f'<div class="l">{label}</div><div class="s">{sub}</div></div>', unsafe_allow_html=True)


def callout(text, color="blue"):
    fg, bg = COLORS.get(color, COLORS["blue"])
    st.markdown(f'<div class="ket-luan" style="border-color:{fg}; background:{bg}">{text}</div>', unsafe_allow_html=True)
