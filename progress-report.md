# Báo cáo tiến độ — Sprint 1 (giả lập)

## 1. Iteration và thời gian giả lập

| Mục | Nội dung |
| --- | --- |
| Iteration trên Project | **Sprint 1** (field Iteration của [GitHub Project](https://github.com/users/duongnctb-3797/projects/1); 50 task gắn Iteration này) |
| Thời gian giả lập | **2027-02-15 → 2027-02-26** (10 ngày làm việc; dời ra sau Tết Nguyên đán, PREMISE H9) |
| Phạm vi | Backlog LAB-5: 7 màn Lô hàng + Giao dịch và phần nền tảng các màn này dùng |
| Người lập / ngày lập | Leader nhóm phát triển · 2027-02-26 |
| Lưu ý | **Số liệu giả lập**, sinh bằng `scripts/simulate-sprint.py` từ backlog và giờ ước lượng ([estimate.md](estimate.md)); không phải dự án thật. Một sprint chỉ là tín hiệu ban đầu, chưa đủ để kết luận tốc độ của đội |

**Tóm tắt**

- **Trễ nhỏ, 1 việc chưa xong.** Việc xử lý bản ghi nhập lúc mất mạng bị lỗi tốn thêm 6 giờ, kéo theo việc sổ số lượng khả dụng của lô còn dở 6 giờ. Việc này chuyển lên đầu Sprint 2. Ngoài ra không có việc nào bị chặn.
- **Xong 31 / 32 việc cam kết (94 % số giờ).** Toàn bộ phần nền tảng đã chạy: môi trường + CI, đăng nhập và phân quyền, giao diện chung, nhật ký audit, kiểm hiệu lực bên tham gia, đính kèm file. Phần lô hàng có màn danh sách, form nhập lô và lưu tạm trên máy khi mất mạng. Phần giao dịch có bảng dữ liệu, form và màn danh sách.
- **Cần lưu ý về lịch:** phát triển bắt đầu muộn 2 tuần so với lịch ban đầu vì trùng Tết (mục 4). Màn hình đang làm trước theo mô tả API, chưa ghép với server thật. QA mới viết ca kiểm, chạy kiểm xong 1 phần (đính kèm file).

## 2. Trạng thái

<!-- gen:sprint-by-status -->
| Trạng thái (field Status) | Số issue | Tổng SWP | Ghi chú |
| --- | --- | --- | --- |
| Done (xong) | 31 | 91 | 31 / 32 task cam kết; issue đã đóng |
| In Progress (đang làm) | 19 | 73 | T-LOT-03-01: cam kết chưa xong, chuyển sang Sprint 2 · 18 task làm dở có chủ đích (QA viết ca kiểm trước, FE bắt đầu cuối sprint) |
| In Review | 0 | 0 | Giả lập không tách bước review; task xong là đã review chéo và merge |
| Todo trong Sprint 1 | 0 | 0 | Không có |
| Todo, chưa vào sprint nào | 24 | 94 | Chờ Sprint 2 trở đi |
| **Tổng backlog** | **74** | **258** | Issue nhóm / story / epic không đếm ở đây; Status của chúng tính từ task con |
<!-- /gen:sprint-by-status -->

**Chỉ số sprint**

<!-- gen:sprint-summary -->
| Chỉ số | Giá trị |
| --- | --- |
| Thời gian | 2027-02-15 → 2027-02-26 (10 ngày làm việc) |
| Sức chứa đội | 360 giờ |
| Cam kết lúc planning | 32 task · 194 giờ ước lượng |
| Xong | 31 / 32 task · 182 / 194 giờ (94 %) |
| Còn lại cuối sprint | 6 giờ · 1 task chuyển sang sprint sau |
| Làm dở có chủ đích (ngoài cam kết) | 18 task · 69 giờ: QA viết ca kiểm 16 story, FE bắt đầu 2 task cuối sprint |
| Giờ đã làm / sức chứa | 263 / 360 giờ |
| Task lệch kế hoạch | 1 |
<!-- /gen:sprint-summary -->

Giờ đã làm (263) lớn hơn giờ cam kết vì có **phần làm dở có chủ đích**: QA viết trước ca kiểm cho các story từ spec, FE bắt đầu 2 việc cuối sprint. Các việc này chạy tiếp ở sprint sau nên không tính vào burndown. Còn khoảng 97 giờ sức chứa trống, chủ yếu ở QA, vì QA chỉ chạy kiểm được khi cả story xong (PREMISE H11).

**Từng task trong Sprint 1**

<!-- gen:sprint-status -->
| Task | Story | Phụ trách | Giờ ước | Giờ đã làm | Trạng thái | Xong (kế hoạch → thực tế) |
| --- | --- | --- | --- | --- | --- | --- |
| [T-LOT-03-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/98) Sổ lot_qty_ledger, chặn âm, app_recompute_lot_status | E-LOT-03 | BE-1 | 12 | 6 | Đang làm | 02-26 → — |
| [T-P6.4-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/81) Dựng Next.js + Supabase (dev, staging) + Vercel, đường chạy migration | P6.4 | BE-1 | 6 | 6 | Xong | 02-15 → 02-15 |
| [T-P6.4-02](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/82) CI: lint, typecheck, unit test, test hàm DB, kiểm migration | P6.4 | BE-1 | 8 | 8 | Xong | 02-17 → 02-17 |
| [T-USR-01-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/64) Auth, profiles + role, app_has_role, app_is_internal, RLS nền | E-USR-01 | BE-1 | 8 | 8 | Xong | 02-18 → 02-18 |
| [T-USR-01-02](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/65) Lớp API chung: requireApiUser, chặn khác origin, rpcResponse, lỗi 500 có câu | E-USR-01 | BE-1 | 4 | 4 | Xong | 02-19 → 02-19 |
| [T-USR-01-03](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/66) Màn đăng nhập, menu theo role, xử lý 401 / 403 / 404 | E-USR-01 | FE-1 | 8 | 8 | Xong | 02-17 → 02-17 |
| [T-P3.1-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/76) Hàm DB dùng chung: ngày nghiệp vụ, day_locks + app_day_guard, sinh mã, kiểm số | P3.1 | BE-2 | 8 | 8 | Xong | 02-17 → 02-17 |
| [T-P3.1-02](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/77) Layout, header, bảng + bộ lọc trên URL + phân trang | P3.1 | FE-1 | 4 | 4 | Xong | 02-16 → 02-16 |
| [T-P3.1-03](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/78) Form, hộp thoại xác nhận, 5 loại thông báo | P3.1 | FE-1 | 8 | 8 | Xong | 02-19 → 02-19 |
| [T-P3.1-04](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/79) Banner mất mạng và khóa nút ghi | P3.1 | FE-1 | 2 | 2 | Xong | 02-19 → 02-19 |
| [T-AUD-01-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/70) audit_logs chỉ ghi thêm, app_reject, phân vùng theo tháng | E-AUD-01 | BE-2 | 8 | 8 | Xong | 02-18 → 02-18 |
| [T-PTY-02-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/68) Bảng parties theo loại ACT, app_party_is_valid, dữ liệu mẫu | E-PTY-02 | BE-2 | 8 | 8 | Xong | 02-19 → 02-19 |
| [T-OPS-01-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/72) Bảng attachments, kho file, API POST /api/attachments/upload-url, job dọn file tạm | E-OPS-01 | BE-1 | 12 | 12 | Xong | 02-23 → 02-23 |
| [T-OPS-01-02](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/73) API GET /api/attachments/{id} kiểm role theo loại file | E-OPS-01 | BE-1 | 4 | 4 | Xong | 02-23 → 02-23 |
| [T-OPS-01-03](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/74) Component chọn và tải file | E-OPS-01 | FE-2 | 8 | 8 | Xong | 02-22 → 02-22 |
| [T-OPS-01-04](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/75) Kiểm thử E-OPS-01 | E-OPS-01 | QA-2 | 4 | 4 | Xong | 02-24 → 02-24 |
| [T-LOT-01-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/83) Migration lots, items, item_categories (+ dữ liệu mẫu), temp_code, client_recorded_at, index | E-LOT-01 | BE-2 | 4 | 4 | Xong | 02-22 → 02-22 |
| [T-LOT-01-04](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/86) API GET /api/lots (phân trang, hạng mới nhất) | E-LOT-01 | BE-2 | 2 | 2 | Xong | 02-22 → 02-22 |
| [T-LOT-01-13](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/137) Hàm lot_offline_discard + API POST /api/lots/sync/discard | E-LOT-01 | BE-2 | 4 | 10 | Xong | 02-23 → 02-24 |
| [T-LOT-01-06](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/88) Form nhập lô SC-LOT-02 | E-LOT-01 | FE-2 | 8 | 8 | Xong | 02-23 → 02-23 |
| [T-LOT-01-07](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/89) Màn SC-LOT-01 danh sách lô | E-LOT-01 | FE-2 | 4 | 4 | Xong | 02-17 → 02-17 |
| [T-LOT-01-08](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/90) Lưu lô trên máy khi mất mạng (IndexedDB, số tạm, cache lựa chọn) | E-LOT-01 | FE-2 | 12 | 12 | Xong | 02-25 → 02-25 |
| [T-LOT-03-03](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/100) SC-LOT-03 khung trang: thông tin, số lượng, sổ, chứng từ, giao dịch của lô | E-LOT-03 | FE-1 | 8 | 8 | Xong | 02-22 → 02-22 |
| [T-TRD-01-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/108) Migration trades, trade_adjustments, corrections, correction_events, view trade_effective, RLS, index | E-TRD-01 | BE-2 | 8 | 8 | Xong | 02-24 → 02-25 |
| [T-TRD-01-05](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/112) API GET /api/trades/options (tìm lô ở server) | E-TRD-01 | BE-2 | 4 | 4 | Xong | 02-25 → 02-26 |
| [T-TRD-01-08](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/115) API GET /api/trades (lọc, phân trang, giá trị hiệu lực) | E-TRD-01 | BE-2 | 2 | 2 | Xong | 02-25 → 02-26 |
| [T-TRD-01-09](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/116) Form dùng chung trade-entry-form (SC-TRD-02) | E-TRD-01 | FE-1 | 8 | 8 | Xong | 02-24 → 02-24 |
| [T-TRD-01-10](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/117) Ô chọn lô tìm ở server, giữ thao tác bàn phím | E-TRD-01 | FE-1 | 4 | 4 | Xong | 02-15 → 02-15 |
| [T-TRD-01-11](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/118) Màn SC-TRD-01 danh sách giao dịch | E-TRD-01 | FE-1 | 4 | 4 | Xong | 02-24 → 02-24 |
| [T-TRD-01-12](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/119) Nhãn trạng thái giao dịch theo FIG-012 (確認待ち, 更正) | E-TRD-01 | FE-1 | 2 | 2 | Xong | 02-25 → 02-25 |
| [T-TRD-04-04](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/132) SC-TRD-04 vùng E lịch sử (item 28–30) | E-TRD-04 | FE-2 | 4 | 4 | Xong | 02-15 → 02-15 |
| [T-LOT-02-02](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/96) Vùng thẩm định SC-LOT-03 (item 19–25) | E-LOT-02 | FE-1 | 4 | 4 | Xong | 02-25 → 02-25 |
| [T-USR-01-04](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/67) Kiểm thử E-USR-01 + ma trận quyền 7 màn | E-USR-01 | QA-1 | 12 | 6 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-P3.1-05](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/80) Kiểm thử UI chung: bàn phím, a11y, tablet | P3.1 | QA-1 | 6 | 3 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-AUD-01-02](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/71) Kiểm thử E-AUD-01 | E-AUD-01 | QA-1 | 4 | 2 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-PTY-02-02](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/69) Kiểm thử hiệu lực ba loại người mua | E-PTY-02 | QA-2 | 8 | 4 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-LOT-01-09](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/91) Bộ đồng bộ ở khung app (gửi lần lượt, thử lại, cảnh báo đăng xuất) | E-LOT-01 | FE-2 | 12 | 6 | Làm dở có chủ đích · bắt đầu cuối sprint | sprint sau → — |
| [T-LOT-01-11](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/93) Thử mất mạng trên tablet thật (PoC) | E-LOT-01 | QA-2 | 12 | 6 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-LOT-01-12](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/94) Kiểm thử E-LOT-01 | E-LOT-01 | QA-2 | 8 | 4 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-LOT-03-04](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/101) Kiểm thử E-LOT-03 | E-LOT-03 | QA-1 | 8 | 4 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-TRD-01-14](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/121) Test hai người xác nhận cùng lô + load test giờ cao điểm | E-TRD-01 | QA-2 | 12 | 6 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-TRD-01-15](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/122) Kiểm thử E-TRD-01 | E-TRD-01 | QA-2 | 12 | 6 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-TRD-04-05](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/133) Kiểm thử E-TRD-04 | E-TRD-04 | QA-2 | 8 | 4 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-LOT-02-03](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/97) Kiểm thử E-LOT-02 | E-LOT-02 | QA-1 | 4 | 2 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-LOT-04-02](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/103) Khối sửa lô SC-LOT-03 (item 10–18) | E-LOT-04 | FE-1 | 8 | 6 | Làm dở có chủ đích · bắt đầu cuối sprint | sprint sau → — |
| [T-LOT-04-03](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/104) Kiểm thử E-LOT-04 | E-LOT-04 | QA-2 | 4 | 2 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-LOT-05-03](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/107) Kiểm thử E-LOT-05 | E-LOT-05 | QA-1 | 4 | 2 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-TRD-02-03](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/125) Kiểm thử E-TRD-02 | E-TRD-02 | QA-1 | 4 | 2 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-TRD-03-03](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/128) Kiểm thử E-TRD-03 | E-TRD-03 | QA-1 | 4 | 2 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
| [T-COR-01-03](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/136) Kiểm thử E-COR-01 (phần SC-TRD-04) | E-COR-01 | QA-1 | 4 | 2 | Làm dở có chủ đích · viết ca kiểm | sprint sau → — |
<!-- /gen:sprint-status -->

