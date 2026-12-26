# Nhật ký – Bộ công cụ Đề cương TVGS

## 24/12/2026 – v1.10.0
**Anh Vũ yêu cầu:** nối kho pháp lý dùng chung vào hai app đề cương và hai skill; app Tạo tự đổi số hiệu đã hết hiệu lực, app Kiểm tra chỉ báo và xét ngày lập; không thêm nút; đổi hết tên cũ của công cụ rà soát.
**Đã làm:**
- Trước khi sửa: lõi trên máy, trong `_skills` và trong hai skill trên tài khoản giống hệt nhau; chỉ hai SKILL.md trên tài khoản mới hơn (sửa 24/12), đã chép về `_skills`.
- Kho: thêm cột J "Ký hiệu thay thế", cập nhật trang Huong dan, tác vụ lịch hằng tháng. Sửa Thông tư 10/2021/TT-BXD thành Hết hiệu lực một phần. Điền QCVN 06:2021/BXD, TCVN 2622:1987. Bổ sung ngày, bản thay thế của Nghị định 46/2015, 15/2021, 175/2024.
- Lõi: thêm `core/kho_phap_ly.py`, `core/doi_chieu_kho.py`, `du_lieu/`, `tests/`. `phap_ly.json` chỉ còn danh mục chọn căn cứ; `hieu_luc.py` lấy tình trạng từ kho; `dong-bo` chép thêm `du_lieu`, `scripts`.
- Thư viện: sửa "NĐ 09/2021" còn sót.
**Kiểm thử (ngoài máy Windows):** xuất TVGS, TVGS đủ 69 hạng mục (Cơ bản, Nâng cao), khảo sát, QLDA, hai tập, một tập: so với bản trước chỉ khác một chỗ "NĐ 09/2021"; không lọt ghi chú về kho. Gài 15 văn bản cũ khắp thư viện: đổi đúng, câu dẫn điều, mục, bảng giữ nguyên. Giả lập ngày 28/02 và 01/3/2027: Luật Đấu thầu chỉ đổi từ 01/3. Giả lập có mạng, mất mạng, kho mất 60% dòng, thiếu một dòng, mất cột J, chưa mở quyền: app vẫn chạy. Thời gian mở và xuất không đổi đáng kể. Chấm lại ba đề cương cũ.
**Còn lại:** thử trên máy anh Vũ khi có mạng; đẩy lên GitHub; hai văn bản chờ quyết (xem ghi chú bàn giao).
**Lưu bản cũ:** `_luu_tru/261224 ban cu v1.9.1/`. Thư mục `_luu_tru/261224 anh thu/` là ảnh thử phiếu, xóa được.

## 23/12/2026 – v1.9.1
**Anh Vũ yêu cầu:** thêm các mảng còn thiếu (neo đất, O-cell, lắp ghép, nhà xưởng, khảo sát), hợp nhất kết cấu thép và cáp dự ứng lực; đưa bản skill 1.9.0 vào bộ dựng và hai app.
**Đã làm:**
- Lấy lõi từ skill 1.9.0 đang lưu trên tài khoản. Lõi trên máy là bản 1.8.1 nguyên gốc, không có chỗ sửa riêng. Máy nhận luôn bản 1.8.2: `core/xuat_word.py`, file Word mở ra không còn hỏi cập nhật trường, mục lục có sẵn số trang.
- App Tạo: ô neo đất, O-cell, cầu trục – bệ máy; kết cấu lắp ghép; ba loại gói khảo sát (ẩn ô tầng, móng, kết cấu, tự đặt tên gói thầu, chỉ hiện hạng mục khảo sát). Nút chọn mẫu đổi theo đề xuất khi đổi loại công trình.
- App Kiểm tra: tự nhận đề cương giám sát khảo sát và chấm theo tiêu chí riêng.
- `_build/cap_nhat.py`: `dung-lai` tự ghép hạng mục soạn tay; `dong-bo` chép `CAP_NHAT.md` sang hai skill (trước đây hai bản lệch nhau).
- `requirements.txt` thêm pypdf; thêm `packages.txt` cho Streamlit Cloud.
**Kiểm thử:** app Tạo chạy 9 kiểu (cao tầng có neo và O-cell, nhà xưởng, ba loại khảo sát, QLDA, hai tập, một tập, mặc định), không lỗi, không có văn bản hết hiệu lực; app Kiểm tra chấm đề cương khảo sát.
**Còn lại:** chưa đẩy lên Streamlit; các văn bản chưa tra xem `python -m core.hieu_luc can-tra`; người chuyên môn đọc góp ý hạng mục mới.
**Lưu bản cũ:** `_luu_tru/261223 ban cu v1.8.1/`.

