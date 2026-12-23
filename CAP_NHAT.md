# Cơ chế cập nhật – Bộ công cụ Đề cương TVGS, QLDA TEXO

Mọi cập nhật do anh Vũ chỉ đạo, Claude thực hiện. Một bộ dữ liệu duy nhất (`core/data/`) dùng chung cho 2 app và 2 skill, nên chỉ sửa một chỗ rồi đồng bộ.

## 1. Bộ dữ liệu
| File | Nội dung |
|---|---|
| `core/data/VERSION.json` | Phiên bản, ngày, người xây dựng, số đề cương nguồn |
| `core/data/phap_ly.json` | Văn bản hiện hành / hết hiệu lực (thay bằng gì) / cần rà soát; `ngay_cap_nhat` |
| `core/data/khung_tieuchi.json` | 66 tiêu chí khung chuẩn (B bắt buộc, N nâng cao); khóa `khao_sat` là phần khác khi chấm đề cương giám sát khảo sát |
| `core/data/thu_vien_hang_muc.json` | 69 hạng mục giám sát chi tiết (sinh tự động – không sửa tay, sửa ở nguồn) |
| `core/data/hang_muc_soan_tay.json` | Nguồn sửa của 12 hạng mục soạn tay, câu đi kèm giữa các hạng mục, dòng cần bỏ; ghép vào thư viện bằng `core/them_hang_muc.py` |
| `core/data/noi_dung_nang_cao.json` | Các mục của mẫu Nâng cao (sinh tự động) |
| `core/data/sua_loi_noi_dung.json` | Bộ quy tắc sửa lỗi chính tả, gõ phím, trình bày, văn bản pháp lý cũ (sai → đúng); dùng chung: app/skill Tạo tự làm sạch thư viện khi nạp, app/skill Kiểm tra soi lỗi trong đề cương đoàn lập |
| `core/data/qlda_noi_dung.json` | Thư viện QLDA: 16 nhóm việc, quy trình, biểu mẫu, bảng phân công, thẩm quyền, thời hạn (sửa trực tiếp) |
| `core/data/qlda_tieu_chi.json` | Tiêu chí chấm đề cương QLDA, từ cần sửa, câu cam kết cần soi |
| `_build/so_de_cuong_nguon.json` | Sổ các đề cương nguồn đã quét: đơn vị, mẫu, điểm, đã đưa vào thư viện chưa |
| `_build/thu_vien_bo_sung.json` | Hạng mục soạn tay (từ đề cương PDF không bóc bảng tự động được) |
| `CHANGELOG.md` | Lịch sử phiên bản |

## 2. Các tình huống
**a) Có văn bản pháp luật mới / văn bản hết hiệu lực**
1. Thêm vào `hien_hanh` (ký hiệu, ngày, nội dung, nhóm, mẫu B/N); chuyển văn bản cũ sang `het_hieu_luc` kèm `thay_the`; văn bản chưa chắc chắn → `can_ra_soat`. Sửa `ngay_cap_nhat`.
2. Nếu văn bản cũ còn trong thư viện nội dung: thêm luật thay thế vào `REPL` trong `_build/build_library.py` và `_build/build_snippets.py`, chạy `dung-lai`.
3. `python _build/cap_nhat.py dong-bo "Cập nhật pháp lý: …" minor`.
4. Đối chiếu bằng TEXO Legal Reviewer.

**b) Cập nhật tiêu chuẩn của một hạng mục**
- Hạng mục bóc từ đề cương: sửa tiêu chuẩn trong đề cương nguồn tốt nhất (hoặc thêm luật thay chữ trong `REPL`), chạy `dung-lai`.
- Hạng mục soạn tay: sửa `_build/thu_vien_bo_sung.json`, chạy `dung-lai`.
- `dong-bo "Cập nhật tiêu chuẩn …"`.

**c) Có đề cương mẫu mới của Trung tâm**
1. Chép vào `D:\My Agents\TEXO_De cuong` (đặt tên bắt đầu bằng mã Trung tâm, ví dụ `TT18 …`; bộ nhiều file thì để chung một thư mục con).
2. `python _build/cap_nhat.py quet` → xem `_build/BAO_CAO_NGUON.md` (điểm, mẫu, văn bản 2026, mới).
3. Claude đọc đề cương mới, so với thư viện: hạng mục nào tốt hơn/mới (bảng rõ ràng, căn cứ 2026, có điểm HP/WP) thì khai báo nguồn trong `MODULES` của `_build/build_library.py`; mục quản lý nâng cao tốt hơn thì khai báo trong `_build/build_snippets.py`.
4. `dung-lai` → chạy thử app Tạo và app Kiểm tra → `dong-bo "Thêm đề cương … vào thư viện" minor`.
5. Đánh dấu `da_dua_vao_thu_vien` trong sổ nguồn, ghi `NHAT_KY.md`.

