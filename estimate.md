# Estimate — backlog LAB-5 (chợ Sakura, 7 màn Lô + Giao dịch)

Ước lượng hai bước: chấm độ lớn từng task bằng **SWP** (Work Point = Scope × Complexity), rồi quy ra giờ bằng hệ số k. Phạm vi và các giả định nền: [PREMISE.md](PREMISE.md). Danh sách task: [task-breakdown.md](task-breakdown.md).

## 1. Cách chấm SWP

- **SWP = Scope × Complexity**, mỗi trục 1–3, nên SWP ∈ {1, 2, 3, 4, 6, 9}. Task 9 bắt tách; task 6 xem có nên tách không, giữ thì ghi lý do.
- **Scope:** 1 = một mảnh nhỏ · 2 = một thành phần trọn (1 hàm DB lớn, 1 API kèm hàm, 1 màn / form) · 3 = nhiều thành phần.
- **Complexity:** 1 = CRUD / hiển thị · 2 = luật nghiệp vụ, nhiều nhánh, chuyển trạng thái, quyền · 3 = khóa dòng, đồng thời, sổ số lượng, mất mạng.
- **Quy ước Leader chốt sau review mẫu (2026-12-02):** C3 chỉ dành cho khóa dòng / đồng thời / sổ số lượng / mất mạng; transaction ghi nhiều bảng thông thường vẫn là C2. Hàm có chuyển trạng thái tối thiểu C2.
- Thang do team đặt (**Giả định**). Tài liệu Work Point của khóa học chưa có thang chuẩn, nên Leader hiệu chỉnh thang bằng cách review mẫu (mục 3).
- Cách làm: AI chấm mọi task, mỗi trục ghi một dòng lý do trỏ spec → so chéo các task cùng kiểu → so với task LAB-1 theo story → Leader review mẫu → sửa thì áp cho mọi task cùng kiểu. Skill: [skills/work-point-scoring/](skills/work-point-scoring/). Báo cáo đầy đủ (từng task, cờ, so LAB-1): [swp-report/index.html](swp-report/index.html).
- SWP được ghi vào field **SWP** của GitHub Project: task = điểm của task; nhóm / story / epic = tổng các task con.

## 2. SWP theo epic và story

<!-- gen:swp-totals -->
| Epic | Story | Task | SWP |
| --- | --- | --- | --- |
| **E-BASE** | 6 | 19 | **65** |
| | E-USR-01 Đăng nhập theo role | 4 | 16 |
| | E-PTY-02 Kiểm tra hiệu lực bên tham gia | 2 | 8 |
| | E-AUD-01 Ghi audit log | 2 | 6 |
| | E-OPS-01 Đính kèm file dùng chung | 4 | 14 |
| | P3.1 UI và hàm DB dùng chung | 5 | 14 |
| | P6.4 Môi trường và CI | 2 | 7 |
| **E-LOT** | 5 | 26 | **96** |
| | E-LOT-01 Tiếp nhận lô | 13 | 51 |
| | E-LOT-02 Ghi kết quả thẩm định | 3 | 8 |
| | E-LOT-03 Số lượng khả dụng và trang chi tiết lô | 4 | 18 |
| | E-LOT-04 Sửa lô có lý do | 3 | 12 |
| | E-LOT-05 Công khai lô | 3 | 7 |
| **E-TRD** | 5 | 29 | **97** |
| | E-TRD-01 Giao dịch thỏa thuận | 15 | 54 |
| | E-TRD-02 Hủy giao dịch | 3 | 9 |
| | E-TRD-03 Kết quả đấu giá | 3 | 6 |
| | E-TRD-04 Tra cứu, lịch sử giao dịch | 5 | 18 |
| | E-COR-01 Gửi đính chính (phần trên SC-TRD-04) | 3 | 10 |
| **Tổng** | 16 | 74 | **258** |
<!-- /gen:swp-totals -->

## 3. Issue mẫu (Leader review)

Cách chọn mẫu: mọi task ràng buộc đặc thù (★) · task bị cờ lệch so với task cùng kiểu hoặc bắt tách · task SWP cao nhất và thấp nhất · task lớn nhất của story lệch LAB-1 · mỗi epic ít nhất 2 task.

