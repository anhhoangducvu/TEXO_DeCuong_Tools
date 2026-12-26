# -*- coding: utf-8 -*-
"""Đề cương giám sát khảo sát phục vụ thiết kế (địa hình, địa chất): phần chung, nhân sự, biểu mẫu.
Người xây dựng: Hoàng Đức Vũ – Trưởng phòng Kỹ thuật, Công ty CP TEXO Tư vấn và Đầu tư.

Thứ tự các phần, bìa, trang phê duyệt, bảng biểu giữ như đề cương giám sát thi công; chỉ thay nội dung không hợp với khảo sát.
Nội dung chi tiết từng công tác nằm ở thư viện hạng mục: NANGLUC_KS, KSDIAHINH, KHOANKS, ATLD_KS."""
from . import texo_docx_kit as K

TEXO = "Công ty Cổ phần TEXO Tư vấn và Đầu tư"


def _co(modules):
    dh, dc = "KSDIAHINH" in modules, "KHOANKS" in modules
    return dh, dc, "địa hình và địa chất" if dh and dc else "địa hình" if dh else "địa chất"


def nhan_su(info, modules):
    dh, dc, ten = _co(modules)
    cm = "Kỹ sư trắc địa hoặc địa chất công trình" if dh and dc else "Kỹ sư trắc địa" if dh else "Kỹ sư địa chất công trình, địa kỹ thuật"
    rows = [dict(chuc_danh="Tư vấn giám sát trưởng", ho_ten=info.get("tvgs_truong", ""), chuyen_mon=cm + "; có chứng chỉ hành nghề phù hợp công tác khảo sát của gói thầu",
                 nhiem_vu="Điều hành đoàn TVGS; đầu mối làm việc với CĐT; kiểm tra phương án, báo cáo kết quả khảo sát; ký biên bản nghiệm thu, xác nhận khối lượng, báo cáo")]
    if dh:
        rows.append(dict(chuc_danh="Kỹ sư giám sát khảo sát địa hình", ho_ten="", chuyen_mon="Kỹ sư trắc địa, bản đồ",
                         nhiem_vu="Giám sát lập lưới khống chế, đo vẽ chi tiết; đo kiểm tra; kiểm tra số liệu, bản đồ địa hình; ghi nhật ký"))
    if dc:
        rows.append(dict(chuc_danh="Kỹ sư giám sát khảo sát địa chất", ho_ten="", chuyen_mon="Kỹ sư địa chất công trình, địa kỹ thuật",
                         nhiem_vu="Giám sát khoan, lấy mẫu, thí nghiệm hiện trường, thí nghiệm trong phòng; kiểm tra hình trụ, mặt cắt địa chất; ghi nhật ký"))
    rows.append(dict(chuc_danh="Giám sát an toàn lao động (kiêm nhiệm)", ho_ten="", chuyen_mon="Chứng nhận huấn luyện ATVSLĐ phù hợp",
                     nhiem_vu="Giám sát an toàn, vệ sinh môi trường, phục hồi hiện trạng tại khu vực khảo sát"))
    return rows