**d) Thêm/đổi tiêu chí khung chuẩn** – sửa `khung_tieuchi.json`, chạy thử trên các đề cương trong sổ nguồn, `dong-bo`.

**e) Có người báo lỗi chính tả, gõ phím, văn bản cũ trong đề cương/thư viện**
1. Đối chiếu từng lỗi với thư viện (đúng mới sửa); quét thêm lỗi cùng kiểu ở các hạng mục khác.
2. Thêm mỗi lỗi một dòng vào `thay_cum` của `core/data/sua_loi_noi_dung.json` (`loai`: chinh_ta | phap_ly | trinh_bay; cụm `sai` được khớp trọn từ, nên ghi đủ chữ, đủ dài để không trùng chữ đúng). Văn bản hết hiệu lực thì thêm cả vào `het_hieu_luc` của `phap_ly.json`.
3. Áp dụng ngay vào dữ liệu: `python -c "import json,core.sua_loi as S; [json.dump(S.ap_dung(json.load(open(f,encoding='utf-8'))),open(f,'w',encoding='utf-8'),ensure_ascii=False,indent=1) for f in ['core/data/thu_vien_hang_muc.json','core/data/noi_dung_nang_cao.json']]"` (chạy trong thư mục chứa `core`).
4. `dung-lai` vẫn an toàn: lõi tự áp bộ quy tắc mỗi khi nạp thư viện, nên lỗi đã khai báo không quay lại dù đề cương nguồn chưa sửa.
5. `dong-bo "Sửa lỗi chính tả …" patch` (chạy trong bộ công cụ – app dùng thẳng `core` nên tự có bản mới) → khởi động lại app, gửi lại hai file .skill.

**f) Thêm mảng mới từ tài liệu anh em gửi (Word, bản tổng hợp bằng AI)**
1. Lập danh mục: `python -c "import json;[print(m['id'],m['nhom'],m['ten']) for m in json.load(open('core/data/thu_vien_hang_muc.json',encoding='utf-8'))['hang_muc']]"`. Đối chiếu từng mảng: chưa có thì thêm; đã có mà sơ sài thì hợp nhất vào đúng mục cũ, giữ mã, tên, vị trí; đã có và tốt hơn thì giữ bản cũ.
2. Chỉ lấy nội dung giám sát, thí nghiệm, xử lý khi không đạt, hồ sơ. Không lấy: lập luận, ví dụ tính, kinh nghiệm, tên và số liệu của dự án riêng, trị số tham khảo không có trong tiêu chuẩn (ghi "theo thiết kế"; trị số lưu ở `references/tri_so_tham_khao.md`).
3. Soạn vào `core/data/hang_muc_soan_tay.json` theo khuôn các mục đang có: nhóm dòng CHUẨN BỊ – VẬT LIỆU, THIẾT BỊ – GIÁM SÁT THI CÔNG – THÍ NGHIỆM, NGHIỆM THU – XỬ LÝ KHI KHÔNG ĐẠT – HỒ SƠ; mỗi dòng có `muc`, `pp`, `tc`, `hs`, `diem` (HP, WP, RP; ký hiệu H, W của tài liệu gửi đổi thành HP, WP).
4. Rà mục cũ có liên quan: thêm câu vào khóa `kem` (chỉ in khi đề cương có hạng mục đi kèm), biểu mẫu vào `BM_KEM`, gợi ý theo quy mô vào `de_xuat_hang_muc` trong `core/generator.py`.
5. `python -m core.them_hang_muc kiem`, rồi `ghep`. Lệnh tự chặn văn bản hết hiệu lực, trị số tham khảo, tên đơn vị khác. Sau đó `python -m core.hieu_luc quet` và tra văn bản mới.
6. Xuất thử một đề cương có và một đề cương không có mảng mới; bản không có phải giống bản trước khi sửa.

Lệnh `dung-lai` tự ghép lại các hạng mục soạn tay ở bước cuối.

## 3. Lệnh
```bash
python _build/cap_nhat.py quet                        # dò, chấm đề cương nguồn, ghi sổ + BAO_CAO_NGUON.md
python _build/cap_nhat.py dung-lai                    # dựng lại thư viện hạng mục và mục nâng cao
python _build/cap_nhat.py dong-bo "nội dung" [patch|minor|major]   # tăng phiên bản, CHANGELOG, chép lõi sang skill, đóng gói .skill
```
Biến `DC_SRC` đổi thư mục đề cương nguồn nếu cần. Sau `dong-bo`: cài lại hai file `texo-kiemtra-decuong.skill`, `texo-lap-decuong.skill`; khởi động lại app.

