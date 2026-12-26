# Nhật ký phiên bản – Bộ công cụ Đề cương TVGS

## 1.10.0 – 24/12/2026
- Nối kho pháp lý dùng chung: app Tạo tự đổi số hiệu văn bản, tiêu chuẩn đã hết hiệu lực khi có đúng một bản thay thế, còn lại giữ nguyên và báo người soạn; app Kiểm tra báo tình trạng theo kho, xét ngày lập đề cương; bỏ danh mục hết hiệu lực riêng; đổi tên Công cụ Rà soát căn cứ pháp lý ở mọi nơi

## 1.9.1 – 23/12/2026
- Đưa bản 1.9.0 vào bộ công cụ và hai app: neo đất, O-cell, BTCT lắp ghép, nền xưởng, mái – tường bao, cầu trục – bệ máy, giám sát khảo sát địa hình, địa chất; hợp nhất kết cấu thép, cáp dự ứng lực; file Word không còn hỏi cập nhật trường, mục lục có số trang

## 1.8.1 – 22/12/2026
- Đổi nốt 23 dòng TCVN 4085:2011 dẫn mục sang 2025; quy tắc: đề cương xuất ra không in ghi chú về tra cứu hiệu lực

## 1.8.0 – 22/12/2026
- Rà hiệu lực: tra thêm 113 văn bản, tiêu chuẩn; đổi ký hiệu 10 tiêu chuẩn hết hiệu lực sang bản hiện hành, không sửa nội dung chi tiết; trả lại hai chỗ sửa nội dung của 1.7.0; trang đăng nhập giống app Lập Biên bản Hiện trường

## 1.7.0 – 21/12/2026
- Cập nhật hiệu lực: thống nhất một bản cho TCVN 9360, 9364, 8859, 5308, 2622, QCVN 06; sửa tần suất thử độ chặt cấp phối đá dăm theo TCVN 8859:2023; app Kiểm tra bắt thêm 6 nhóm bản cũ

## 1.6.0 – 21/12/2026
- Phiếu thử kín, thử áp, lắp đặt thang máng cáp không còn dồn cột: bề rộng cột tính theo nội dung; in đủ mọi phiếu kiểm tra, tiêu chuẩn của hạng mục (trước chỉ in 4 phiếu đầu). Thêm sổ hiệu lực văn bản, tiêu chuẩn (core/hieu_luc.py, so_hieu_luc.json)

## 1.5.1 – 21/12/2026
- Đầu trang, chân trang in đủ tên dự án, tên gói thầu, không cắt theo số ký tự; bìa và tờ lót phê duyệt của TVGS, QLDA, bản gộp dùng chung một mẫu; ô gợi ý trên app và file mẫu không còn số liệu của dự án thật

## 1.5.0 – 21/12/2026
- Hai app có phần QLDA: app Tạo chọn TVGS, QLDA hoặc cả hai (hai tập, một tập), chọn từng đầu mục và biểu mẫu, lưu và mở lại thông tin dự án; app Kiểm tra tự nhận loại đề cương, chấm cả hai phần. Làm sạch thư viện TVGS: dẫn chiếu mục không có, nhận xét riêng của dự án nguồn ở mục tường vây, TCVN 4519:1988, từ "giao diện", câu "0 tai nạn"

## 1.4.0 – 21/12/2026
- Gộp đề cương QLDA (giai đoạn thực hiện dự án) vào bộ công cụ: lập TVGS, QLDA hoặc cả hai (hai tập, hoặc một tập khi thêm --gop); chấm đề cương QLDA và đề cương gộp, có phiếu Word; phiếu và đề cương không lẫn tên phòng ở đầu trang khi chạy liền nhau; bỏ nhận nhầm ô "Quyết định, phê duyệt" thành tên Chủ đầu tư