## 3. Burndown

<!-- gen:sprint-burndown -->
![Burndown Sprint 1](progress/burndown-sprint-1.svg)

| Cuối ngày | Kế hoạch (giờ còn lại) | Thực tế (giờ còn lại) | Lệch |
| --- | --- | --- | --- |
| Đầu sprint | 194 | 194 | +0 |
| 2027-02-15 | 175 | 178 | +3 |
| 2027-02-16 | 155 | 158 | +3 |
| 2027-02-17 | 136 | 138 | +2 |
| 2027-02-18 | 116 | 120 | +4 |
| 2027-02-19 | 97 | 98 | +1 |
| 2027-02-22 | 78 | 74 | -4 |
| 2027-02-23 | 58 | 56 | -2 |
| 2027-02-24 | 39 | 36 | -3 |
| 2027-02-25 | 19 | 18 | -1 |
| 2027-02-26 | 0 | 6 | +6 |
<!-- /gen:sprint-burndown -->

**Thực tế lệch kế hoạch ở đâu.** Đường thực tế bám sát kế hoạch suốt sprint. Ngày 02-22 → 02-25 còn nhanh hơn, vì màn hình làm song song với server theo mô tả API (PREMISE H10). Ngày cuối lệch +6 giờ: đó là phần còn lại của việc sổ số lượng, hệ quả của việc lệch giờ duy nhất dưới đây.