def phan_1(D, modules, LIB, PL):
    from . import generator as G
    f, lv = D.info, D.level
    dh, dc, ten = _co(modules)
    D.modules = list(modules)
    D.part("Thông tin chung và cơ sở thực hiện")
    if lv == "Nâng cao":
        D.h(2, "Mục tiêu của đề cương")
        D.bullets(["Thống nhất nội dung, phương pháp, điểm kiểm soát và trách nhiệm của các bên trong công tác giám sát khảo sát;",
                   "Bảo đảm số liệu khảo sát trung thực, đủ khối lượng, đủ độ tin cậy để phục vụ thiết kế xây dựng;",
                   "Phát hiện sớm sai sót, yếu tố khác thường để kịp thời đo, khoan bổ sung hoặc kiến nghị điều chỉnh nhiệm vụ khảo sát."])
    D.h(2, "Thông tin dự án, gói thầu")
    pairs = [("Tên dự án", f.get("du_an")), ("Công trình", f.get("cong_trinh")), ("Gói thầu", f.get("goi_thau")), ("Địa điểm khảo sát", f.get("dia_diem")),
             ("Chủ đầu tư", f.get("chu_dau_tu")), ("Đại diện Chủ đầu tư / BQLDA", f.get("dai_dien_cdt")), ("Nguồn vốn", f.get("nguon_von")),
             ("Loại hình khảo sát", f"Khảo sát {ten} phục vụ thiết kế xây dựng" + (f"; công trình cấp {f['cap_ct']}" if f.get("cap_ct") else "")),
             ("Hợp đồng TVGS", f.get("hop_dong")), ("Thời gian thực hiện", f"{f['thoi_gian']} tháng" if f.get("thoi_gian") else ""), ("Đơn vị TVGS", TEXO)]
    K.meta_table(D.d, [(a, b) for a, b in pairs if b], 9071, 0.32)
    D.p("", after=4)
    D.h(2, "Quy mô dự án và phạm vi khảo sát")
    D.bullets([x.strip().lstrip("-• ") for x in (f.get("mo_ta_quy_mo") or "").splitlines() if x.strip()]
              or ["Quy mô dự án, diện tích, khối lượng khảo sát theo nhiệm vụ khảo sát và phương án kỹ thuật khảo sát được phê duyệt."])
    ai = f.get("_ai") or {}
    if ai.get("dac_diem") or ai.get("trong_tam"):
        D.h(3, "Đặc điểm khu vực khảo sát và trọng tâm giám sát")
        G.trong_tam(D, ai)
    if lv == "Nâng cao":
        D.h(3, "Các bên tham gia và dữ liệu đầu vào")
        ben = [["Chủ đầu tư", f.get("chu_dau_tu", "")], ["Tư vấn giám sát khảo sát", TEXO]] + [[b[0], b[1]] for b in f.get("cac_ben") or []] + \
              [["Nhà thầu khảo sát", "Theo hợp đồng khảo sát xây dựng"]]
        D.table([700, 3000, 5326], ["TT", "Bên tham gia", "Tên / thông tin"], [[str(k + 1)] + r for k, r in enumerate(ben)], center_cols=(0,))
        D.bullets(["Nhiệm vụ khảo sát, phương án kỹ thuật khảo sát được phê duyệt; hợp đồng khảo sát;", "Ranh giới khu đất, bản đồ hiện trạng, mốc tọa độ, cao độ gốc;",
                   "Kết quả khảo sát của các bước trước, tài liệu công trình ngầm, hạ tầng kỹ thuật hiện hữu (nếu có)."])

    D.h(2, "Phạm vi công việc của Tư vấn giám sát")
    D.p("Tư vấn giám sát thực hiện giám sát công tác khảo sát xây dựng theo hợp đồng TVGS đã ký kết, nhiệm vụ khảo sát, phương án kỹ thuật khảo sát được phê duyệt và quy định pháp luật hiện hành, gồm:")
    D.bullets(f.get("pham_vi") or ["Kiểm tra điều kiện thực hiện của nhà thầu khảo sát: nhân lực, thiết bị khảo sát tại hiện trường, phòng thí nghiệm (nếu có) so với phương án được duyệt và hợp đồng;",
               "Theo dõi, kiểm tra vị trí, khối lượng, quy trình khảo sát, việc lưu giữ số liệu, mẫu thí nghiệm, thí nghiệm trong phòng và thí nghiệm hiện trường;",
               "Kiểm tra công tác bảo đảm an toàn lao động, an toàn môi trường, bảo vệ công trình hiện hữu trong quá trình khảo sát;",
               "Phát hiện sai sót, yếu tố khác thường; yêu cầu nhà thầu khắc phục; kiến nghị Chủ đầu tư khảo sát bổ sung hoặc điều chỉnh nhiệm vụ khảo sát;",
               "Kiểm tra báo cáo kết quả khảo sát, xác nhận khối lượng, tham gia nghiệm thu;", "Báo cáo định kỳ, đột xuất cho Chủ đầu tư và các công việc khác theo hợp đồng TVGS."])
    D.h(3, "Sản phẩm của gói thầu TVGS")
    D.bullets(["Đề cương tư vấn giám sát khảo sát được Chủ đầu tư phê duyệt;", "Ý kiến kiểm tra phương án kỹ thuật khảo sát;", "Nhật ký giám sát, biên bản kiểm tra, biên bản nghiệm thu, xác nhận khối lượng theo phân cấp;",
               "Báo cáo tuần, báo cáo tháng, báo cáo đột xuất (nếu có);", "Ý kiến kiểm tra báo cáo kết quả khảo sát và báo cáo kết thúc công tác giám sát khảo sát."])

    D.h(2, "Cơ sở thực hiện công tác giám sát")
    D.h(3, "Văn bản quy phạm pháp luật")
    chung = ("135/2025/QH15", "217/2026/N", "212/2026/N", "84/2015/QH13", "QCVN 18:2021", "72/2020/QH14", "55/2024/QH15")
    vb = [x for x in PL["hien_hanh"] if (x.get("chi", "TVGS") == "TVGS" and any(c in x["ky_hieu"] for c in chung)) or (x.get("chi") == "KHAO_SAT" and (dh or x.get("mau") == "B"))]
    vb = G.DC.danh_muc(vb)
    rows = [[str(k + 1), x["ky_hieu"] + (f" ngày {x['ngay']}" if x.get("ngay") else ""), x["noi_dung"]] for k, x in enumerate(vb)]
    rows.append([str(len(rows) + 1), "Các văn bản quy phạm pháp luật khác", "Có liên quan, còn hiệu lực tại thời điểm thực hiện công việc"])
    D.table([700, 3900, 4426], ["TT", "Văn bản", "Nội dung áp dụng"], rows, size=10.5, center_cols=(0,))
    D.h(3, "Hồ sơ pháp lý của gói thầu")
    D.bullets([f"Hợp đồng tư vấn giám sát {f.get('hop_dong') or 'số … ngày …'} giữa {f.get('chu_dau_tu') or 'Chủ đầu tư'} và {TEXO}, các phụ lục kèm theo;",
               "Nhiệm vụ khảo sát, phương án kỹ thuật khảo sát được Chủ đầu tư phê duyệt;", "Hồ sơ mời thầu, hồ sơ dự thầu và hợp đồng khảo sát xây dựng giữa Chủ đầu tư và nhà thầu khảo sát;",
               f"Quyết định thành lập đoàn Tư vấn giám sát của {TEXO};", "Những yêu cầu riêng của Chủ đầu tư quy định cho công tác khảo sát."])
    D.h(3, "Quy chuẩn, tiêu chuẩn áp dụng")
    D.p("Áp dụng danh mục quy chuẩn, tiêu chuẩn nêu trong nhiệm vụ khảo sát, phương án kỹ thuật khảo sát được phê duyệt; quy chuẩn kỹ thuật quốc gia là bắt buộc trong phạm vi điều chỉnh. "
        "Tiêu chuẩn được dùng đúng phiên bản còn hiệu lực tại thời điểm áp dụng, trừ trường hợp hợp đồng quy định khác phù hợp pháp luật. Các tiêu chuẩn tham chiếu chính cho từng công tác như sau:")
    G._bang_tieu_chuan(D, modules, LIB)

    D.h(2, "Vai trò, quyền và nghĩa vụ của các bên")
    D.h(3, "Chủ đầu tư")
    D.bullets(["Phê duyệt nhiệm vụ khảo sát, phương án kỹ thuật khảo sát, báo cáo kết quả khảo sát; quyết định sửa đổi, bổ sung nhiệm vụ khảo sát;",
               "Cung cấp đầy đủ, kịp thời hồ sơ, mốc gốc, mặt bằng, tài liệu liên quan; tạo điều kiện tiếp cận khu vực khảo sát;", "Đình chỉ việc khảo sát khi nhà thầu không thực hiện đúng phương án được duyệt hoặc hợp đồng;",
               "Thông báo cho các bên liên quan về quyền và nghĩa vụ của TVGS; xử lý kịp thời đề xuất của TVGS;", "Yêu cầu TVGS thay đổi người giám sát khi không thực hiện đúng quy định."])
    D.h(3, "Tư vấn giám sát TEXO")
    D.bullets(["Thực hiện đầy đủ nội dung công việc theo hợp đồng TVGS, đề cương được phê duyệt và quy định của Nghị định số 217/2026/NĐ-CP;", "Kiểm tra, xác nhận khi công việc khảo sát đúng phương án, đúng quy chuẩn, tiêu chuẩn; từ chối nghiệm thu bằng văn bản khi không đạt yêu cầu;",
               "Yêu cầu nhà thầu tạm dừng phần việc sai quy trình hoặc mất an toàn và báo cáo ngay Chủ đầu tư;", "Không làm sai lệch, không sửa chữa số liệu khảo sát; bảo lưu ý kiến chuyên môn của mình;",
               "Chịu trách nhiệm trước Chủ đầu tư và pháp luật về chất lượng công tác giám sát của mình. Nhà thầu khảo sát chịu trách nhiệm về chất lượng khảo sát; việc giám sát, nghiệm thu không thay thế trách nhiệm này."])
    D.h(3, "Nhà thầu khảo sát và tư vấn thiết kế")
    D.bullets(["Nhà thầu khảo sát: lập phương án kỹ thuật khảo sát; bố trí đủ người, cử chủ nhiệm khảo sát đủ năng lực; thực hiện biện pháp kiểm soát chất lượng; tự kiểm tra trước khi mời nghiệm thu; bảo đảm an toàn, phục hồi hiện trạng; lập báo cáo kết quả khảo sát;",
               "Tư vấn thiết kế: nêu yêu cầu về số liệu phục vụ thiết kế; cho ý kiến khi thay đổi vị trí, khối lượng khảo sát; kiểm tra báo cáo kết quả khảo sát khi Chủ đầu tư yêu cầu."])