## 22/12/2026 – v1.8.0
**Anh Vũ yêu cầu:** chỉ cập nhật tình trạng hiệu lực của văn bản, tiêu chuẩn đang có trong đề cương, không sửa nội dung chi tiết; trang đăng nhập hai app giống app Lập Biên bản Hiện trường.
**Đã làm:**
- Trả lại hai chỗ sửa nội dung của bản 1.7.0 (cấp phối đá dăm: 800 m2, 22 TCN 346-06).
- Tra thêm 113 văn bản, tiêu chuẩn (VSQI, Cổng TTĐT Chính phủ, Bộ Xây dựng); kết quả từng mục ở `_build/tra_hieu_luc_261222.tsv` và `core/data/so_hieu_luc.json`.
- Đổi ký hiệu sang bản hiện hành, giữ nguyên câu chữ: TCVN 4085:2011 → 2025, 9398:2012 → 2026, 9393:2012 → 2026, 8819:2011 → 13567-1:2022, 5730:2008 → 2020, 8652:2012 → 2020, 7027:2013 → 2025, 8491-1:2011 → 2026, 8789:2011 → 12705-5:2019, 4091:1985 → TCXDVN 371:2006.
- Theo ý anh Vũ (đề cương coi như cập nhật tại thời điểm xuất), 23 dòng "TCVN 4085:2011 / mục…, bảng…" cũng đổi sang TCVN 4085:2025. Còn chờ anh quyết: Thông tư 11/2021/TT-BXD (đã thay bằng 36/2026/TT-BXD, nhưng câu trong thư viện nói về thí nghiệm); TCVN 3254:1989 (hết hiệu lực, không có bản thay thế). Hai mục này để ở mức "cần rà soát" trong app Kiểm tra.
- App Kiểm tra bắt thêm 10 tiêu chuẩn hết hiệu lực (`phap_ly.json`).
- Trang đăng nhập: thẻ trắng giữa nền sáng, logo, tên app, dòng mô tả, ô mật khẩu, nút xanh đậm, dòng người xây dựng – cùng hình thức app Lập Biên bản Hiện trường (`core/ui.py`, hàm `gate`).
**Kiểm thử:** tạo đề cương đủ 60 hạng mục (Cơ bản, Nâng cao, QLDA, hai tập, một tập): tự kiểm 100/100, không còn ký hiệu cũ ở dòng không dẫn mục; app Kiểm tra bắt được 7 bản cũ cài thử; trang đăng nhập chạy thử trên máy tính và màn hình điện thoại, sai mật khẩu báo lỗi, đúng mật khẩu vào app.
**Còn lại:** 77 mục chưa tra hoặc chưa rõ (QCVN, TCXD, TCN, một số TCVN nhiều phần ghi thiếu số phần, phần lớn văn bản luật). Kết quả lấy qua công cụ tìm kiếm có ghi rõ nguồn trong sổ.
**Lưu bản cũ:** `_luu_tru/261221 ban cu v1.6.0/` (bản 1.7.0 chỉ khác dữ liệu, xem CHANGELOG).