Kết quả review:
- **T-LOT-01-05** (SWP 9) tách thành hai task: T-LOT-01-05 = hàm + API đồng bộ (6) và **T-LOT-01-13** = hàm + API bỏ bản ghi lỗi (2). Mã mới đặt cuối story để các mã và issue cũ không đổi.
- **T-LOT-05-01** (công khai lô) sửa C1 → C2, SWP 2 → 4, vì có chuyển trạng thái. Đã rà các task C1 còn lại, không task BE nào cùng kiểu.
- Các mẫu còn lại: đồng ý.

<!-- gen:swp-samples -->
| Task | Loại | S × C = SWP | Lý do Scope | Lý do Complexity | Leader review |
| --- | --- | --- | --- | --- | --- |
| [T-PTY-02-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/68) ★ Bảng parties theo loại ACT, app_party_is_valid, dữ liệu mẫu | BE | 2 × 2 = **4** | Bảng parties + hàm app_party_is_valid + dữ liệu mẫu (D-PARTY) | 3 căn cứ tham gia không gộp, 4 trạng thái, kỳ hiệu lực (ADR-0003) | đồng ý |
| [T-PTY-02-02](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/69) ★ Kiểm thử hiệu lực ba loại người mua | QA | 2 × 2 = **4** | 3 loại người mua × 4 trạng thái × 2 màn | Ca biên: hiệu lực lúc tạo nháp khác lúc xác nhận | đồng ý |
| [T-AUD-01-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/70) ★ audit_logs chỉ ghi thêm, app_reject, phân vùng theo tháng | BE | 2 × 2 = **4** | Bảng audit_logs + trigger + app_reject + RLS + phân vùng (ADR-0008, D7) | Chặn UPDATE / DELETE, phân vùng tháng; không có đồng thời | đồng ý |
| [T-P3.1-04](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/79) Banner mất mạng và khóa nút ghi | FE | 1 × 1 = **1** | 1 hook + 1 banner | Theo sự kiện online / offline | đồng ý |
| [T-P6.4-02](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/82) CI: lint, typecheck, unit test, test hàm DB, kiểm migration | Infra | 2 × 2 = **4** | 1 workflow CI nhiều bước | Test hàm DB trên Postgres tạm, kiểm migration | đồng ý |
| [T-LOT-01-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/83) Migration lots, items, item_categories (+ dữ liệu mẫu), temp_code, client_recorded_at, index | BE | 2 × 1 = **2** | 1 migration nhiều bảng + dữ liệu mẫu (D-LOT, D2) | Định nghĩa bảng, ràng buộc, index | đồng ý |
| [T-LOT-01-02](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/84) ★ Hàm lot_create: chống tạo trùng, kiểm ACT-01, câu lỗi riêng, file theo path | BE | 2 × 3 = **6** | 1 hàm DB lớn + chuyển file trong kho (SC-LOT-02 §2.1) | Idempotent p_id, ghi lots + attachments + sổ số lượng + audit trong một transaction | đồng ý |
| [T-LOT-01-05](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/87) ★ Hàm lot_create_offline + API POST /api/lots/sync | BE | 2 × 3 = **6** | Hàm lot_create_offline + API sync (SC-LOT-02 API-4, §2.2) | Idempotent theo clientId, cửa sổ 24 giờ / 5 phút, ngày nghiệp vụ theo giờ ghi (ADR-0006) | sửa S3×C3=9 → S2×C3=6 (Tách: phần discard sang T-LOT-01-13) |
| [T-LOT-01-13](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/137) ★ Hàm lot_offline_discard + API POST /api/lots/sync/discard | BE | 1 × 2 = **2** | 1 hàm DB + 1 API (SC-LOT-02 API-5) | Kiểm lý do, chỉ bản ghi chưa thành lô, ghi audit kèm payload | tách mới S1×C2=2 (phần discard của T-LOT-01-05) |
| [T-LOT-01-08](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/90) ★ Lưu lô trên máy khi mất mạng (IndexedDB, số tạm, cache lựa chọn) | FE | 2 × 3 = **6** | Kho trên máy + số tạm + cache lựa chọn | Mất mạng, IndexedDB + Blob, số tạm theo máy (ADR-0006) | đồng ý |
| [T-LOT-01-09](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/91) ★ Bộ đồng bộ ở khung app (gửi lần lượt, thử lại, cảnh báo đăng xuất) | FE | 2 × 3 = **6** | Bộ đồng bộ ở khung app | Thứ tự theo giờ ghi, thử lại, 3 trạng thái, đổi người đăng nhập | đồng ý |
| [T-LOT-01-11](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/93) ★ Thử mất mạng trên tablet thật (PoC) | QA | 2 × 3 = **6** | Thử trên tablet thật, 2 màn | Mất mạng ở nhiều thời điểm, đổi ca, gửi lại | đồng ý |
| [T-LOT-01-12](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/94) Kiểm thử E-LOT-01 | QA | 2 × 2 = **4** | 8 AC, 2 màn | Nhiều ca kiểm dữ liệu nhập | đồng ý |
| [T-LOT-03-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/98) ★ Sổ lot_qty_ledger, chặn âm, app_recompute_lot_status | BE | 2 × 3 = **6** | Sổ + ràng buộc + hàm tính trạng thái (ADR-0004) | Mọi thay đổi số lượng qua sổ trong transaction, chặn âm khi đồng thời | đồng ý |
| [T-LOT-04-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/102) Hàm lot_update hai vị từ + API PATCH /api/lots/{id} | BE | 2 × 3 = **6** | Hàm lot_update + API (SC-LOT-03 §2) | 12 bước, hai vị từ phải đổi đúng thứ tự, ghi sổ khi đổi số lượng | đồng ý |
| [T-LOT-05-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/105) Hàm lot_publish + API POST /api/lots/{id}/publish | BE | 2 × 2 = **4** | Hàm + API (SC-LOT-03 API-5) | 6 bước kiểm tuần tự + chuyển trạng thái (thang: trạng thái = C2) | sửa S2×C1=2 → S2×C2=4 (Chuyển trạng thái là C2 theo thang; không task C1 nào khác cùng kiểu) |
| [T-TRD-01-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/108) Migration trades, trade_adjustments, corrections, correction_events, view trade_effective, RLS, index | BE | 2 × 2 = **4** | 1 migration 4 bảng + view (D-TRADE, D-SETTLE) | View trade_effective = gốc + chênh lệch đã duyệt; CHECK theo kind | đồng ý |
| [T-TRD-01-02](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/109) ★ Hàm create_trade_draft, chống tạo trùng bằng p_id | BE | 2 × 2 = **4** | 1 hàm DB 9 bước + audit + trade_events (SC-TRD-02 §2) | Kiểm tuần tự, idempotent p_id; chưa đụng số lượng lô | đồng ý |
| [T-TRD-01-04](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/111) ★ Cảnh báo hạn mức ACT-03 (chỉ cảnh báo, không chặn) | BE | 2 × 2 = **4** | Cảnh báo trong hàm + field API (SC-TRD-02 API-1, §2 bước 7) | Tổng theo ngày nghiệp vụ, chỉ ACT-03, cùng công thức hai nơi | đồng ý |
| [T-TRD-01-12](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/119) ★ Nhãn trạng thái giao dịch theo FIG-012 (確認待ち, 更正) | FE | 1 × 1 = **1** | 1 bảng nhãn + 1 câu (G12) | Đổi nhãn hiển thị, enum giữ nguyên | đồng ý |
| [T-TRD-01-14](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/121) ★ Test hai người xác nhận cùng lô + load test giờ cao điểm | QA | 2 × 3 = **6** | Script đồng thời + load test 2 màn | Đồng thời, dữ liệu 7 năm, đo p95 (NFR-PERF-01) | đồng ý |
| [T-TRD-01-15](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/122) Kiểm thử E-TRD-01 | QA | 3 × 2 = **6** | 9 AC, 3 màn, 3 loại người mua | Nhiều ca kiểm lúc xác nhận | đồng ý |
| [T-TRD-02-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/123) Hàm cancel_trade + API POST /api/trades/{id}/cancel | BE | 2 × 3 = **6** | Hàm cancel_trade + API (SC-TRD-04 API-5) | Khóa dòng, hoàn số hiệu lực qua sổ, tính lại trạng thái lô | đồng ý (Vào mẫu sau khi tách T-LOT-01-05 (SWP cao nhất đổi)) |
| [T-TRD-03-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/126) ★ Giờ đấu giá trong ngày nghiệp vụ: app_auction_time_ok | BE | 1 × 2 = **2** | 1 hàm + 2 chỗ gọi (SC-TRD-03 §2) | Biên giờ JST theo ngày nghiệp vụ | đồng ý |
| [T-TRD-04-01](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/129) Bảng trade_events và ghi ở 7 hàm | BE | 2 × 2 = **4** | Bảng + helper + 2 hàm SC-COR (D8) | Chỉ ghi thêm, 9 loại thao tác khớp correction_events | đồng ý |