def phan_2(D, modules):
    lv = D.level
    dh, dc, ten = _co(modules)
    D.page_break()
    D.part("Nội dung chính của công tác giám sát")
    D.h(2, "Giám sát chất lượng khảo sát xây dựng")
    D.p("TVGS giám sát từ khâu chuẩn bị, khảo sát hiện trường, " + ("thí nghiệm trong phòng, " if dc else "") + "xử lý số liệu đến lập báo cáo và nghiệm thu kết quả khảo sát; có mặt tại hiện trường theo tiến độ và tại các điểm kiểm soát nêu ở Phần III.")
    D.h(3, "Kiểm tra công tác chuẩn bị khảo sát")
    D.bullets(["Kiểm tra nhiệm vụ khảo sát, phương án kỹ thuật khảo sát đã được phê duyệt; hợp đồng khảo sát;", "Kiểm tra bàn giao mặt bằng, ranh giới, mốc tọa độ, cao độ gốc giữa Chủ đầu tư và nhà thầu, có sự chứng kiến của TVGS;",
               "Kiểm tra tài liệu công trình ngầm, hạ tầng hiện hữu, điều kiện tiếp cận, giấy tờ cho phép khảo sát tại khu vực có yêu cầu riêng."])
    D.h(3, "Kiểm tra sự phù hợp năng lực của nhà thầu khảo sát")
    D.bullets(["Đối chiếu chủ nhiệm khảo sát, cán bộ kỹ thuật với hợp đồng; điều kiện năng lực theo Nghị định số 212/2026/NĐ-CP; thay đổi nhân sự phải được Chủ đầu tư chấp thuận;",
               "Kiểm tra chủng loại, số lượng, kiểm định, hiệu chuẩn máy, thiết bị khảo sát" + (", phòng thí nghiệm" if dc else "") + " so với phương án được duyệt."])
    D.h(3, "Kiểm tra hệ thống quản lý chất lượng của nhà thầu")
    D.bullets(["Sơ đồ tổ chức, trách nhiệm của từng bộ phận; quy trình tự kiểm tra ngoài hiện trường và kiểm tra số liệu nội nghiệp;", "Quy định ghi sổ, lưu tệp số liệu gốc" + (", quản lý mẫu" if dc else "") + ", nhật ký khảo sát."])
    D.h(3, "Kiểm tra phương án kỹ thuật khảo sát, phương pháp thực hiện")
    D.bullets(["Phương án phù hợp nhiệm vụ khảo sát, điều kiện địa hình, địa chất; đủ khối lượng, phương pháp, tiêu chuẩn, tiến độ, an toàn, môi trường, phục hồi hiện trạng;", "Thay đổi vị trí, phương pháp, khối lượng, thiết bị phải được Chủ đầu tư chấp thuận trước khi thực hiện."])
    D.h(3, "Giám sát thường xuyên, nhật ký khảo sát")
    D.bullets(["Theo dõi vị trí, khối lượng, quy trình khảo sát; ghi nhật ký giám sát hằng ngày kèm ảnh có thời gian, vị trí;", "Ký xác nhận số liệu gốc ngay tại hiện trường; số liệu không có xác nhận thì không dùng để nghiệm thu."])
    D.h(3, "Nghiệm thu công việc khảo sát tại hiện trường")
    D.bullets(["Nhà thầu tự kiểm tra đạt, gửi phiếu yêu cầu nghiệm thu; TVGS kiểm tra thực tế, đối chiếu phương án được duyệt rồi mới ký biên bản;", "Công việc không đạt phải đo, khoan hoặc thí nghiệm lại; chi phí theo hợp đồng khảo sát."])
    D.h(3, "Nghiệm thu giai đoạn và nghiệm thu kết quả khảo sát")
    D.bullets(["Nghiệm thu giai đoạn theo thỏa thuận trong hợp đồng, thường gồm: " + "; ".join((["mốc và lưới khống chế", "đo vẽ ngoại nghiệp"] if dh else []) + (["khoan và thí nghiệm hiện trường", "thí nghiệm trong phòng"] if dc else [])) + ";",
               "Kiểm tra báo cáo kết quả khảo sát theo nội dung quy định tại Nghị định số 217/2026/NĐ-CP: căn cứ; vị trí, điều kiện tự nhiên, đặc điểm công trình; tiêu chuẩn, quy trình, phương pháp; khối lượng, số liệu; phân tích, đánh giá, kiến nghị; kết luận; phụ lục;",
               "TVGS có ý kiến bằng văn bản về chất lượng, khối lượng để Chủ đầu tư nghiệm thu, phê duyệt báo cáo."])
    D.h(3, "Hồ sơ nghiệm thu, hồ sơ quản lý chất lượng khảo sát")
    D.bullets(["Nhiệm vụ, phương án kỹ thuật khảo sát được duyệt; hợp đồng; hồ sơ năng lực, kiểm định thiết bị;", "Nhật ký khảo sát, sổ đo, tệp số liệu gốc, biên bản nghiệm thu hiện trường" + (", hồ sơ mẫu, phiếu kết quả thí nghiệm" if dc else "") + ";",
               "Báo cáo kết quả khảo sát được phê duyệt là thành phần của hồ sơ hoàn thành công trình và được lưu trữ theo quy định."])
    D.h(3, "Phát hiện sai sót, bất hợp lý của nhiệm vụ, phương án khảo sát")
    D.p("Khi phát hiện yếu tố khác thường ảnh hưởng trực tiếp đến giải pháp thiết kế, hoặc nhiệm vụ, phương án chưa đáp ứng yêu cầu thiết kế, TVGS báo cáo ngay Chủ đầu tư để xem xét sửa đổi, bổ sung nhiệm vụ khảo sát; TVGS không tự thay đổi vị trí, khối lượng khảo sát.")
    D.h(3, "Kiểm tra lại, khảo sát bổ sung khi nghi ngờ chất lượng số liệu")
    D.p("Khi nghi ngờ số liệu, TVGS yêu cầu nhà thầu giải trình, đo kiểm tra hoặc thí nghiệm lại dưới sự chứng kiến của TVGS; trường hợp cần thiết đề nghị Chủ đầu tư thuê đơn vị độc lập kiểm tra.")
    D.h(3, "Phối hợp giải quyết vướng mắc, phát sinh")
    D.p("Chủ đầu tư chủ trì giải quyết vướng mắc về mặt bằng, công trình ngầm, thay đổi phạm vi; các bên nêu ý kiến; Chủ đầu tư quyết định trong thẩm quyền. TVGS chủ động đề xuất giải pháp để không gián đoạn khảo sát.")
    if lv == "Nâng cao":
        D.h(3, "Kế hoạch kiểm tra và xử lý không phù hợp (NCR)")
        D.bullets(["TVGS và nhà thầu thống nhất kế hoạch kiểm tra trước khi khảo sát, theo các điểm kiểm soát ở Phần III;", "Sai quy trình, thiếu khối lượng, số liệu không truy xuất được thì lập phiếu ghi nhận sự không phù hợp, nêu yêu cầu và thời hạn khắc phục; chỉ đóng phiếu khi đã kiểm tra lại đạt."])

        D.h(3, "Quy trình nghiệm thu và thời hạn xử lý")
        D.table([700, 3700, 2300, 2371], ["TT", "Bước thực hiện", "Người thực hiện", "Kết quả"], [
            ["1", "Tự kiểm tra đạt, gửi phiếu yêu cầu nghiệm thu kèm số liệu gốc", "Nhà thầu khảo sát", "Phiếu yêu cầu"], ["2", "Kiểm tra hồ sơ, kiểm tra thực tế, đo kiểm tra khi cần", "Kỹ sư TVGS", "Ghi nhận tại hiện trường"],
            ["3", "Đạt: ký biên bản nghiệm thu; chưa đạt: nêu rõ nội dung phải làm lại", "Kỹ sư TVGS, nhà thầu", "Biên bản hoặc phiếu NCR"], ["4", "Tổng hợp theo giai đoạn, xác nhận khối lượng", "TVGS trưởng", "Biên bản nghiệm thu giai đoạn"],
            ["5", "Nghiệm thu, phê duyệt kết quả khảo sát", "Chủ đầu tư", "Văn bản phê duyệt báo cáo"]], size=10.5, center_cols=(0,))

    D.h(2, "Giám sát khối lượng khảo sát")
    D.h(3, "Nguyên tắc xác nhận khối lượng")
    D.bullets(["Chỉ xác nhận khối lượng thực tế đã thực hiện, đã nghiệm thu đạt, có số liệu gốc và nhật ký kèm theo;", "Đối chiếu khối lượng với nhiệm vụ, phương án được duyệt và cách tính của hợp đồng khảo sát" + (": mét khoan, số mẫu, số lần thí nghiệm, chỉ tiêu thí nghiệm" if dc else "") + (": diện tích, số mốc, chiều dài tuyến, mặt cắt" if dh and not dc else "") + "."])
    D.h(3, "Khối lượng phát sinh so với nhiệm vụ khảo sát")
    D.bullets(["Khối lượng tăng, giảm phải có nhiệm vụ, phương án điều chỉnh hoặc văn bản chấp thuận của Chủ đầu tư trước khi thực hiện;", "Khối lượng làm lại do lỗi của nhà thầu: TVGS không xác nhận."])

    D.h(2, "Giám sát tiến độ khảo sát")
    D.h(3, "Theo dõi, kiểm tra tiến độ")
    D.bullets(["Đối chiếu tiến độ thực tế với tiến độ trong phương án được duyệt hằng tuần, tính đến thời tiết, mặt bằng, thời gian thí nghiệm và lập báo cáo;", "Cảnh báo nhà thầu và báo cáo Chủ đầu tư khi có nguy cơ chậm, nêu rõ nguyên nhân."])
    D.h(3, "Biện pháp khắc phục chậm tiến độ, đẩy nhanh tiến độ")
    D.p("Yêu cầu nhà thầu bổ sung tổ đội, máy khoan, máy đo hoặc điều chỉnh trình tự; TVGS kiểm tra tính khả thi, không để rút ngắn thời gian làm sai quy trình đo, khoan, thí nghiệm.")

    if lv == "Nâng cao":
        D.h(3, "Cập nhật tiến độ, cảnh báo sớm")
        D.p("Hằng tuần TVGS tổng hợp khối lượng đã nghiệm thu so với kế hoạch; dự báo thời điểm hoàn thành từng phần việc; cảnh báo khi phần việc quyết định tiến độ thiết kế có nguy cơ chậm.")

    D.h(2, "Giám sát an toàn lao động, vệ sinh môi trường, phòng cháy chữa cháy")
    D.bullets(["Nhà thầu khảo sát chịu trách nhiệm chính về an toàn, môi trường, phòng cháy tại khu vực khảo sát; TVGS kiểm tra, giám sát và báo cáo Chủ đầu tư;", "Kiểm tra biện pháp an toàn cho người, thiết bị, công trình hạ tầng, công trình lân cận theo phương án được duyệt;",
               "Kiểm tra huấn luyện, bảo hộ lao động, biển báo, cảnh giới; thu gom chất thải; phục hồi hiện trạng sau khảo sát;", "Khi phát hiện nguy cơ mất an toàn nghiêm trọng, TVGS yêu cầu dừng ngay phần việc liên quan và báo cáo Chủ đầu tư."])
    if lv == "Nâng cao":
        D.h(3, "Kế hoạch quản lý an toàn, nhận diện mối nguy")
        D.table([2700, 3000, 3371], ["Công việc", "Mối nguy", "Biện pháp kiểm soát"],
                ([["Đo đạc gần đường giao thông, đường dây điện", "Va chạm xe, phóng điện", "Cảnh giới, biển báo, áo phản quang; giữ khoảng cách an toàn điện"], ["Đo sâu, đo vẽ ao hồ, sông suối", "Đuối nước", "Áo phao, phương tiện nổi, không làm việc một mình"]] if dh else []) +
                ([["Khoan, nâng hạ cần khoan", "Kẹp, va đập, đổ tháp khoan", "Kê kích ổn định, che chắn bộ phận quay, khoanh vùng"], ["Khoan qua công trình ngầm", "Chạm cáp điện, đường ống", "Đối chiếu bản vẽ, dò tìm hoặc đào thăm dò trước khi khoan"]] if dc else []) +
                [["Làm việc ngoài trời", "Giông sét, nắng nóng, địa hình trơn trượt", "Dừng việc khi có giông; bố trí nghỉ, nước uống, giày phù hợp"]], size=10.5)

    D.h(2, "Chế độ báo cáo và tổ chức các cuộc họp")
    D.h(3, "Chế độ báo cáo")
    D.bullets(["Báo cáo tuần, báo cáo tháng về chất lượng, khối lượng, tiến độ, an toàn và kiến nghị;", "Báo cáo đột xuất khi có sự cố, yếu tố khác thường hoặc vướng mắc cần Chủ đầu tư quyết định;", "Báo cáo kết thúc công tác giám sát khảo sát."])
    D.h(3, "Thời hạn nộp báo cáo")
    if D.info.get("bao_cao"):
        D.table([2300, 2900, 3871], ["Báo cáo", "Hạn nộp", "Nội dung"], [list(r) for r in D.info["bao_cao"]], size=10.5)
    else:
        D.table([700, 3600, 4726], ["TT", "Loại báo cáo", "Thời hạn nộp"], [
            ["1", "Báo cáo đầu kỳ (kế hoạch nhân sự, ý kiến về phương án khảo sát)", "Sau 05 ngày kể từ khi tiếp nhận công việc"], ["2", "Báo cáo đột xuất, sự cố", "Chậm nhất 24 giờ kể từ khi phát sinh"],
            ["3", "Báo cáo tuần", "Chiều thứ Hai tuần kế tiếp hoặc trước buổi giao ban định kỳ"], ["4", "Báo cáo tháng", "Ngày 02 của tháng kế tiếp"],
            ["5", "Ý kiến kiểm tra báo cáo kết quả khảo sát", "Theo thời hạn của hợp đồng hoặc yêu cầu của Chủ đầu tư"], ["6", "Báo cáo kết thúc công tác giám sát khảo sát", "Tối đa 15 ngày sau khi nghiệm thu kết quả khảo sát"]], size=10.5, center_cols=(0,))
    D.h(3, "Tổ chức các cuộc họp")
    D.bullets(["Họp triển khai trước khi khảo sát để thống nhất phương án, điểm kiểm soát, biểu mẫu;", "Họp giao ban định kỳ do Chủ đầu tư tổ chức; họp đột xuất khi có yếu tố khác thường hoặc nguy cơ ảnh hưởng chất lượng, tiến độ, an toàn."])

    if lv == "Nâng cao":
        D.h(3, "Trao đổi thông tin và quản lý hồ sơ, tài liệu")
        D.bullets(["Đầu mối của mỗi bên được thông báo bằng văn bản; ý kiến trao đổi miệng ảnh hưởng chất lượng, khối lượng, tiến độ phải xác nhận lại bằng văn bản;",
                   "Số liệu gốc, ảnh hiện trường, biên bản được lưu theo ngày, theo vị trí khảo sát; tệp gốc không được ghi đè; hồ sơ đi, đến có sổ theo dõi và thời hạn xử lý theo hợp đồng."])

    D.h(2, "Tổ chức thực hiện của đoàn Tư vấn giám sát")
    D.h(3, "Nguyên tắc chung")
    D.bullets(["Đề cương sau khi được Chủ đầu tư phê duyệt là tài liệu điều chỉnh việc thực hiện hợp đồng TVGS giữa các bên liên quan;", f"{TEXO} thành lập đoàn TVGS bằng quyết định sau khi hợp đồng được ký kết; huy động nhân sự theo tiến độ khảo sát."])
    D.h(3, "Mô hình đoàn Tư vấn giám sát và thành phần nhân sự")
    D.table([600, 2400, 1900, 4126], ["TT", "Chức danh", "Họ và tên", "Chuyên môn, nhiệm vụ chính"],
            [[str(k + 1), s["chuc_danh"], s.get("ho_ten") or "", f"{s.get('chuyen_mon', '')}. {s.get('nhiem_vu', '')}".strip(". ")] for k, s in enumerate(D.info.get("_staff") or [])], size=10.5, center_cols=(0,))
    D.h(3, "Nhiệm vụ của TVGS trưởng và các kỹ sư giám sát")
    D.bullets(["TVGS trưởng: thay mặt Tổng Giám đốc quản lý toàn diện công tác giám sát của đoàn; điều phối, phân công kỹ sư; trực tiếp làm việc với Chủ đầu tư;",
               "Kỹ sư TVGS: chịu sự phân công của TVGS trưởng; có mặt tại hiện trường trong thời gian khảo sát; báo cáo ngay TVGS trưởng khi phát hiện sai quy trình, số liệu bất thường."])
    D.h(3, "Quan hệ của đoàn TVGS với Công ty và các bên")
    D.bullets(["Công ty theo dõi thường xuyên, hỗ trợ kỹ thuật và kiểm soát sản phẩm của đoàn theo hệ thống quản lý chất lượng của Công ty;", "Với Chủ đầu tư: TVGS trưởng là đầu mối;",
               "Với nhà thầu khảo sát: giám sát chặt chẽ, đôn đốc báo cáo; không làm thay việc của nhà thầu;", "Với tư vấn thiết kế: phối hợp thông qua Chủ đầu tư về yêu cầu số liệu phục vụ thiết kế."])
    D.h(3, "Phân cấp trách nhiệm ký hồ sơ sản phẩm TVGS")
    D.table([700, 5200, 3126], ["TT", "Hồ sơ, tài liệu", "Người ký phía TVGS"], [[str(k + 1), a, b] for k, (a, b) in enumerate([
        ("Biên bản bàn giao mốc, mặt bằng, hồ sơ", "TVGS trưởng"), ("Ý kiến kiểm tra phương án kỹ thuật khảo sát", "TVGS trưởng"), ("Nhật ký, sổ đo, bảng số liệu gốc tại hiện trường", "Kỹ sư TVGS được phân công"),
        ("Biên bản nghiệm thu công việc khảo sát tại hiện trường", "Kỹ sư TVGS được phân công"), ("Biên bản nghiệm thu giai đoạn, xác nhận khối lượng", "TVGS trưởng"),
        ("Ý kiến kiểm tra báo cáo kết quả khảo sát", "TVGS trưởng"), ("Biên bản nghiệm thu kết quả khảo sát", "Lãnh đạo Công ty/ người được ủy quyền (TVGS trưởng tham gia)"),
        ("Báo cáo tuần, tháng, đột xuất", "TVGS trưởng"), ("Báo cáo kết thúc công tác giám sát khảo sát", "TVGS trưởng lập, lãnh đạo Công ty ký")])], size=10.5, center_cols=(0,))
    if lv == "Nâng cao":
        D.h(3, "Ma trận trách nhiệm phối hợp các bên")
        D.table([3471, 1400, 1400, 1400, 1400], ["Công việc", "Chủ đầu tư", "TVGS", "Nhà thầu khảo sát", "Tư vấn thiết kế"], [
            ["Nhiệm vụ khảo sát", "Phê duyệt", "Tham gia ý kiến", "Thực hiện", "Nêu yêu cầu"], ["Phương án kỹ thuật khảo sát", "Phê duyệt", "Kiểm tra", "Lập", "Tham gia ý kiến"], ["Khảo sát hiện trường" + (", thí nghiệm" if dc else ""), "Theo dõi", "Giám sát, nghiệm thu", "Thực hiện", "—"],
            ["Thay đổi vị trí, khối lượng", "Quyết định", "Kiến nghị", "Đề xuất", "Tham gia ý kiến"], ["Báo cáo kết quả khảo sát", "Phê duyệt", "Kiểm tra", "Lập", "Kiểm tra khi được yêu cầu"]], size=10.5)
        D.h(3, "Hệ thống đảm bảo chất lượng công tác giám sát và phòng ngừa sai sót")
        D.bullets(["Công ty áp dụng hệ thống quản lý chất lượng ISO 9001 cho công tác tư vấn giám sát; sản phẩm của đoàn được kiểm soát theo quy trình của Công ty;",
                   "Phòng ngừa sai sót: phổ biến nhiệm vụ, phương án khảo sát cho từng kỹ sư trước khi ra hiện trường; kiểm tra chéo số liệu trước khi ký; đo kiểm tra xác suất tại vị trí quan trọng với thiết kế."])