## 21/12/2026 (tối) – v1.7.0
**Anh Vũ yêu cầu:** làm tiếp việc rà hiệu lực theo sổ hiệu lực, trước hết là các tiêu chuẩn đang dùng lẫn hai bản.
**Đã làm:** tra và thống nhất một bản cho 6 tiêu chuẩn, quy chuẩn: TCVN 9360:2024, TCVN 9364:2024, TCVN 8859:2023, TCVN 5308:1991, TCVN 2622:1995, QCVN 06:2022/BXD và Sửa đổi 1:2023. Sửa kèm: TCVN 5687:2010 thành 2024, TCVN 4244:2021 (không có) thành 2005, "TCVN 232:1999" thành TCXD 232:1999.
**Đổi trị số:** cấp phối đá dăm, thử độ chặt khi thi công từ 800 m2 thành 2000 m2 một vị trí, phương pháp rót cát theo AASHTO T 191 (TCVN 8859:2023, mục 8.3.2). Bản toàn văn dùng để đối chiếu đăng tại vnce.vn, không phải trang của cơ quan ban hành.
**Nơi sửa:** `sua_loi_noi_dung.json`, `phap_ly.json` (6 dòng hết hiệu lực), `thu_vien_hang_muc.json`, `so_hieu_luc.json`, `_build/thu_vien_bo_sung.json`, `_build/build_library.py`.
**Kiểm thử:** tạo đề cương đủ 60 hạng mục mẫu Cơ bản, Nâng cao, QLDA, hai tập, một tập: không còn bản cũ, tự kiểm TVGS 100/100. App Kiểm tra bắt được bản cũ khi cài thử vào đề cương. Chưa chạy `dung-lai` vì không có đề cương nguồn.
**Việc đang chờ:** 161 văn bản, tiêu chuẩn chưa tra hoặc chưa rõ; luật, nghị định, thông tư chưa rà trong đợt này. TCVN 4086:2021, TCVN 9396:2012 cần tra lại do trang VSQI lỗi.
**Lưu bản cũ:** `_luu_tru/261221 ban cu v1.6.0/`.

## 21/12/2026 (chiều) – v1.6.0
**Anh Vũ yêu cầu:** sửa bảng thử kín, thử áp phần cơ điện bị dồn cột; chuẩn bị cập nhật hiệu lực luật, nghị định, thông tư, tiêu chuẩn.
**Đã làm:** thêm `chia_cot()` trong `core/texo_docx_kit.py`; sửa thẻ bố cục bảng; in đủ mọi phiếu kiểm tra; tạo sổ hiệu lực `core/data/so_hieu_luc.json` và lệnh `python -m core.hieu_luc`.
**Kiểm thử:** xuất đề cương đủ 60 hạng mục, đo toàn bộ 130 bảng TVGS và 59 bảng QLDA: không còn cột hẹp hơn từ dài nhất.
**Việc đang chờ:** rà hiệu lực 176 văn bản, tiêu chuẩn theo mục 5 của `CAP_NHAT.md`.
**Lưu bản cũ:** `_luu_tru/261221 ban cu v1.5.1/`.

## 21/12/2026 (chiều) – v1.5.1
**Anh Vũ yêu cầu:** tên dự án ở đầu trang bị cắt ("UDIC TOWER" còn "UDIC TO"); bìa, trang ký duyệt QLDA phải giống TVGS; ô gợi ý không dùng tên, giá trị của dự án thật.
**Nguyên nhân:** `core/generator.py` cắt tên ở 34 ký tự, tên gói thầu ở 60 ký tự; QLDA có hàm vẽ bìa riêng.
**Đã làm:** bỏ mọi chỗ cắt chữ ở nội dung in ra; một hàm bìa, tờ lót, đầu trang, chân trang dùng chung cho ba loại đề cương; thay ô gợi ý bằng dấu "…".
**Lưu ý:** đề cương TVGS xuất từ trước, có tên dự án hoặc tên công trình dài hơn 34 ký tự, đều bị cắt ở đầu trang; cần xuất lại hoặc sửa tay.
**Lưu bản cũ:** `_luu_tru/261221 ban cu v1.5.0/`.

## 21/12/2026 (chiều) – v1.5.0
**Anh Vũ yêu cầu:** sửa tiếp thư viện, sau đó làm app Streamlit cho cả QLDA và TVGS, cho chọn đầu mục khi tạo.
**Đã làm:** 21 quy tắc sửa câu chữ, dẫn chiếu trong `sua_loi_noi_dung.json`, áp vào thư viện (38 chỗ). App Tạo: ba loại đề cương, chọn nhóm việc, từng việc, biểu mẫu, bảng nhân sự, giai đoạn, báo cáo, thời hạn; lưu và mở lại thông tin `.json`. App Kiểm tra: tự nhận loại, phiếu QLDA và TVGS riêng. Thêm `core/nhap_lieu.py`; `requirements.txt` thêm pillow.
**Kiểm thử:** tạo đủ bốn kiểu xuất trên app; nạp thông tin CT3, đề cương QLDA ra giống bản lập bằng skill; chấm lại đề cương CT3 của đơn vị lập ra đúng các lỗi đã biết.
**Lưu bản cũ:** `_luu_tru/261221 ban cu v1.4.0/`.

