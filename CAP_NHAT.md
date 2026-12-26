# Cơ chế cập nhật – Bộ công cụ Đề cương TVGS, QLDA TEXO

Mọi cập nhật do anh Vũ chỉ đạo, Claude thực hiện. Một bộ dữ liệu duy nhất (`core/data/`) dùng chung cho 2 app và 2 skill, nên chỉ sửa một chỗ rồi đồng bộ.

## 1. Bộ dữ liệu
| File | Nội dung |
|---|---|
| `core/data/VERSION.json` | Phiên bản, ngày, người xây dựng, số đề cương nguồn |
| Kho pháp lý dùng chung (Google Sheets, trang `Kho`) | **Nguồn duy nhất về tình trạng hiệu lực, văn bản thay thế.** Đọc bằng `core/kho_phap_ly.py`, đối chiếu bằng `core/doi_chieu_kho.py` |
| `du_lieu/kho_phap_ly.csv` | Bản lưu của kho, dùng khi mất mạng; app tự làm mới, không sửa tay |
| `core/data/phap_ly.json` | Chỉ để **chọn** căn cứ nào đưa vào đề cương (`hien_hanh`), kèm tên, ngày ban hành; `khong_tu_doi`: văn bản app Tạo giữ nguyên dù kho có bản thay thế, kèm lý do |
| `core/data/so_hieu_luc.json` | Văn bản nào đang dùng ở hạng mục nào (sinh tự động); tình trạng trong đó là bản chép lúc quét |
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
1. Ghi vào kho pháp lý trước: dòng của văn bản cũ (Tình trạng, Ngày hết hiệu lực, Ký hiệu thay thế), dòng của văn bản mới. Hai app nhận ngay, không phải sửa mã.
   Văn bản mới cần nằm trong danh mục căn cứ của đề cương thì thêm vào `hien_hanh` của `phap_ly.json` (ký hiệu, ngày, nội dung, nhóm, mẫu B/N), bỏ dòng văn bản cũ. Sửa `ngay_cap_nhat`.
2. Nếu văn bản cũ còn trong thư viện nội dung: thêm luật thay thế vào `REPL` trong `_build/build_library.py` và `_build/build_snippets.py`, chạy `dung-lai`.
3. `python _build/cap_nhat.py dong-bo "Cập nhật pháp lý: …" minor`.
4. Đối chiếu bằng Công cụ Rà soát căn cứ pháp lý.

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
2. Thêm mỗi lỗi một dòng vào `thay_cum` của `core/data/sua_loi_noi_dung.json` (`loai`: chinh_ta | phap_ly | trinh_bay; cụm `sai` được khớp trọn từ, nên ghi đủ chữ, đủ dài để không trùng chữ đúng). Văn bản hết hiệu lực thì ghi vào kho pháp lý.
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

## 5. Kho pháp lý và hiệu lực văn bản, tiêu chuẩn
**Quy tắc:** `phap_ly.json`, `so_hieu_luc.json` và kho khác nhau thì theo kho. Không lập sổ hiệu lực riêng.

Kho: Google Sheets `1b1t6wjZ9l--Jyg2eEKtnTM-c4wU8be7wHlE3kJeUPH4`, trang `Kho`, cột A:J, cách ghi ở trang `Huong dan` và skill `texo-rasoat-phaply`. Tác vụ lịch rà ngày 2 hằng tháng. App tự lấy kho khi mở, giữ tối đa 5 phút; mất mạng hoặc kho thiếu quá 30% số dòng thì dùng bản lưu; thiếu vài dòng thì dùng dòng cũ của bản lưu. Màn hình chỉ hiện số văn bản và ngày cập nhật, không thêm nút.

**App Tạo** (`doi_so_hieu` trong `core/generator.py`, chạy trước khi lập mục lục):
- Đổi khi kho báo hết hiệu lực tại ngày xuất và cột J dẫn tới đúng một văn bản. Đổi loại, tên, số hiệu, ngày ban hành; không đụng câu chữ, trị số. Không có ngày ban hành của bản mới thì bỏ ngày cũ.
- Giữ nguyên và báo trên màn hình: tách thành nhiều văn bản; câu có dẫn điều, khoản, mục, bảng, phụ lục cụ thể; không rõ bản thay thế; bản thay thế cũng hết hiệu lực một phần; câu nói về quan hệ thay thế, sửa đổi; văn bản trong `khong_tu_doi`.
- Đề cương là tài liệu gửi Chủ đầu tư: không in ghi chú nào về kho, nguồn tra, "chưa xác định", "cần đối chiếu".

**App Kiểm tra** (`ra_soat`): chỉ báo, không sửa hồ sơ. Xét tại ngày lập ghi trên bìa: lập trước ngày văn bản mới có hiệu lực thì không tính lỗi; bìa không ghi ngày thì xét theo hôm nay; bìa chỉ ghi năm trùng năm thay thế thì báo xem lại tháng lập. Kho chưa có thì ghi đề nghị kiểm tra thêm.

**Lệnh** (chạy trong thư mục chứa `core`; thêm `--kho kho.json` khi máy không vào được docs.google.com):
```bash
python -m core.hieu_luc can-tra          # văn bản thư viện đang dùng mà kho chưa có, chưa rõ hoặc báo hết hiệu lực
python tests/thu_doi_chieu_kho.py        # kiểm thử, chạy sau mỗi lần sửa kho_phap_ly.py, doi_chieu_kho.py
```
**Làm sạch thư viện:** văn bản app phải đổi mỗi lần xuất thì sửa tại gốc bằng một dòng `loai: phap_ly` trong `sua_loi_noi_dung.json`; chỉ đổi ký hiệu, không sửa trị số, câu chữ. Sau đó xuất thử đủ hạng mục và so với bản trước.

`core/kho_phap_ly.py` là bản sao của tệp cùng tên trong app Rà soát căn cứ pháp lý (`D:\My Agents\TEXO_rasoat_phaply`). Sửa ở app đó rồi chép sang, hai tệp phải giống hệt nhau.

Trước khi `dong-bo`: so `core` và SKILL.md của hai skill trên tài khoản với `_skills`; SKILL.md trên tài khoản mới hơn thì chép vào `_skills` trước, vì `dong-bo` đóng gói theo `_skills`.

Lệnh `dong-bo` chép luôn `CAP_NHAT.md` này sang hai skill; chỉ sửa ở bộ công cụ.