def bieu_mau(D):
    dh, dc, ten = _co(D.modules)
    D.p("Áp dụng biểu mẫu theo hợp đồng, phương án kỹ thuật khảo sát được duyệt và biểu mẫu dự án được Chủ đầu tư ban hành. Danh mục biểu mẫu chính:")
    rows = [["Biên bản bàn giao mốc, mặt bằng khảo sát", "Chủ đầu tư, nhà thầu, TVGS"], ["Biên bản kiểm tra nhân lực, thiết bị khảo sát" + (", phòng thí nghiệm" if dc else ""), "Kỹ sư TVGS"],
            ["Phiếu kiểm tra phương án kỹ thuật khảo sát", "TVGS trưởng"], ["Phiếu yêu cầu nghiệm thu công việc khảo sát", "Nhà thầu lập, TVGS tiếp nhận"], ["Nhật ký khảo sát, nhật ký giám sát", "Nhà thầu lập / Kỹ sư TVGS lập"]]
    if dh:
        rows += [["Biên bản nghiệm thu mốc, lưới khống chế tọa độ, cao độ", "Kỹ sư TVGS"], ["Biên bản đo kiểm tra địa hình", "Kỹ sư TVGS"]]
    if dc:
        rows += [["Biên bản nghiệm thu hố khoan (vị trí, độ sâu, mẫu, thí nghiệm SPT)", "Kỹ sư TVGS"], ["Biên bản lấy mẫu, giao nhận mẫu thí nghiệm", "Kỹ sư TVGS chứng kiến"]]
    rows += [["Biên bản nghiệm thu giai đoạn, xác nhận khối lượng", "TVGS trưởng"], ["Phiếu ghi nhận sự không phù hợp (NCR)", "TVGS"], ["Biên bản nghiệm thu kết quả khảo sát", "Lãnh đạo Công ty / người được ủy quyền"],
             ["Biên bản kiểm tra an toàn, xác nhận phục hồi hiện trạng", "Kỹ sư TVGS"], ["Báo cáo tuần, tháng; báo cáo kết thúc công tác giám sát khảo sát", "TVGS trưởng lập"]]
    D.table([700, 5300, 3026], ["TT", "Biểu mẫu", "Người lập / ký"], [[str(k + 1)] + r for k, r in enumerate(rows)], size=10.5, center_cols=(0,))