## 21/12/2026 – v1.4.0
**Anh Vũ yêu cầu:** gộp skill lập đề cương QLDA vào skill đề cương đã có, không để skill riêng; đề cương dùng văn viết.
**Đã làm:** thêm vào lõi `qlda.py`, `so_do.py`, `gop.py`, `qlda_checker.py`, `qlda_report.py`, dữ liệu `qlda_noi_dung.json`, `qlda_tieu_chi.json`; `scripts/tao_de_cuong.py` có `--loai TVGS|QLDA|CA_HAI`, `--gop`; `scripts/kiem_tra.py` có `--loai`, `--hop-dong`. Luật Đấu thầu trong `phap_ly.json` đánh dấu chỉ dùng cho QLDA.
**Kiểm thử:** đề cương TVGS mẫu ra giống hệt bản 1.3.3; gói CT3 ra hai tập (44 và 213 trang) và một tập (246 trang).
**Lưu bản cũ:** `_luu_tru/261221 ban cu v1.3.3/`.
**Chưa làm:** hai app Streamlit chưa có phần QLDA. Đề xuất chờ duyệt: xem mục E trong `_skills/texo-lap-decuong/docs/HOC_TAP.md`.

## 08/12/2026 – v1.3.3
**Anh Vũ yêu cầu:** anh em xuất đề cương trên app bị gạch đầu dòng thụt vào một đoạn (trong bảng không bị), phải sửa tay; mục "8.1.7. CĐT: Là tất cả các phòng ban của {CDT}…" ra sai; bỏ chú thích "(Ký, ghi rõ họ tên, đóng dấu)". Xem cả bản dựng.
**Nguyên nhân:** không phải do Streamlit. (1) `core/generator.py` hàm gạch đầu dòng đặt treo dòng (lề trái 0,63 cm, dòng đầu −0,45 cm). (2) `_build/build_snippets.py` coi dòng đánh số "1. CĐT: …" là tiêu đề; nhánh tiêu đề trong lõi không thay mã {CDT}/{DU_AN}. (3) Cùng kiểu: "4.2. Tên mục: a) …" thành tiêu đề quá dài, bị hạ thành đoạn thường.
**Đã làm:** sửa lõi (không treo dòng; `fill()` cho mọi tiêu đề; `_la_dinh_nghia()` chặn thuật ngữ thành tiêu đề; bỏ chú thích ký ở tờ lót và phiếu kiểm tra); `build_snippets.py` thêm `chuan_hoa()`; áp lại `noi_dung_nang_cao.json` (4 dòng thuật ngữ, tách 4.2 và 4.3); chép lõi sang `_skills/`, đóng gói lại 2 file .skill 1.3.3; skill có thêm `docs/HOC_TAP.md`, `docs/GHI_CHU_BAN_GIAO.md`.
**Kiểm thử:** tạo đề cương Nâng cao (25 tầng, 2 hầm) – tự kiểm 100/100, 0 mã {…} sót, gạch đầu dòng xuống dòng sát lề, mục thuật ngữ là gạch đầu dòng, 4.2/4.3 là tiêu đề + đoạn a), b).
**Lưu bản cũ:** `_luu_tru/261208 ban cu v1.3.2/` (core, build_snippets.py, CHANGELOG, NHAT_KY, 2 file .skill cũ).
**Chưa làm:** chưa chạy `dung-lai` vì không thấy 16 đề cương nguồn trong thư mục cha; đề xuất thêm tiêu chí "còn mã {…}" và "gạch đầu dòng treo dòng" vào app Kiểm tra (chờ anh duyệt). Cần khởi động lại 2 app để nạp lõi mới.