25 task mẫu · 2 sửa · còn lại đồng ý. Quy ước rút ra: xem mục 1.
<!-- /gen:swp-samples -->

## 4. Quy giờ

- **giờ = ⌈SWP × k⌉**. k = trung vị (giờ LAB-1 / SWP) của các story mốc. Mốc là story LAB-5 khớp 1:1 với một task LAB-1, **chốt trước khi xem giờ** (2026-12-02). Giờ LAB-1 = MD × 8, chưa gồm dự phòng.
- Mốc ở mức story vì LAB-1 ước theo chức năng, mỗi task LAB-1 gồm cả FE / BE / QA.
- Giờ tính gồm code, unit test và tự review; **không gồm** review chéo, họp, PM, dự phòng.
- Task trên 16 giờ phải tách. Giờ sửa tay ghi từng dòng kèm lý do; nếu quá 10 % số task phải sửa tay thì xem lại thang.
- Hai mốc chọn lúc đầu bị bỏ sau khi đọc lại phạm vi (xem bảng): một phần việc của chúng đã dời sang task khác nên không khớp 1:1. Còn 3 mốc, đúng mức tối thiểu của cách làm.

<!-- gen:hours-k -->
| Story LAB-5 | Task LAB-1 | Giờ LAB-1 | SWP | Giờ / SWP | Dùng |
| --- | --- | --- | --- | --- | --- |
| E-OPS-01 | E-OPS-01.1 | 22.4 | 14 | 1.6 | mốc |
| E-LOT-02 | E-LOT-02.1 | 16.0 | 8 | 2.0 | mốc |
| E-TRD-02 | E-TRD-02.1 | 18.4 | 9 | 2.04 | mốc |
| E-AUD-01 | E-AUD-01.1 | — | — | 5.73 | bỏ: phần ghi audit nằm trong AC của 8 task chức năng khác, LAB-1 tính trọn trong E-AUD-01.1 (×1.3 tuân thủ) |
| E-TRD-03 | E-TRD-03.1 | — | — | 4.8 | bỏ: SC-TRD-03 dùng lại form và hàm tạo / xác nhận của E-TRD-01, LAB-1 tính trọn trong E-TRD-03.1 |

