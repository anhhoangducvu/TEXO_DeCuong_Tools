# TEXO – Bộ công cụ Đề cương TVGS, QLDA (v1.10.0 · 24/12/2026)

| Thành phần | Chạy / cài | Việc |
|---|---|---|
| App Tạo đề cương | `Chay_app_TAO_de_cuong.bat` (cổng 8511) | Chọn TVGS, QLDA hoặc cả hai → nhập thông tin, chọn đầu mục QLDA, hạng mục giám sát, nhân sự → đề cương Word mang tên Công ty TEXO, tự kiểm lại; lưu và mở lại thông tin dự án |
| App Kiểm tra đề cương | `Chay_app_KIEM_TRA_de_cuong.bat` (cổng 8512) | Tải đề cương TVGS, QLDA hoặc bản gộp (.docx/.pdf, nhiều file) → điểm khung, việc phải xử lý, hạng mục, pháp lý, lẫn tên, lộ tên đơn vị nội bộ → phiếu Word P.KT |
| Skill `texo-lap-decuong.skill` | Lưu vào Claude | Lập đề cương TVGS, QLDA hoặc cả hai |
| Skill `texo-kiemtra-decuong.skill` | Lưu vào Claude | Kiểm tra đề cương TVGS, QLDA; thực hiện cập nhật bộ công cụ |

Lần đầu: `Cai_dat_lan_dau.bat`. Mật khẩu mặc định `texo2026` (đổi bằng biến môi trường `APP_PASSWORD`).

Sau khi đăng nhập, thanh bên trái gồm: người ký kiểm (người kiểm tra, người duyệt – in vào phiếu) và Trợ lý AI tùy chọn (Claude, Gemini, ChatGPT hoặc endpoint tương thích OpenAI; tự lấy danh sách model, kiểm tra kết nối, có thể lưu key trên máy). Không bật AI thì công cụ chạy bằng bộ quy tắc. Bật AI: app Kiểm tra thêm mục *Nhận xét chuyên môn* vào phiếu; app Tạo thêm mục *Đặc điểm công trình và trọng tâm giám sát* và gợi ý hạng mục nên bổ sung.

## Quy tắc
- **Pháp lý mới nhất:** hai app tự đối chiếu với kho pháp lý dùng chung khi mở; app Tạo tự đổi số hiệu đã hết hiệu lực, app Kiểm tra chỉ báo. Thanh bên ghi số văn bản và ngày cập nhật. Rà soát văn bản pháp luật, tiêu chuẩn viện dẫn bằng Công cụ Rà soát căn cứ pháp lý trước khi trình ký, phát hành.
- **Đối ngoại:** đề cương gửi Chủ đầu tư chỉ mang tên Công ty Cổ phần TEXO Tư vấn và Đầu tư; tên Trung tâm, VPĐT, Phòng Kỹ thuật là nội bộ (app Kiểm tra bắt lỗi này ở tiêu chí HT06).
- Đơn vị lập (nội bộ): Trung tâm 01, 02, 03, 05–12, 18, 19.

## Cấu trúc
- Loại đề cương TVGS gồm cả giám sát khảo sát phục vụ thiết kế (địa hình, địa chất); phần chung ở `core/khao_sat.py`.
- `core/` – lõi dùng chung; `core/data/` – khung 66 tiêu chí, thư viện 69 hạng mục (12 hạng mục soạn tay ở `hang_muc_soan_tay.json`, ghép bằng `python -m core.them_hang_muc ghep`), mục Nâng cao, danh mục pháp lý, bộ quy tắc sửa lỗi chính tả – văn bản cũ (`sua_loi_noi_dung.json`), `VERSION.json`.
- Đề cương xuất ra: A4, lề trên 20 mm, dưới 20 mm, trái 30 mm, phải 20 mm.
- `core/kho_phap_ly.py`, `core/doi_chieu_kho.py`, `du_lieu/kho_phap_ly.csv` – đọc kho, đối chiếu, bản lưu khi mất mạng; `tests/` – kiểm thử.
- `_build/` – dựng lại thư viện từ đề cương nguồn, sổ đề cương nguồn, lệnh cập nhật `cap_nhat.py`.
- `_skills/` – mã nguồn 2 skill (lệnh đồng bộ chép lõi sang và đóng gói .skill).
- `CAP_NHAT.md` – cơ chế cập nhật; `CHANGELOG.md` – lịch sử phiên bản; `NHAT_KY.md` – nhật ký làm việc.
- `_luu_tru/` – bản cũ trước mỗi lần cập nhật lớn; `packages.txt` – gói LibreOffice cho Streamlit Cloud để mục lục có số trang.
- `Ket_qua_kiem_tra/` – phiếu kiểm tra 16 bộ đề cương mẫu; `De_cuong_mau_vi_du/` – 4 đề cương mẫu (dự án giả định).

_Người xây dựng: Hoàng Đức Vũ – Phòng Kỹ thuật._