## 4. Phần QLDA
- `core/qlda.py` bố cục Word; `core/so_do.py` sơ đồ, lưu đồ; `core/gop.py` ghép hai tập hoặc một tập; `core/qlda_checker.py`, `core/qlda_report.py` chấm và xuất phiếu.
- Trong quy trình, `ai` chỉ nhận: Nhà thầu, TVGS, QLDA, Thiết kế, CĐT; `tra` là số bước quay về khi chưa đạt, không lớn hơn bước hiện tại. Lưu đồ tự vẽ lại.
- Văn bản pháp luật chỉ dùng cho QLDA: thêm `"chi": "QLDA"` trong `phap_ly.json` để không vào đề cương TVGS.
- Đổi tên mục trong đề cương TVGS thì sửa cả `BO_TRUNG`, `DOI_TEN` trong `core/gop.py`.
- Sau khi sửa: chạy thử bốn trường hợp TVGS, QLDA, hai tập, một tập rồi mới `dong-bo`.

## 5. Cập nhật hiệu lực văn bản, tiêu chuẩn
Sổ `core/data/so_hieu_luc.json` ghi mọi văn bản, tiêu chuẩn thư viện đang viện dẫn: tình trạng, văn bản thay thế, nguồn, ngày tra, hạng mục đang dùng. Mỗi lần `dong-bo` sổ tự quét lại, kết quả đã tra được giữ nguyên.

Chạy trong thư mục chứa `core`:
```bash
python -m core.hieu_luc quet                 # quét lại thư viện
python -m core.hieu_luc can-tra 90           # chưa tra, tra quá 90 ngày, hoặc hết hiệu lực mà thư viện còn dùng
python -m core.hieu_luc ghi "TCVN …" con|het|khong-ro "thay bằng … / ghi chú" "nguồn"
```
Cách làm một đợt:
1. `can-tra`, chia nhóm: luật, nghị định, thông tư; QCVN; TCVN theo hạng mục. Làm từ văn bản dùng nhiều nhất.
2. Tra từng văn bản ở nguồn chính thức: trang của Viện Tiêu chuẩn Chất lượng Việt Nam, Cổng Thông tin điện tử Chính phủ, cơ sở dữ liệu văn bản pháp luật, Bộ Xây dựng. Kết quả tìm kiếm chung chỉ để định hướng. Không tra được thì ghi `khong-ro`, không đoán.
3. `ghi` ngay sau mỗi văn bản, để dừng giữa chừng vẫn làm tiếp được.
4. Văn bản hết hiệu lực: thêm vào `het_hieu_luc` của `phap_ly.json` (app Kiểm tra bắt lỗi). Trong thư viện chỉ đổi ký hiệu sang bản hiện hành (luật thay chữ trong `REPL` của `_build/build_library.py`, kèm điều kiện bỏ qua dòng "/ mục", "/ bảng"); không sửa câu chữ, trị số. Dòng có dẫn điều, mục, bảng thì giữ nguyên, đưa vào `can_ra_soat` và báo anh Vũ quyết.
   Trang VSQI hay lỗi khi mở nhiều trang cùng lúc: mở từng trang; trang lỗi thì tìm bằng công cụ tìm kiếm giới hạn tên miền tieuchuan.vsqi.gov.vn (đoạn trích có dòng Tình trạng) và ghi nguồn là "qua công cụ tìm kiếm".
5. Sửa `ngay_cap_nhat`, tạo thử đề cương đủ hạng mục, `dong-bo "Cập nhật hiệu lực văn bản …" minor`.
6. Đề cương xuất ra là tài liệu gửi Chủ đầu tư: danh mục căn cứ được coi là cập nhật tại thời điểm xuất. Không in vào đề cương bất kỳ ghi chú nào về sổ hiệu lực, nguồn tra, "chưa xác định", "cần đối chiếu". Mục còn vướng (dẫn sai văn bản, hết hiệu lực không có bản thay) chỉ ghi trong sổ, `can_ra_soat` và báo anh Vũ. Sau khi tạo thử, quét chữ trong đề cương xuất ra để chắc không lọt các cụm này.

Nhịp làm: ba tháng một lần, hoặc khi có luật, nghị định mới.

Lệnh `dong-bo` chép luôn `CAP_NHAT.md` này sang hai skill; chỉ sửa ở bộ công cụ.