**k = 2.0 giờ / SWP** (trung vị 3 mốc) → tổng **516 giờ** (≈ 64.5 người-ngày). Giờ / task: 2 giờ × 6 · 4 giờ × 23 · 6 giờ × 2 · 8 giờ × 29 · 12 giờ × 14. Sửa giờ tay: 0 task.
<!-- /gen:hours-k -->

Giờ từng task ghi ở field **Giờ ước lượng** của GitHub Project; nhóm / story / epic = tổng.

## 5. So với estimate LAB-1

So theo giờ (LAB-1 = MD × 8, bỏ dự phòng). Story ứng với task LAB-1 qua cột `lab1` của backlog. Chênh = (LAB-5 − LAB-1) / LAB-1.

<!-- gen:hours-compare -->
| Epic / story | SWP | Giờ LAB-5 | Task LAB-1 | Giờ LAB-1 | Chênh | Ghi chú |
| --- | --- | --- | --- | --- | --- | --- |
| **E-BASE** | **65** | **130** | | **261.6** | **-50 %** | |
| E-USR-01 | 16 | 32 | E-USR-01.1 | 34.4 | -7 % | LAB-5 không làm MFA (E-USR-01.2, NI-05) |
| E-PTY-02 | 8 | 16 | E-PTY-02.1 | 47.2 | -66 % | Vì sao lệch: cảnh báo hạn mức ACT-03 chuyển sang T-TRD-01-04; kiểm lúc bàn giao ngoài 7 màn (NI-04) — LAB-1 tính cả hai |
| E-AUD-01 | 6 | 12 | E-AUD-01.1 | 34.4 | -65 % | Vì sao lệch: phần ghi audit nằm trong AC của 8 task chức năng (vd. T-LOT-01-02); LAB-1 tính trọn trong E-AUD-01.1, thêm ×1.3 tuân thủ |
| E-OPS-01 | 14 | 28 | E-OPS-01.1 | 22.4 | +25 % |  |
| P3.1 | 14 | 28 | P3.1 | 40.0 | -30 % |  |
| P6.4 | 7 | 14 | P6.3, P6.4 | 83.2 | -83 % | Vì sao lệch: LAB-1 gồm hạ tầng production; LAB-5 chỉ dev + staging + CI |
| **E-LOT** | **96** | **192** | | **282.4** | **-32 %** | |
| E-LOT-01 | 51 | 102 | E-LOT-01.1, E-LOT-01.2, E-OPS-02.1, E-OPS-02.2 | 156.8 | -35 % |  |
| E-LOT-02 | 8 | 16 | E-LOT-02.1 | 16.0 | +0 % |  |
| E-LOT-03 | 18 | 36 | E-LOT-03.1, E-LOT-03.2 | 58.4 | -38 % |  |
| E-LOT-04 | 12 | 24 | E-LOT-04.1 | 15.2 | +58 % | Vì sao lệch: thiết kế LAB-4 thêm hai vị từ khóa số lượng / đơn vị (SC-LOT-03 P10); LAB-1 tính như sửa CRUD |
| E-LOT-05 | 7 | 14 | E-LOT-05.1 | 36.0 | -61 % | Vì sao lệch: tự chuyển trạng thái lô (FIG-011) nằm ở T-LOT-03-01 (E-LOT-03); LAB-1 tính trong E-LOT-05 |
| **E-TRD** | **97** | **194** | | **201.6** | **-4 %** | |
| E-TRD-01 | 54 | 108 | E-TRD-01.1, E-TRD-01.2, E-TRD-01.3 | 102.4 | +5 % |  |
| E-TRD-02 | 9 | 18 | E-TRD-02.1 | 18.4 | -2 % |  |
| E-TRD-03 | 6 | 12 | E-TRD-03.1 | 28.8 | -58 % | Vì sao lệch: SC-TRD-03 dùng lại form và hàm tạo / xác nhận của E-TRD-01; LAB-1 tính trọn ghi + xác nhận trong E-TRD-03.1 |
| E-TRD-04 | 18 | 36 | E-TRD-04.1 | 17.6 | +105 % | Vì sao lệch: LAB-5 gồm khung trang SC-TRD-04 + bảng trade_events (D8, thiết kế LAB-4); LAB-1 chỉ có tra cứu, lịch sử sửa |
| E-COR-01 | 10 | 20 | E-COR-01.1 | 34.4 | -42 % | LAB-1 gồm cả danh sách và gửi lại (SC-COR-01/02); LAB-5 chỉ làm phần trên SC-TRD-04 |
| **Tổng** | **258** | **516** | | **745.6** | **-31 %** | |
<!-- /gen:hours-compare -->

**Đọc bảng.** LAB-5 thấp hơn LAB-1 khoảng 230 giờ (−31 %).
- Khoảng 151 giờ nằm ở 9 story có **phạm vi khác** (cột Ghi chú). Lớn nhất là P6.4: LAB-5 không làm hạ tầng production (−69 giờ). Phần còn lại là việc dời sang story khác hoặc nằm ngoài 7 màn.
- Khoảng 78 giờ còn lại (≈ −10 % LAB-1) tập trung ở E-LOT-01 (−55), E-LOT-03 (−22), P3.1 (−12). *Suy luận:* các task LAB-1 này nhân chồng hệ số bất định: ×1.2 chờ câu hỏi KH, ×1.2 tablet, ×1.5 logic phức tạp × 1.2 hiệu năng; riêng P3.1 có 0.6 MD thiết kế. SWP không mang hệ số nào. Hai trong ba mốc có ×1.2 nên k đã gồm một phần, phần nhân chồng thì không.
- Cả hai bên đều chưa cộng dự phòng (LAB-1 tính riêng ở các dòng B1–B4).