<!-- gen:sprint-deviations -->
| Task | Chuyện gì xảy ra | Giờ ước → thực tế | Trạng thái cuối sprint |
| --- | --- | --- | --- |
| T-LOT-01-13 Hàm lot_offline_discard + API POST /api/lots/sync/discard | Bản ghi lỗi gửi lên kèm toàn bộ nội dung và đường dẫn chứng từ còn trên máy; phải thêm bước kiểm nội dung (trường bắt buộc, cỡ) trước khi ghi vào nhật ký audit, mất thêm 6 giờ. BE-2 trễ theo, nên bảng giao dịch (T-TRD-01-01) xong muộn 1 ngày và sổ số lượng (T-LOT-03-01) của BE-1 bắt đầu muộn | 4 → 10 (đã làm 10) | Xong |
<!-- /gen:sprint-deviations -->

T-LOT-03-01 (sổ số lượng khả dụng) còn 6 / 12 giờ, chuyển sang đầu Sprint 2. Việc này không làm trễ màn nào đã hứa xong trong Sprint 1.

## 4. Rủi ro trễ

Mốc theo lịch LAB-1 ([schedule.md](project/01_management/schedule.md) §2): kết thúc phát triển **2027-05-07** · M-04 sẵn sàng UAT **2027-06-04** · M-06 go-live **2027-08-09**.

| # | Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào | Mức |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Phát triển bắt đầu muộn 2 tuần (Sprint 1 dời ra sau Tết; lịch ban đầu chưa trừ Tết Nguyên đán) | Cả backlog (epic [#1](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/1), [#2](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/2), [#3](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/3)) | Kết thúc phát triển 2027-05-07 → kéo theo M-04 (2027-06-04) nếu không bù được 2 tuần | Theo dõi tốc độ thêm 2 sprint rồi báo lại khả năng giữ mốc. Nếu không giữ được, đề xuất phương án (thêm người hoặc lùi mốc) để khách hàng quyết | PM · báo lại cuối Sprint 3 (2027-03-26) | Cao |
| 2 | Phần làm khi mất mạng còn nhiều việc khó: đồng bộ, khối lô trên máy, thử trên tablet thật. Việc đầu tiên đã tốn gấp 2.5 lần ước lượng | [#87](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/87) T-LOT-01-05, [#91](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/91) T-LOT-01-09, [#92](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/92) T-LOT-01-10, [#93](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/93) T-LOT-01-11, [#98](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/98) T-LOT-03-01 | Story nhập lô (E-LOT-01) trễ thêm khoảng 1 sprint nếu các việc còn lại cũng vượt giờ; ảnh hưởng kết thúc phát triển 2027-05-07 | Đưa lên đầu Sprint 2; thử trên tablet thật sớm. Cần khách hàng chốt loại tablet và trình duyệt | BE-2, FE-2, QA-2 · Sprint 2 (2027-03-01 → 03-12); PM xin KH trả lời Q12 trước 2027-03-01 | Cao |
| 3 | Màn hình làm theo mô tả API, chưa ghép với server thật | Task kiểm thử của từng story, vd. [#94](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/94) T-LOT-01-12, [#122](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/122) T-TRD-01-15 | Khi ghép có thể lộ chỗ lệch, phải sửa lại cả hai bên; ảnh hưởng kết thúc phát triển 2027-05-07 | BE ưu tiên xong API cho các màn đã có; QA chạy kiểm ghép ngay khi từng API xong | Leader · mỗi sprint, từ Sprint 2 | Trung bình |
| 4 | Chưa có trả lời về tư cách người mua (bên đăng ký có được mua trực tiếp không). Phần kiểm hiệu lực đang làm theo giả định "được mua khi đăng ký còn hiệu lực" | [#68](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/68) T-PTY-02-01, [#69](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/69) T-PTY-02-02, [#110](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/110) T-TRD-01-03 | Nếu câu trả lời khác giả định, phải sửa hàm kiểm và ca kiểm; kiểm thử phần này chưa chốt được trước M-04 (2027-06-04) | Giữ giả định, ghi rõ trong ca kiểm; sửa ngay khi có trả lời | PM hỏi lại KH (Q09) tuần 2027-03-01; BE-2, QA-2 sửa trong sprint nhận được trả lời | Trung bình |
| 5 | Phía server là nút cổ chai: màn hình và kiểm thử đều chờ API, QA mới dùng khoảng một nửa thời gian | Task BE của Sprint 2, vd. [#87](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/87) T-LOT-01-05, [#109](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/109) T-TRD-01-02, [#110](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/110) T-TRD-01-03 | Nếu server chậm thì cả đội chờ theo; ảnh hưởng kết thúc phát triển 2027-05-07 | Màn hình tiếp tục làm theo mô tả API; QA viết ca kiểm trước. Xem xét cân lại người | Leader · planning Sprint 3 (2027-03-15) | Trung bình |

Ước tính thô (chỉ là tín hiệu): backlog 7 màn còn khoảng **259 / 516 giờ**. Với tốc độ Sprint 1 (đã làm 263 giờ), cần thêm khoảng 1–2 sprint để xong phạm vi này, chưa tính rủi ro 2.

## 5. Cần khách hàng xác nhận

1. **Ngày bắt đầu phát triển:** đồng ý dời Sprint 1 ra sau Tết (2027-02-15) không, và lịch nghỉ Tết thực tế của đội là ngày nào.
2. **Tư cách người mua:** bên đăng ký (買出人) có được mua trực tiếp ở chợ không (rủi ro 4).
3. **Thiết bị:** loại tablet và trình duyệt sẽ dùng ở khu tiếp nhận, để thử phần mất mạng trên máy thật (rủi ro 2).

## 6. Kế hoạch sprint sau

Sprint 2: 2027-03-01 → 2027-03-12.
- Xong việc chuyển sang: sổ số lượng khả dụng.
- Phần mất mạng: đồng bộ khi có mạng lại, khối lô trên máy ở màn danh sách, thử trên tablet thật.
- Server cho nhập lô và giao dịch: tạo lô, tạo nháp và xác nhận giao dịch (kiểm hiệu lực, số lượng).
- QA: chạy kiểm các story đã có ca kiểm khi server xong; ghép màn hình với API thật.

---
Mã tham chiếu: task `T-…` (issue GitHub, link trong bảng) · rủi ro LAB-1 R-006 (mất mạng), R-014 (ngày nghỉ) · câu hỏi khách hàng Q09 (tư cách), Q12 (thiết bị) · giả định tư cách: `spec/PREMISE.md` dòng 8 · lịch: [schedule.md](project/01_management/schedule.md), [PREMISE.md](PREMISE.md) A7, H9–H12 · cách giả lập: `progress/sprint-1-plan.json`.