## 14/11/2026 – v1.3.2
**Anh Vũ yêu cầu:** dòng "HÀ NỘI, THÁNG …" trên bìa và tờ lót phải nằm dưới cùng, không sát chỗ ký (lỗi ở cả skill và app).
**Đã làm:** `core/generator.py` thêm `_ghim_cuoi_trang()` – đoạn địa điểm, tháng lập đặt trong khung đoạn neo lề dưới, căn giữa; skill kiểm tra soi thêm điểm này; `dong-bo` lên 1.3.2, đóng gói lại 2 file .skill.
**Kiểm thử:** in thử bìa + tờ lót (dự án ngắn, ít dòng thông tin) – dòng tháng nằm ở chân trang, khối ký có khoảng trống rộng.

## 14/11/2026 – v1.3.1 (cập nhật app theo skill)
**Anh Vũ yêu cầu:** đưa vào app các thay đổi gần đây của skill (sửa lỗi chính tả, văn bản cũ, khổ giấy, khối chữ ký). Bộ công cụ đã chuyển sang `D:\My Agents\TEXO_De cuong\TEXO_DeCuong_Tools`.
**Đã làm:** chép lõi 1.3.1 vào `core/` (giữ `ui.py`, logo của app); `_build/build_library.py`, `build_snippets.py` áp bộ quy tắc sửa lỗi khi dựng lại thư viện; `cap_nhat.py dong-bo` chép đè lõi (không xóa); đồng bộ lõi sang `_skills/` và đóng gói lại 2 file .skill 1.3.1; cập nhật `CAP_NHAT.md` (mục e – báo lỗi chính tả), `CHANGELOG.md`, `README.md`, đường dẫn mới trong SKILL.md.
**Kiểm thử:** chạy thử 2 app (đăng nhập texo2026, tạo đề cương Nâng cao, mở trang kiểm tra) – không lỗi; đề cương ra A4 lề 20/20/30/20 mm, tên Công ty ở khối ký nằm một dòng; tự kiểm 100/100, 0 lỗi chính tả, 0 văn bản hết hiệu lực.
**Lưu bản cũ:** `_luu_tru/261114 ban cu v1.2.0/` (lõi, _build, _skills, tài liệu, 2 file .skill cũ); gói cập nhật `_luu_tru/261114 goi cap nhat de cuong v1.3.1.zip`.
**Có thể xóa khi anh thấy ổn:** gói zip trong `_luu_tru/`; 6 file trong `De_cuong_mau_vi_du/` và 16 phiếu trong `Ket_qua_kiem_tra/` là bản sinh từ v1.1–1.2 (còn lỗi chính tả, lề cũ) – nên tạo/kiểm lại bằng app mới rồi thay.
**Đề cương nguồn:** `dung-lai` mặc định đọc thư mục cha `D:\My Agents\TEXO_De cuong` (16 bộ đề cương nguồn cần nằm ở đó, hoặc đặt biến `DC_SRC`).

## 23/10/2026 (tối) – v1.2.0
**Anh Vũ yêu cầu:** màn hình đăng nhập gọn như app khối lượng; vào trong mới có thanh bên người ký kiểm; cho chọn AI; tên người xây dựng xuất hiện quá nhiều – giảm cho tinh tế.
**Đã làm:** đăng nhập chỉ còn logo, tên app, ô mật khẩu (không thanh bên); thanh bên sau đăng nhập: người kiểm tra, người duyệt (in vào phiếu) / đại diện TVGS ký tờ lót, người lập (app Tạo); Trợ lý AI tùy chọn (Claude, Gemini, ChatGPT, tương thích OpenAI – lấy danh sách model, kiểm tra kết nối, lưu key tại máy). AI chạy trên nền kết quả bộ quy tắc: app Kiểm tra thêm mục "Nhận xét chuyên môn (AI hỗ trợ)" vào phiếu; app Tạo thêm mục "Đặc điểm công trình và trọng tâm giám sát" và gợi ý hạng mục bổ sung. Tên người xây dựng chỉ còn một dòng nhỏ cuối thanh bên, cuối README và cuối SKILL.md; bỏ khỏi đầu trang app, footer app, footer và cuối phiếu (phiếu giữ khối ký người duyệt). Phiếu 16 bộ đã xuất lại.
**Lưu ý:** phần gọi AI đã thử bằng phản hồi giả lập; lần đầu dùng key thật bấm "Lấy danh sách model" và "Kiểm tra kết nối".

