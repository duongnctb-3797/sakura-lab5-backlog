# Task list

> Bảng tổng của mọi task; chi tiết (AC, spec) nằm ở issue GitHub và `stories/`. Sinh từ `backlog/` bằng `scripts/render-backlog.py`.

## 1. Task

| Mã | Issue GitHub | Task | Story (WBS) | Nhóm | Phụ trách | Trạng thái | Bắt đầu | Kết thúc | Cập nhật | Ghi chú |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-USR-01-01 |  | Auth, profiles + role, app_has_role, app_is_internal, RLS nền | E-USR-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-USR-01-02 |  | Lớp API chung: requireApiUser, chặn khác origin, rpcResponse, lỗi 500 có câu | E-USR-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-USR-01-03 |  | Màn đăng nhập, menu theo role, xử lý 401 / 403 / 404 | E-USR-01 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-USR-01-04 |  | Kiểm thử E-USR-01 + ma trận quyền 7 màn | E-USR-01 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-PTY-02-01 |  | ★ Bảng parties theo loại ACT, app_party_is_valid, dữ liệu mẫu | E-PTY-02 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-PTY-02-02 |  | ★ Kiểm thử hiệu lực ba loại người mua | E-PTY-02 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-AUD-01-01 |  | ★ audit_logs chỉ ghi thêm, app_reject, phân vùng theo tháng | E-AUD-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-AUD-01-02 |  | Kiểm thử E-AUD-01 | E-AUD-01 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-OPS-01-01 |  | Bảng attachments, kho file, API POST /api/attachments/upload-url, job dọn file tạm | E-OPS-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-OPS-01-02 |  | API GET /api/attachments/{id} kiểm role theo loại file | E-OPS-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-OPS-01-03 |  | Component chọn và tải file | E-OPS-01 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-OPS-01-04 |  | Kiểm thử E-OPS-01 | E-OPS-01 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-P3.1-01 |  | Hàm DB dùng chung: ngày nghiệp vụ, day_locks + app_day_guard, sinh mã, kiểm số | P3.1 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-P3.1-02 |  | Layout, header, bảng + bộ lọc trên URL + phân trang | P3.1 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-P3.1-03 |  | Form, hộp thoại xác nhận, 5 loại thông báo | P3.1 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-P3.1-04 |  | Banner mất mạng và khóa nút ghi | P3.1 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-P3.1-05 |  | Kiểm thử UI chung: bàn phím, a11y, tablet | P3.1 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-P6.4-01 |  | Dựng Next.js + Supabase (dev, staging) + Vercel, đường chạy migration | P6.4 | Infra |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-P6.4-02 |  | CI: lint, typecheck, unit test, test hàm DB, kiểm migration | P6.4 | Infra |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-01-01 |  | Migration lots, items, item_categories (+ dữ liệu mẫu), temp_code, client_recorded_at, index | E-LOT-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-01-02 |  | ★ Hàm lot_create: chống tạo trùng, kiểm ACT-01, câu lỗi riêng, file theo path | E-LOT-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-01-03 |  | API GET /api/lots/options + POST /api/lots | E-LOT-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-01-04 |  | API GET /api/lots (phân trang, hạng mới nhất) | E-LOT-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-01-05 |  | ★ Hàm lot_create_offline + API POST /api/lots/sync, /api/lots/sync/discard | E-LOT-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-01-06 |  | Form nhập lô SC-LOT-02 | E-LOT-01 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-01-07 |  | Màn SC-LOT-01 danh sách lô | E-LOT-01 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-01-08 |  | ★ Lưu lô trên máy khi mất mạng (IndexedDB, số tạm, cache lựa chọn) | E-LOT-01 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-01-09 |  | ★ Bộ đồng bộ ở khung app (gửi lần lượt, thử lại, cảnh báo đăng xuất) | E-LOT-01 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-01-10 |  | Khối lô trên máy ở SC-LOT-01 (再送信, 修正, 破棄) | E-LOT-01 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-01-11 |  | ★ Thử mất mạng trên tablet thật (PoC) | E-LOT-01 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-01-12 |  | Kiểm thử E-LOT-01 | E-LOT-01 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-02-01 |  | Bảng appraisal_grades + hàm lot_record_appraisal + API POST /api/lots/{id}/appraisal | E-LOT-02 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-02-02 |  | Vùng thẩm định SC-LOT-03 (item 19–25) | E-LOT-02 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-02-03 |  | Kiểm thử E-LOT-02 | E-LOT-02 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-03-01 |  | ★ Sổ lot_qty_ledger, chặn âm, app_recompute_lot_status | E-LOT-03 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-03-02 |  | API GET /api/lots/{id} (dayLocked, unitLocked, 404) | E-LOT-03 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-03-03 |  | SC-LOT-03 khung trang: thông tin, số lượng, sổ, chứng từ, giao dịch của lô | E-LOT-03 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-03-04 |  | Kiểm thử E-LOT-03 | E-LOT-03 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-04-01 |  | Hàm lot_update hai vị từ + API PATCH /api/lots/{id} | E-LOT-04 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-04-02 |  | Khối sửa lô SC-LOT-03 (item 10–18) | E-LOT-04 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-04-03 |  | Kiểm thử E-LOT-04 | E-LOT-04 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-05-01 |  | Hàm lot_publish + API POST /api/lots/{id}/publish | E-LOT-05 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-05-02 |  | Nút công khai + hộp thoại (item 26, 27) | E-LOT-05 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-LOT-05-03 |  | Kiểm thử E-LOT-05 | E-LOT-05 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-01 |  | Migration trades, trade_adjustments, corrections, correction_events, view trade_effective, RLS, index | E-TRD-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-02 |  | ★ Hàm create_trade_draft, chống tạo trùng bằng p_id | E-TRD-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-03 |  | Hàm confirm_trade: transaction, khóa dòng, kiểm, trừ sổ lô | E-TRD-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-04 |  | ★ Cảnh báo hạn mức ACT-03 (chỉ cảnh báo, không chặn) | E-TRD-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-05 |  | API GET /api/trades/options (tìm lô ở server) | E-TRD-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-06 |  | API POST /api/trades (lưu nháp, lưu + xác nhận) | E-TRD-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-07 |  | Hàm update_trade_draft + API PATCH /api/trades/{id}, POST /api/trades/{id}/confirm | E-TRD-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-08 |  | API GET /api/trades (lọc, phân trang, giá trị hiệu lực) | E-TRD-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-09 |  | Form dùng chung trade-entry-form (SC-TRD-02) | E-TRD-01 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-10 |  | Ô chọn lô tìm ở server, giữ thao tác bàn phím | E-TRD-01 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-11 |  | Màn SC-TRD-01 danh sách giao dịch | E-TRD-01 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-12 |  | ★ Nhãn trạng thái giao dịch theo FIG-012 (確認待ち, 更正) | E-TRD-01 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-13 |  | SC-TRD-04 vùng D sửa nháp + hộp thoại xác nhận (40), lưu nháp (42) | E-TRD-01 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-14 |  | ★ Test hai người xác nhận cùng lô + load test giờ cao điểm | E-TRD-01 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-01-15 |  | Kiểm thử E-TRD-01 | E-TRD-01 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-02-01 |  | Hàm cancel_trade + API POST /api/trades/{id}/cancel | E-TRD-02 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-02-02 |  | Nút hủy + hộp thoại 41 | E-TRD-02 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-02-03 |  | Kiểm thử E-TRD-02 | E-TRD-02 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-03-01 |  | ★ Giờ đấu giá trong ngày nghiệp vụ: app_auction_time_ok | E-TRD-03 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-03-02 |  | Màn SC-TRD-03 trên form dùng chung | E-TRD-03 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-03-03 |  | Kiểm thử E-TRD-03 | E-TRD-03 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-04-01 |  | Bảng trade_events và ghi ở 7 hàm | E-TRD-04 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-04-02 |  | API GET /api/trades/{id} | E-TRD-04 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-04-03 |  | SC-TRD-04 khung trang, vùng A, B, C | E-TRD-04 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-04-04 |  | SC-TRD-04 vùng E lịch sử (item 28–30) | E-TRD-04 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-TRD-04-05 |  | Kiểm thử E-TRD-04 | E-TRD-04 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-COR-01-01 |  | Hàm request_correction + API POST /api/corrections nhận file thật | E-COR-01 | BE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-COR-01-02 |  | Khối đính chính (item 31–39) + hộp thoại 43 | E-COR-01 | FE |  | Chưa bắt đầu |  |  | 2026-12-01 |  |
| T-COR-01-03 |  | Kiểm thử E-COR-01 (phần SC-TRD-04) | E-COR-01 | QA |  | Chưa bắt đầu |  |  | 2026-12-01 |  |

## 2. Trạng thái

| Trạng thái | Nghĩa |
| --- | --- |
| Chưa bắt đầu | Đã có issue, chưa làm |
| Đang làm | In Progress |
| Đang review | In Review |
| Xong | Done, issue đã đóng |
| Tạm dừng | Blocked, ghi lý do ở Ghi chú |

## 3. Quy ước

- Mã task `T-{nhóm}-{số story}-{nn}`, đánh liền trong story theo BE → FE → QA → Infra (task-breakdown §1).
- ★ = nhãn `rang-buoc-dac-thu`.
- Task luôn là con của một nhóm BE / FE / QA / Infra của một story; không có task mồ côi.
