# PREMISE — Tiền đề của bộ thiết kế LAB-4

Product A: hệ thống hỗ trợ nghiệp vụ chợ bán buôn thủy sản Sakura (RFP 『水産物卸売市場業務支援システム 提案依頼書』 v1.0-rc7). Tài liệu đào tạo AIDD, mọi tổ chức và số liệu đều hư cấu (RFP p.78).

File này ghi các quyết định đặt thêm **sau LAB-1** (phân tích RFP, câu hỏi KH, function / feature / màn hình, estimate, proposal) mà bộ thiết kế LAB-4 lấy làm tiền đề. Chỗ nào RFP không nói thì đánh dấu **Giả định** kèm mã (Q = câu hỏi KH chưa trả lời, dùng giả định tạm; P = giả định không hỏi; GĐn-(k) = giả định thứ k của phase n ở LAB-2). Chi tiết từng mã: `01_user_voice/open-questions.md`, `plans/261118-1626-lab2-sakura-prototype/`.

## 1. Hướng đi đã chốt (một hướng)

| Điểm | LAB-1 để mở | LAB-4 chốt | Loại |
|---|---|---|---|
| Cách làm việc khi mất mạng (NFR-AVL-02) | Proposal §5.1 đưa 2 phương án: A. web có lưu tạm trên máy · B. mất mạng thì ghi giấy | **A**, chỉ cho 2 tác vụ: tiếp nhận lô (máy cấp số tạm) và ghi bàn giao; có mạng lại thì tự đồng bộ, cấp mã chính thức | Giả định P-22, P-29 |
| Nền tảng | Proposal chỉ nói web trên trình duyệt + tablet hiện trường (NFR-COMP-01 p.50) | Web app một khối: Next.js (App Router) + Supabase (Postgres, Auth) + Vercel, như prototype LAB-2. Lý do và phương án bỏ ghi ở `decisions/` | Quyết định L2, L3, L5 (LAB-2) |
| Nơi kiểm luật nghiệp vụ | Chưa bàn | Kiểm quyền **3 lớp** (đăng nhập · role ở trang / API · hàm DB, _common §1); luật nghiệp vụ kiểm ở **giao diện** (báo sớm, ẩn / chặn nút) và ở **DB** (quyết định): luật chính (trừ số lượng, chặn âm, hiệu lực tư cách, khóa ngày) chạy trong hàm Postgres có transaction, API gọi qua RPC, RLS chặn truy cập thẳng (ADR-0002) | Quyết định LAB-2 |
| Ngôn ngữ giao diện | Q15 | Tiếng Nhật; tài liệu nội bộ tiếng Việt | Giả định Q15 (L4) |

## 2. Thay đổi phạm vi so với LAB-1

**Bổ sung**
- Màn hình 30 → **35**. Tách màn dữ liệu nền theo review LAB-2 (R6, R8, 2026-11-21): SC-LOT-05 danh sách nhóm hàng, SC-LOT-06 / 07 tạo · sửa mặt hàng / nhóm hàng, SC-NTF-03 sửa cấu hình một sự kiện. Thêm SC-INC-03 nhập ngày thanh toán (2026-11-24, giả định Q01; chưa dựng ở prototype).
- Feature 110 → **111**: FT-INC-01-04 nhập ngày thanh toán (Giả định Q01).
- Role `super_admin` (L8): **ngoài RFP**, chỉ cho team phát triển / test. Thiết kế LAB-4 coi đây là role của môi trường phát triển, không có ở môi trường vận hành (Giả định, ghi lại ở ADR).

**Không đưa vào**
- 2 tùy chọn upsale LAB-3 (cổng tự phục vụ cho người mua U-09; PoC AI chỉ gợi ý U-10 + U-55): là tùy chọn riêng theo RFP §04-05, §04-07, **không** nằm trong bộ thiết kế này.
- Không tự mở rộng phạm vi khi RFP im lặng (RFP p.7). SCOPE-OUT-01→06 giữ nguyên ngoài phạm vi.

**Bỏ bớt**: không bỏ function / feature nào của LAB-1.

## 3. Giả định đặt thêm ở LAB-2, dùng cho 7 màn Lô + Giao dịch