## 1.3.3 – 08/12/2026
- Gạch đầu dòng ngoài bảng không còn treo dòng: dòng đầu lùi 0,63 cm, các dòng sau về sát lề trái (trước đây thụt theo chữ sau dấu "-", anh em phải sửa tay)
- Mục "Giải thích và thuật ngữ" (CĐT, TEXO, NT, Ngày) không còn bị đánh số thành tiêu đề 8.1.7…; thay đủ {CDT}, {DU_AN} ở mọi tiêu đề
- Phần nghiệm thu: tách tiêu đề 4.2, 4.3 bị dính nội dung a), b) thành tiêu đề + đoạn riêng
- Bỏ chú thích "(Ký, ghi rõ họ tên, đóng dấu)" ở tờ lót phê duyệt và "(Ký, ghi rõ họ tên)" ở phiếu kiểm tra
- `_build/build_snippets.py`: thêm `chuan_hoa()` – sửa tận gốc kiểu bóc nhầm thuật ngữ đánh số và tiêu đề dính nội dung khi dựng lại thư viện

## 1.3.2 – 14/11/2026
- Bìa và tờ lót: dòng địa điểm, tháng lập ghim ở chân trang (khung đoạn neo lề dưới), không còn nằm sát khối chữ ký; skill kiểm tra soi thêm điểm này

## 1.3.1 – 13/11/2026
- Tờ lót phê duyệt: ô "ĐẠI DIỆN TƯ VẤN GIÁM SÁT" rộng hơn để tên Công ty nằm trọn một dòng (không rơi chữ "ĐẦU TƯ"); skill kiểm tra soi thêm khối chữ ký tờ lót

## 1.3.0 – 12/11/2026
- Sửa lỗi chính tả, gõ phím và 15 viện dẫn văn bản hết hiệu lực trong thư viện; thêm bộ quy tắc dùng chung `core/data/sua_loi_noi_dung.json` + `core/sua_loi.py` (app Tạo tự làm sạch thư viện khi nạp; app Kiểm tra soi lỗi chính tả đã biết); bộ kiểm tra nhận cả cách ghi số hiệu lệch chuẩn ("NĐ 136/2020/CP", "40/2013/ QH13"); +12 văn bản hết hiệu lực trong `phap_ly.json`
- Khổ giấy A4 lề trên 20 mm, dưới 20 mm, trái 30 mm, phải 20 mm; độ rộng bảng tính lại theo lề mới; sửa số trang chân trang bị to
- `_build`: dựng lại thư viện tự áp bộ quy tắc sửa lỗi; `dong-bo` chép đè lõi sang skill (không cần quyền xóa)

## 1.2.0 – 23/10/2026
- Đăng nhập gọn (logo, tên app, mật khẩu); thanh bên sau đăng nhập: người ký kiểm + Trợ lý AI tùy chọn (Claude/Gemini/ChatGPT/tương thích OpenAI); AI bổ sung nhận xét chuyên môn vào phiếu và phần trọng tâm giám sát vào đề cương; giảm hiển thị tên người xây dựng

## 1.1.0 – 23/10/2026
- Thêm 8 đề cương mới (TT05, TT06 ×3, TT09 ×2, TT10 ×2) – 16 bộ nguồn; thư viện 60 hạng mục (cọc ép 2026, công tác đất, quan trắc, nhóm trạm XLNT: bể, thử kín, ống, thiết bị, PLC/SCADA, chạy thử, ITP; điểm HP/WP/RP); tách skill texo-lap-decuong; tiêu chí HT06 không lộ đơn vị nội bộ; đề cương phát hành chỉ mang tên Công ty TEXO; danh sách Trung tâm 01–03, 05–12, 18; ghi người xây dựng Hoàng Đức Vũ; nhắc rà soát pháp lý bằng Công cụ Rà soát căn cứ pháp lý; cơ chế cập nhật cap_nhat.py

## 1.0.0 – 23/10/2026
- Phiên bản đầu: khung 65 tiêu chí, thư viện 50 hạng mục từ 8 bộ đề cương (TT02, TT03, TT08, TT09 ×3, TT12 ×2); app Tạo, app Kiểm tra, skill texo-kiemtra-decuong.