## 23/10/2026 (chiều) – v1.1.0
**Anh Vũ yêu cầu:** đọc thêm đề cương mới; tách skill lập đề cương; Công ty không có Trung tâm 04, có Trung tâm 18; mọi nội dung ghi người xây dựng Hoàng Đức Vũ; nhắc kiểm tra pháp luật mới nhất bằng công cụ đã xây dựng (Công cụ Rà soát căn cứ pháp lý); có cơ chế cập nhật; tài liệu phát hành ra ngoài chỉ mang tên Công ty TEXO.

**8 đề cương mới đã đọc:** TT5 Taseco Thủy Nguyên · TT6 cọc ép (2026) · TT6 hạ tầng · TT6 trạm XLNT 19.000 m³/ngđ (2026) · TT9 khảo sát Thái Nguyên (PDF, file không có đuôi) · TT9 NOXH Ao Trũng cọc thử (PDF, 2026) · TT10 HI-P Bắc Ninh (song ngữ Việt – Trung, 2026) · TT10 Nhôm Ngọc Diệp.

**Đưa vào thư viện:** cọc ép (thay bằng bản TT6 2026); công tác đất – hố đào – hạ nước ngầm – san nền; nhóm trạm XLNT (bể BTCT công nghệ, chống thấm – thử kín bể, đường ống công nghệ – thử áp – súc rửa, thiết bị cơ khí – công nghệ, điện động lực – PLC/SCADA – loop test, an toàn hóa chất, chạy thử – vận hành thử, ITP tóm tắt); bổ sung hạ tầng, cây xanh (TT6); quan trắc lún – nghiêng – chuyển vị (soạn từ TT02). Điểm kiểm soát HP/WP/RP hiển thị trong bảng giám sát chi tiết. Thêm loại công trình "Công trình xử lý nước thải, hạ tầng môi trường" vào app Tạo.

**Chưa đưa vào (ghi để làm tiếp):** TT9 cọc thử, TT9 khảo sát (PDF, bảng bóc không sạch – đã có mục tương đương từ Harmonia, TT08); TT10 HI-P song ngữ (gợi ý phương án mẫu song ngữ cho dự án FDI); TT02 phòng ngừa sai sót chi tiết theo công tác.

**Phát hiện khi kiểm 16 bộ** (phiếu ở `Ket_qua_kiem_tra/`): 11/16 bộ còn viện dẫn văn bản hết hiệu lực; cả 3 bộ đã dùng văn bản 2026 nhưng vẫn sót Luật 50/2014 hoặc NĐ 175/2024 (TT02 VNM, TT6 XLNT); TT03 tên CĐT không thống nhất; TT10 Ngọc Diệp lẫn tên giai đoạn; TT12 Taseco và TT10 HI-P còn nhiều chỗ trống chờ điền; không bộ nào in tên Trung tâm ra ngoài.

**Thay đổi công cụ:** tiêu chí HT06 (không lộ đơn vị nội bộ); bỏ qua ô trống trong biểu mẫu biên bản khi đếm chỗ trống; đọc được file không có đuôi; tên người xây dựng trên app, phiếu, skill, script; nhắc Công cụ Rà soát căn cứ pháp lý trên app, phiếu, skill, script; cơ chế cập nhật `_build/cap_nhat.py` + `CAP_NHAT.md` + `CHANGELOG.md` + sổ đề cương nguồn.

**Thư mục cũ có thể xóa:** `Ket_qua_kiem_tra_8_bo/`, `De_cuong_mau_vi_du/MAU_De_cuong_TVGS_*_(vi du CT1 25 tang).docx` (đã thay bằng bản mới).

## 23/10/2026 (sáng) – v1.0.0
Đọc 8 bộ đề cương (TT02, TT03, TT08, TT09 ×3, TT12 ×2); lập khung chuẩn 65 tiêu chí, thư viện 50 hạng mục; app Tạo, app Kiểm tra, skill texo-kiemtra-decuong.