| # | Giả định | Ảnh hưởng tới thiết kế | Mã |
|---|---|---|---|
| 1 | Một lô = một mặt hàng của một chủ hàng trong một ngày nghiệp vụ; bán cho nhiều người mua, số lượng khả dụng trừ dần | Lô có số lượng gốc và số khả dụng, sổ điều chỉnh số lượng | Q07 |
| 2 | Lô sang 下見済 tự động khi ghi thẩm định lần đầu; 003 bấm 公開 thì mới tạo / xác nhận giao dịch được | Hai trạng thái giữa của FIG-011 có người đẩy rõ ràng | Q13, P-11 |
| 3 | Hạng thẩm định là **danh sách do chợ cấu hình** (mẫu: 特上 / 上 / 中 / 並); kết quả thẩm định chỉ lưu để truy vết. Prototype mới **cố định** 4 hạng trong code (data-model G3) | Danh sách chọn đọc từ cấu hình (data-model D4), không vào phép tính | Giả định Q19, P-07, GĐ5 |
| 4 | Chủ hàng (荷主) không bắt buộc; chủ hàng / tàu cá không có hồ sơ tư cách; 「荷目」 (FR-LOT-01 p.38) hiểu là nhóm mặt hàng | Ô tự do, không liên kết bảng bên tham gia; lô mang nhóm hàng qua mặt hàng | Q22, P-19 |
| 5 | Chứng từ tiếp nhận bắt buộc, nhãn 「受入証憑（納品書など）」 (FR-LOT-01 p.38); loại chứng từ nào bắt buộc: tài liệu không nói | Ô đính kèm bắt buộc ở nhập lô | Q21 |
| 6 | Mặt hàng chọn từ danh mục, không có thì chọn 「その他」; khóa ngày chỉ **cảnh báo** nếu còn lô "Khác", không chặn | Lọc lô "Khác" ở danh sách lô | Q16, GĐ6-(12) |
| 7 | 003 nhập và **tự xác nhận** giao dịch; không dùng trạng thái 確認待ち; người mua không xác nhận trên hệ thống | FIG-012 rút còn 下書き → 確定 → (更正) / 取消. Nhãn trạng thái theo FIG-012 p.39 (確認待ち, 更正 — Trích); prototype hiện 確定待ち / 訂正中, đổi ở LAB-5 (data-model G12, người dùng duyệt 2026-11-28) | Q11 (1) |
| 8 | Người mua có thể là ACT-02 仲卸 (giấy phép), ACT-03 売買参加者 (chấp thuận), ACT-04 買出人 (đăng ký) đang còn hiệu lực; ACT-01 không là người mua; không ghi bán lại từ ACT-02 sang ACT-04 | Kiểm hiệu lực tư cách người mua lúc xác nhận; ba loại **không gộp** (RFP p.18, p.62) | Q09 (3), P-04 |
| 9 | Người mua hết hiệu lực lúc xác nhận: từ chối, không tạo giao dịch, lô giữ nguyên | Lý do từ chối hiện trên màn, giữ nháp để sửa | P-18 |
| 10 | Hạn mức ACT-03 = số tiền mua trong một ngày nghiệp vụ; vượt thì **chỉ cảnh báo**, không chặn | Cảnh báo ở giao dịch thỏa thuận / đấu giá | Q10 |
| 11 | Hệ thống chỉ ghi **kết quả cuối** của đấu giá (người thắng, số lượng, đơn giá, thời điểm); điều hành phiên và chọn lô đi đấu giá hay thỏa thuận nằm ngoài hệ thống; không OCR | SC-TRD-03 là form ghi kết quả, không phải màn điều hành đấu giá | P-10 |
| 12 | Ngày nghiệp vụ = ngày lịch JST lúc tạo bản ghi | Mặc định ngày ở form và bộ lọc | P-30 |
| 13 | File đính kèm: prototype chỉ lưu tên file | Thiết kế mô tả lưu file thật; chênh lệch ghi ở mục "Prototype khác thiết kế" của từng screen spec | GĐ5-(5), GĐ6-(4) |

Các giả định của luồng bàn giao, đính chính, đối soát, tiền khuyến khích, báo cáo (GĐ6, GĐ7) vẫn giữ như LAB-2 và chỉ xuất hiện ở architecture, ma trận quyền, ERD.

## 4. Phạm vi của bộ thiết kế LAB-4

- **Chi tiết** (screen spec + wireframe): cụm Lô và cụm Giao dịch, 7 màn — SC-LOT-01 Danh sách lô · SC-LOT-02 Nhập lô · SC-LOT-03 Chi tiết lô (gồm thẩm định) · SC-TRD-01 Danh sách giao dịch · SC-TRD-02 Giao dịch thỏa thuận · SC-TRD-03 Kết quả đấu giá · SC-TRD-04 Chi tiết giao dịch.
- **Toàn hệ thống** (35 màn, 15 role theo `02_requirements/role-list.md`): architecture, ERD, ma trận quyền.
- Thiết kế mô tả **hệ thống đích** theo RFP và giả định trên. Chỗ prototype làm khác (mock, rút gọn) ghi riêng, không sửa thiết kế cho khớp prototype.
- Thỏa thuận ~90% / đấu giá ~10% số giao dịch: hệ thống không phải "auction-only"; luồng thỏa thuận là luồng chính.

## 5. Câu hỏi KH còn mở ảnh hưởng thiết kế

Q07 (định nghĩa lô, đơn vị), Q08 (người dùng bên ngoài), Q09 (tư cách, ACT-04 mua trực tiếp), Q10 (hạn mức ACT-03), Q11 (xác nhận / hủy giao dịch), Q13 (trạng thái lô), Q16 (danh mục mặt hàng), Q19 (nội dung thẩm định), Q21 (chứng từ tiếp nhận bắt buộc, có in phiếu không), Q22 (nghĩa của 「荷目」, chủ hàng có bắt buộc không). Khi KH trả lời khác giả định, phần thiết kế bị ảnh hưởng ghi ở mục Branches / Prototype khác thiết kế của từng screen spec và ở ADR liên quan.

Q21, Q22 thêm ngày 2026-11-28 từ review LAB-2 (R14, R13); LAB-2 hẹn thêm ở phase 8 nhưng chưa làm.
