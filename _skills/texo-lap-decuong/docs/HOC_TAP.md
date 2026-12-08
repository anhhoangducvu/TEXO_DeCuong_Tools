# Sổ học tập – texo-lap-decuong (lõi dùng chung với app Tạo/Kiểm tra đề cương)

## A. Phản hồi người dùng
- 08/12/2026 (người dùng app, phản ánh qua người xây dựng): gạch đầu dòng ngoài bảng bị treo dòng – dòng thứ hai trở đi thụt vào thẳng chữ sau dấu "-", anh em phải sửa tay từng đoạn sau khi xuất từ Streamlit. Trong bảng không bị.
- 08/12/2026: mục "Giải thích và thuật ngữ" ra "8.1.7. CĐT: Là tất cả các phòng ban của {CDT} … {DU_AN}" – vừa bị đánh số như tiêu đề, vừa còn mã chưa thay.
- 08/12/2026: bỏ các chú thích "(Ký, ghi rõ họ tên, đóng dấu)" / "(Ký, ghi rõ họ tên)" ở khối ký; chỉ chừa khoảng trống để ký.

## B. Bài học kỹ thuật
- 08/12/2026 – Nguyên nhân treo dòng: `Doc.b()` trong `core/generator.py` đặt `left_indent 0,63 cm` + `first_line_indent −0,45 cm` (hanging). Lỗi nằm ở lõi, không phải Streamlit (app dùng thẳng lõi). Sửa: `left_indent 0`, `first_line_indent 0,63 cm (+0,6 cm mỗi cấp)` → dòng đầu lùi, các dòng sau về sát lề trái. Ô bảng dùng `K.cp()` nên không bị.
- 08/12/2026 – Nguyên nhân "{CDT}" còn sót: trong `snippet()`, nhánh `"h"` (tiêu đề) gọi `h()`/`sub()` không qua `fill()`; chỉ `p()`/`b()`/bảng mới thay mã. Sửa: `fill()` ở `h()`, `sub()` và nhánh `"h"` của `snippet()`.
- 08/12/2026 – Nguyên nhân "8.1.7.": `_build/build_snippets.py` bóc danh sách thuật ngữ đánh số "1. CĐT: …" thành loại `"h"`. Sửa hai lớp: (1) dữ liệu `noi_dung_nang_cao.json` mục `khoi_luong` đổi 4 dòng sang `"b"`; (2) lõi có `_la_dinh_nghia()` – dòng `"h"` dạng "thuật ngữ ≤ 15 ký tự: giải thích" tự chuyển thành gạch đầu dòng, nên dù `dung-lai` bóc sai lại thì đề cương vẫn đúng.
- Bài học chung: mọi chuỗi từ thư viện đi ra văn bản phải qua `fill()`; khi kiểm thử, quét file xuất tìm `\{[A-Z_]+\}` (đã làm: 0 mã sót, tự kiểm 100/100).

- 08/12/2026 – Gốc lỗi ở bản dựng: `_build/build_snippets.py` coi mọi dòng bắt đầu bằng số "1.", "4.2." và ngắn < 110 ký tự là tiêu đề (`"h"`) → danh sách thuật ngữ đánh số thành tiêu đề; dòng "4.2. Tên mục: a) …" thì thành tiêu đề quá dài rồi bị hạ thành đoạn thường, mất số mục. Sửa tận gốc: thêm `chuan_hoa()` cuối bước dựng (thuật ngữ → `"b"`; tiêu đề dính "a) …" → tách tiêu đề + từng đoạn a), b)…). Đã áp lại cho dữ liệu hiện tại, không cần chạy `dung-lai`.

## C. Học từ hệ thống khác
- (chưa có)

## D. Trăn trở – chỉ ghi, chưa làm
- Mục "1.2. Các nội dung cần phối hợp thực hiện, thống nhất giữa TVGS, Nhà thầu…" (chuan_bi_thi_cong) dài > 110 ký tự nên ra đoạn thường – chấp nhận được, chưa sửa.
- Thư mục cha `D:\My Agents\TEXO_De cuong` hiện chỉ còn `For training` + bộ công cụ, không thấy 16 đề cương nguồn → chưa chạy thử `dung-lai` toàn bộ với hàm `chuan_hoa()` mới; khi có nguồn thì chạy thử và so `noi_dung_nang_cao.json`.
- Bộ kiểm tra (`checker.py`) chưa có tiêu chí bắt mã `{…}` sót và đoạn treo dòng – có thể thêm để kiểm cả đề cương do Trung tâm tự soạn.

## E. Đề xuất chờ duyệt
- Thêm vào `checker.py` tiêu chí "còn mã chưa thay {…}" (lỗi nặng) và "đoạn gạch đầu dòng treo dòng" (lỗi trình bày).
