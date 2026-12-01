# SC-TRD-04 取引詳細 · Chi tiết giao dịch — Detail design

Màn hình, item, event: [screen-spec.md](screen-spec.md). Quy ước API và hiển thị lỗi: [../_common.md §6](../_common.md). Câu của mã `MSG-…`: [../_messages.md](../_messages.md). Bảng dữ liệu: [data-model D-TRADE, D-SETTLE](../../system/data-model.md). Quyền: [permissions-matrix PERM009, PERM012, PERM013](../../system/permissions-matrix.md). Quyết định nền: [ADR-0002](../../decisions/ADR-0002-business-rules-in-postgres-functions.md) (luật ở hàm DB), [ADR-0004](../../decisions/ADR-0004-lot-quantity-ledger-and-correction-deltas.md) (sổ số lượng, đính chính sinh chênh lệch), [ADR-0005](../../decisions/ADR-0005-negotiated-and-auction-in-one-trade-table.md) (chung bảng với đấu giá), [ADR-0008](../../decisions/ADR-0008-append-only-audit-and-entity-histories.md) (audit + bảng lịch sử riêng).

Phần xác nhận (`confirm_trade`: thứ tự kiểm, câu báo, đồng thời) **đã viết ở** [SC-TRD-02 detail-design §2](../SC-TRD-02-negotiated-trade/detail-design.md#2-xử-lý-phía-server); ở đây chỉ ghi phần khác khi gọi từ SC-TRD-04.

## 1. API màn này gọi

| # | Method · URL | Role | Hàm DB | Dùng cho |
|---|---|---|---|---|
| API-1 | `GET /api/trades/{id}` | 003, 005 | — (đọc bảng) | Mở màn |
| API-2 | `GET /api/trades/options` | 003 | — | Vùng D. **Như SC-TRD-02 API-1** |
| API-3 | `PATCH /api/trades/{id}` | 003 | `update_trade_draft` | Item 42a |
| API-4 | `POST /api/trades/{id}/confirm` | 003 | `confirm_trade` | Item 40a |
| API-5 | `POST /api/trades/{id}/cancel` | 003 | `cancel_trade` | Item 41b |
| API-6 | `POST /api/corrections` | 003, 005 | `request_correction` | Item 43a |

Mọi API ghi (3–6): chỉ nhận JSON cùng origin (`readJsonBody`, chống CSRF); sai dạng → 400 `MSG-C-305`; không có role → 403 `MSG-C-303` (`requireApiUser`, chặn trước khi tới hàm DB, nên câu FORBIDDEN của hàm DB chỉ gặp khi gọi thẳng RPC); lỗi hệ thống → 500 (_common §6.5). Mọi lỗi của API-3…6 hiện **trong hộp thoại đang mở** (_common §6.2), không dùng toast.

### API-1 · `GET /api/trades/{id}` — giao dịch, lịch sử, quyền nút

| Mục | Nội dung |
|---|---|
| Request | `id` là uuid |
| Response 200 | `{ ok: true, data: { trade, adjustments, openCorrection, dayLocked, can } }` |
| `trade` | `id, trade_code, kind, status, qty, unit_price_jpy, amount_jpy, delivered_qty, business_date, auction_at, created_at, confirmed_at, cancelled_at, cancel_reason`, `created_by_name / confirmed_by_name / cancelled_by_name` (tên nhân viên), `lot { id, lot_code, status, unit, available_qty, other_item_name, item.name }`, `buyer { id, code, name, party_type, status }`, `effective { qty, unit_price_jpy, amount_jpy }` (view `trade_effective`) |
| `adjustments[]` | `id, delta_qty, delta_amount_jpy, new_unit_price_jpy, created_at` (`trade_adjustments`, xếp theo `id`). **Thêm (thiết kế):** `correction_id` cho link item 29 |
| `openCorrection` | `{ id, status }` của yêu cầu `pending` / `returned` mới nhất, hoặc `null` |
| `dayLocked` | `day_locks.locked` của `business_date` (đọc bảng, RLS `read_internal`; hàm `app_day_is_locked` đã thu quyền ở 0012 — sửa sau review phase 5) |
| `can` | `editDraft` = 003 ∧ `draft` ∧ ¬khóa · `confirm` = 003 ∧ `draft`/`pending` ∧ ¬khóa · `cancel` = 003 ∧ `draft`/`pending`/`confirmed` ∧ ¬khóa ∧ `delivered_qty = 0` · `requestCorrection` = (003 ∨ 005) ∧ `confirmed`. Chỉ để ẩn nút; hàm DB kiểm lại |
| **Thêm (thiết kế)** `history[]` | Dòng cho item 28, đã xếp cũ → mới: `{ action, actor_name, at, before_values?, after_values?, reason?, correction_id? }`. Nguồn: bảng **`trade_events`** của giao dịch (data-model D8; RLS `read_internal`: 003, 005 đọc được), xếp theo `at`. Suy luận — người dùng duyệt 2026-11-28 (#17) |
| Lỗi | 400 id sai dạng (thiết kế: trả 404 `MSG-TRD04-19` như mã không tồn tại — người dùng duyệt 2026-11-28 (#19)) · 401 / 403 · 404 `NOT_FOUND` `MSG-TRD04-19` · 500 `SERVER_ERROR` |
| Code | `src/app/api/trades/[id]/route.ts:15-70`, `src/lib/trades/trade-queries.ts` |

### API-3 · `PATCH /api/trades/{id}` — sửa nháp

| Mục | Nội dung |
|---|---|
| Request | `{ buyerId: uuid, qty: number, unitPrice: integer, auctionAt: ISO string \| null }` |
| Kiểm dạng ở API (`tradeFields`) | `id`, `buyerId` uuid · `qty` số hữu hạn · `unitPrice` số nguyên 0…2,147,483,647 · `auctionAt` null hoặc ngày giờ đọc được. Sai → 400 |
| Response 200 | `{ ok: true, data: { id } }` |
| Code | `src/app/api/trades/[id]/route.ts:73-86`, `src/lib/trades/trade-input.ts` |

| Code | HTTP | Câu báo | Khi nào |
|---|---|---|---|
| INVALID_INPUT | 422 | `MSG-TRD04-22` | Số lượng ≤ 0 hoặc ≥ 10^10 sau làm tròn 2 số lẻ; đơn giá < 0 |
| INVALID_INPUT | 422 | `MSG-TRD02-18` | Thành tiền ≥ 10^15 |
| NOT_FOUND | 404 | `MSG-TRD04-19` | Mã giao dịch không có |
| INVALID_STATUS | 409 | `MSG-TRD04-23` | Giao dịch không còn 下書き (vd. tab khác vừa xác nhận) |
| INVALID_INPUT | 422 | `MSG-TRD03-02` | Đấu giá: thiếu giờ hoặc sau hiện tại > 5 phút |
| INVALID_INPUT | 422 | `MSG-TRD03-03` | **Thiết kế** (#15): đấu giá, giờ trước 00:00 JST của ngày nghiệp vụ của nháp |
| DAY_LOCKED | 409 | `MSG-TRD04-24` | Ngày của nháp đã khóa |
| NOT_FOUND | 404 | `MSG-TRD02-21` | Người mua không có |
| BUYER_NOT_ALLOWED | 422 | `MSG-TRD02-23` | Người mua là ACT-01 |

### API-4 · `POST /api/trades/{id}/confirm` — xác nhận nháp có sẵn

| Mục | Nội dung |
|---|---|
| Request | `{}` (body JSON rỗng, bắt buộc để qua kiểm origin) |
| Response 200 | `{ ok: true, data: { id, trade_code }, warnings: [{ code: "LIMIT_EXCEEDED", message }] }` — `warnings` hiện thành item 8 (khung vàng) |
| **Khác SC-TRD-02 API-2** | Bị từ chối thì trả **HTTP 4xx** (`rpcResponse`), không phải 200 + `confirm.ok = false`; màn hiện câu báo trong item 40 |
| Code | `src/app/api/trades/[id]/confirm/route.ts` |

| Code | HTTP | Câu báo |
|---|---|---|
| NOT_FOUND | 404 | `MSG-TRD04-19` |
| INVALID_STATUS | 409 | `MSG-TRD04-25` |
| DAY_LOCKED | 409 | `MSG-TRD02-25` |
| LOT_NOT_PUBLIC | 422 | `MSG-TRD02-26` |
| PARTY_INVALID | 422 | `MSG-TRD02-27` |
| QTY_EXCEEDS | 422 | `MSG-TRD02-28` |

Khi nào từng lỗi xảy ra: SC-TRD-02 detail-design §1 (bảng "Lỗi khi xác nhận").

### API-5 · `POST /api/trades/{id}/cancel` — hủy

| Mục | Nội dung |
|---|---|
| Request | `{ reason: string }` |
| Kiểm dạng ở API | `id` uuid · `reason` là chuỗi, bỏ khoảng trắng hai đầu còn ≤ 500 ký tự (`str`). Sai → 400. Chuỗi rỗng **qua** API, bị hàm DB chặn |
| Response 200 | `{ ok: true, data: { id } }` |
| Code | `src/app/api/trades/[id]/cancel/route.ts` |

| Code | HTTP | Câu báo | Khi nào |
|---|---|---|---|
| INVALID_INPUT | 400 | `MSG-C-305` | Lý do > 500 ký tự (sau trim): API `str(reason)` trả `undefined` → `badRequest()`, **không** tới hàm DB |
| REASON_REQUIRED | 422 | `MSG-TRD04-17` | Lý do trống (hàm DB còn kiểm > 500 bằng `app_text_too_long`, nhưng qua API thì không tới được) |
| NOT_FOUND | 404 | `MSG-TRD04-19` | — |
| INVALID_STATUS | 409 | `MSG-TRD04-26` | Trạng thái 取消 / 更正 |
| DAY_LOCKED | 409 | `MSG-TRD04-27` | Ngày của giao dịch đã khóa |
| ALREADY_DELIVERED | 409 | `MSG-TRD04-28` | `delivered_qty > 0` |

### API-6 · `POST /api/corrections` — gửi yêu cầu đính chính

| Mục | Nội dung |
|---|---|
| Request | `{ tradeId: uuid, qty: number, unitPrice: integer, reason: string, evidenceName: string }` |
| Request (thiết kế) | Như trên, thay `evidenceName` bằng `evidence: { path, name, size, mime }` — màn tải file trước qua API chung `POST /api/attachments/upload-url` (_common §7, `purpose = correction_evidence`, đúng **1 file**); lỗi cỡ / loại → `MSG-LOT02-10`. Hàm ghi `attachments` với `owner_type = correction_evidence`, `owner_id` = id yêu cầu, `file_name`, `mime`, `size`, `uploaded_by`, `uploaded_at`, `retention_class = 7y` (data-model D1; 7 năm: Giả định Q23 — RFP TBL-ATTACH-01 p.48 và B.7 p.70 mâu thuẫn) |
| Kiểm dạng ở API (`correctionFields`) | `tradeId` uuid · `qty` số hữu hạn · `unitPrice` số nguyên 0…2,147,483,647 · `reason` chuỗi ≤ 500 · `evidenceName` chuỗi ≤ 200 (đều bỏ khoảng trắng hai đầu). Sai → 400 |
| Response 200 | `{ ok: true, data: { id } }` (id yêu cầu mới → màn chuyển SC-COR-02) |
| Code | `src/app/api/corrections/route.ts:49-62` (`POST`), `src/lib/corrections/correction-input.ts` |

| Code | HTTP | Câu báo | Khi nào |
|---|---|---|---|
| INVALID_INPUT | 400 | `MSG-C-305` | Lý do > 500 hoặc tên file > 200 (sau trim): `correctionFields` trả `null` → `badRequest()`, không tới hàm DB |
| REASON_REQUIRED | 422 | `MSG-TRD04-09` | Lý do trống (nhánh > 500 của hàm DB chỉ gặp khi gọi thẳng RPC) |
| EVIDENCE_REQUIRED | 422 | `MSG-TRD04-11` | Tên file trống (> 200 đã bị API chặn bằng 400) |
| INVALID_INPUT | 422 | `MSG-TRD04-29` | Số lượng ≤ 0 / ≥ 10^10; đơn giá < 0 |
| INVALID_INPUT | 422 | `MSG-TRD02-18` | Thành tiền ≥ 10^15 |
| BELOW_DELIVERED | 422 | `MSG-TRD04-06` | Số mới < đã giao |
| NOT_FOUND | 404 | `MSG-TRD04-19` | — |
| INVALID_STATUS | 409 | `MSG-TRD04-30` | Giao dịch đang 更正 |
| INVALID_STATUS | 409 | `MSG-TRD04-31` | Trạng thái khác 確定 |
| NO_CHANGE | 422 | `MSG-TRD04-32` | Số lượng và đơn giá mới = giá trị hiệu lực |

## 2. Xử lý phía server

Mỗi hàm: `security definer`, kiểm role lần nữa (`app_has_role`), bị từ chối ở bước nào thì `app_reject` ghi `audit_logs` kết quả `blocked` + lý do và trả `{ ok: false, code, message }` (ADR-0002, ADR-0008). Kiểm theo thứ tự, dừng ở lỗi đầu tiên.

### API-1 (đọc, không có hàm)

Bốn truy vấn song song: `trades` (+ `lots`, `parties`) · `trade_adjustments` · `trade_effective` · `corrections` đang mở; **thiết kế** thêm `trade_events` (item 28); rồi tên nhân viên (RPC `staff_names`) và `day_locks`. Mọi bảng đọc qua RLS của người gọi: 003, 005 là nội bộ (`app_is_internal`). **`audit_logs` chỉ 011, 009 đọc được** (`read_audit`, 0006) → không dùng làm nguồn cho item 28; item 28 đọc `trade_events` (ADR-0008: màn đọc bảng lịch sử riêng).

### Ghi lịch sử `trade_events` (thiết kế — Suy luận — người dùng duyệt 2026-11-28 (#17))

Mọi hàm ghi giao dịch thêm **một dòng** `trade_events` trong cùng transaction, chỉ ghi thêm (ADR-0008): `create_trade_draft` → `create` · `update_trade_draft` → `edit_draft` (trước / sau 4 trường) · `confirm_trade` → `confirm` · `cancel_trade` → `cancel` (lý do) · `request_correction` → `correction_request` (trước = giá trị hiệu lực, sau = đề xuất, lý do, `correction_id`) · gửi lại ở SC-COR-02 (`resubmit_correction`) → `correction_resubmit` (như trên) · `decide_correction` → `correction_return` / `correction_approve` / `correction_reject` theo kết quả (lời nhắn, `correction_id`; approve thêm trước / sau = giá trị hiệu lực cũ / mới). 5 giá trị đính chính khớp `correction_events.action` (`request · resubmit · return · approve · reject`, 0025) để hai bảng đối chiếu được. Bị từ chối (`app_reject`) thì không ghi.

### `update_trade_draft` (migration 0023, thay bản 0022)

1. Role 003 → `FORBIDDEN` `MSG-TRD04-33`.
2. Số lượng qua `app_clean_qty` (làm tròn 2 số lẻ; ≤ 0 hoặc ≥ 10^10 → null); đơn giá không null, ≥ 0 → `INVALID_INPUT`.
3. Thành tiền < 10^15 (`app_amount_too_large`).
4. Khóa dòng giao dịch (`FOR UPDATE`); không có → `NOT_FOUND`.
5. Trạng thái phải `draft` → `INVALID_STATUS`.
6. Giờ đấu giá hợp lệ theo loại (`app_auction_time_ok`: thỏa thuận bỏ qua; đấu giá phải có và ≤ hiện tại + 5 phút; **thiết kế** (#15): ≥ 00:00 JST của ngày nghiệp vụ của nháp → `MSG-TRD03-03`).
7. Ngày của nháp chưa khóa (`app_day_guard`: khóa advisory dùng chung với `lock_day`).
8. Người mua tồn tại, không phải 卸売業者.
9. Ghi `trades`: `buyer_party_id, qty, unit_price_jpy, auction_at` (thỏa thuận: `auction_at = null`). **Không** đổi lô, ngày nghiệp vụ; không đụng số lượng lô (nháp chưa trừ).
10. `audit_logs` `trade.update_draft` ok, trước / sau 4 trường · **thiết kế:** `trade_events` `edit_draft` (trước / sau).

**Không kiểm ở bước sửa** (để lúc xác nhận): hiệu lực người mua, lô còn 公開, số lượng ≤ khả dụng (FR-PARTY-02: kiểm lúc xác nhận).

### `confirm_trade` (migration 0007)

Như SC-TRD-02 §2. Gọi từ đây với nháp có sẵn; bước 3 kiểm cả ngày của nháp **và** hôm nay. Màn chỉ ẩn nút theo ngày của nháp (`can.confirm`), nên nháp của ngày trước mà hôm nay đã khóa vẫn thấy nút và bị DB từ chối `DAY_LOCKED`.

### `cancel_trade` (migration 0007) — một transaction

1. Role 003 → `FORBIDDEN` `MSG-TRD04-34`.
2. Lý do không trống, ≤ 500 ký tự (`app_text_too_long`) → `REASON_REQUIRED`.
3. Khóa dòng giao dịch; không có → `NOT_FOUND`.
4. Trạng thái ∈ `draft`, `pending`, `confirmed` → ngoài ra `INVALID_STATUS` (更正 không hủy được: phải chờ duyệt / từ chối).
5. Ngày của giao dịch chưa khóa (`app_day_guard`) → `DAY_LOCKED` (ngày đã khóa: dùng đính chính, BR-CLOSE-01).
6. `delivered_qty = 0` → `ALREADY_DELIVERED`.
7. Ghi `trades`: `status = cancelled`, `cancelled_by`, `cancelled_at`, `cancel_reason = trim(lý do)`.
8. Nếu trước đó là **確定**: đọc `effective_qty` (gốc + chênh lệch đã duyệt, **không** phải `qty` gốc) · khóa dòng lô · `lots.available_qty += effective_qty` · `lot_qty_ledger` (+effective_qty, reason `cancel`, trỏ giao dịch) · `app_recompute_lot_status` (lô đang 確定 vì bán hết → về 公開). Nháp: không đụng lô.
9. `audit_logs` `trade.cancel` ok, lý do + bản trước · **thiết kế:** `trade_events` `cancel` (lý do).

### `request_correction` (migration 0025; kiểm đầu vào ở `app_correction_input_error` bản 0030)

1. Role 003 hoặc 005 → `FORBIDDEN` `MSG-TRD04-35`.
2. Kiểm đầu vào (`app_correction_input_error`): lý do không trống, ≤ 500 → `REASON_REQUIRED` · tên file không trống, ≤ 500 → `EVIDENCE_REQUIRED` · số lượng qua `app_clean_qty`, đơn giá ≥ 0 → `INVALID_INPUT` · thành tiền < 10^15 → `INVALID_INPUT` · số mới ≥ `delivered_qty` → `BELOW_DELIVERED`.
3. Khóa dòng giao dịch; đọc `trade_effective`; không có → `NOT_FOUND`.
4. Trạng thái phải `confirmed` → `INVALID_STATUS` (更正 và trạng thái khác có câu riêng).
5. Số lượng và đơn giá mới khác giá trị hiệu lực → `NO_CHANGE`.
6. **Không** kiểm ngày khóa: đính chính là đường có kiểm soát sau khi khóa (FR-SETTLE-02, E-COR-01 AC-5). **Không** kiểm số khả dụng của lô — để lúc duyệt (`decide_correction`, `QTY_NEGATIVE`, P-32).
7. Ghi `corrections` (lý do, tên file, `before_values` = giá trị hiệu lực, `proposed_values`, người gửi) · `trades.status = correcting` (số liệu giao dịch **không đổi**, FR-CORR-01) · `correction_events` `request` (lý do, giá trị đề xuất).
8. `audit_logs` `correction.request` ok, lý do + bản ghi yêu cầu · **thiết kế:** `trade_events` `correction_request` (trước / sau, lý do, `correction_id`).

### Dữ liệu đọc / ghi

| Bảng / view | API-1 | Sửa nháp | Xác nhận | Hủy | Đính chính |
|---|---|---|---|---|---|
| `trades` | đọc | khóa + ghi | khóa + ghi | khóa + ghi | khóa + ghi `status` |
| `trade_effective` | đọc | — | đọc (hạn mức) | đọc | đọc |
| `trade_adjustments` | đọc | — | — | — | — |
| `corrections` | đọc | — | — | — | ghi |
| `correction_events` | — | — | — | — | ghi |
| `trade_events` (thiết kế, D8) | đọc (item 28) | ghi | ghi | ghi | ghi |
| `lots` | đọc | — | khóa + ghi | khóa + ghi (khi 確定) | — |
| `lot_qty_ledger` | — | — | ghi (−) | ghi (+, khi 確定) | — |
| `parties` | đọc | đọc | đọc | — | — |
| `day_locks` | đọc | đọc (advisory) | đọc (advisory) | đọc (advisory) | — |
| `audit_logs` | — | ghi | ghi | ghi | ghi |

## 3. Sequence

### Hủy giao dịch đã xác nhận (trả số lượng về lô)

```mermaid
sequenceDiagram
    participant U as 003 (SC-TRD-04)
    participant A as API-5 POST /api/trades/{id}/cancel
    participant F as cancel_trade
    participant D as Postgres
    U->>U: item 5 → hộp thoại 41, nhập lý do (≤ 500)
    U->>A: { reason }
    A->>A: requireApiUser(trader) · readJsonBody · str(reason, 500)
    A->>F: rpc(p_trade_id, p_reason)
    F->>F: role · lý do
    F->>D: khóa trades (FOR UPDATE)
    F->>F: trạng thái · ngày khóa (advisory) · delivered_qty = 0
    alt bị từ chối
        F->>D: audit blocked
        F-->>A: { ok: false, code, message }
        A-->>U: 409 / 422 → câu báo trong hộp thoại 41
    else hợp lệ
        F->>D: trades → cancelled + người, giờ, lý do
        F->>D: đọc trade_effective.effective_qty
        F->>D: khóa lots · available_qty += effective_qty
        F->>D: lot_qty_ledger (+qty, cancel) · app_recompute_lot_status
        F->>D: trade_events cancel · audit trade.cancel ok
        F-->>A: { ok: true }
        A-->>U: 200 → toast, tải lại API-1 (取消, 履歴 có dòng 取消)
    end
```

### Gửi yêu cầu đính chính

```mermaid
sequenceDiagram
    participant U as 003 / 005 (SC-TRD-04)
    participant A as API-6 POST /api/corrections
    participant F as request_correction
    participant D as Postgres
    U->>U: khối F: số lượng, đơn giá, lý do, file → kiểm ở màn → hộp thoại 43 (trước → sau)
    U->>A: { tradeId, qty, unitPrice, reason, evidenceName }
    A->>A: requireApiUser(trader, settlement) · correctionFields
    A->>F: rpc
    F->>F: role · app_correction_input_error (lý do, file, số, thành tiền, ≥ đã giao)
    F->>D: khóa trades · đọc trade_effective
    F->>F: trạng thái = 確定 · có thay đổi
    alt bị từ chối
        F->>D: audit blocked
        F-->>A: { ok: false, code, message }
        A-->>U: 4xx → câu báo trong hộp thoại 43
    else hợp lệ
        F->>D: corrections (trước = hiệu lực, đề xuất) · trades.status = 更正
        F->>D: correction_events request · trade_events correction_request · audit correction.request
        F-->>A: { ok: true, id }
        A-->>U: 200 → toast → SC-COR-02 (yêu cầu mới)
    end
    Note over U,D: 006 duyệt ở SC-COR-02 (decide_correction): sinh trade_adjustments + ledger, trạng thái về 確定 — ngoài màn này
```

## 4. Prototype khác thiết kế

| # | Thiết kế | Prototype LAB-2 | Loại · nguồn | Việc LAB-5 |
|---|---|---|---|---|
| P1 | Item 28 đọc `trade_events` (D8): có các bước đính chính (申請 / 差戻し / 再申請 / 承認 / 却下) với trước → sau và lý do, link SC-COR-02; item 29 có cột 申請 | 履歴 chỉ có 登録 / 確定 / 取消; bảng chênh lệch không có lý do, không có giá trị trước, không link yêu cầu (`trade-history.tsx`) | Trích FR-SERI-03 p.40 (trước / sau + lý do), FR-CORR-02 (delta truy về yêu cầu), FT-TRD-04-02; người dùng duyệt 2026-11-28 (#17, #19) | Migration `trade_events` + ghi ở 7 hàm (`create_trade_draft`, `update_trade_draft`, `confirm_trade`, `cancel_trade`, `request_correction`, `resubmit_correction`, `decide_correction` — hai hàm cuối thuộc SC-COR-02); API-1 trả `history[]`, `adjustments[].correction_id`; sửa `trade-history.tsx` |
| P2 | Dòng 下書き修正 trong item 28, trước → sau | Lần sửa nháp chỉ có trong `audit_logs` — 011, 009 đọc được, 003 / 005 không | Suy luận (screen-list: "lịch sử sửa (trước / sau, lý do)"; ADR-0008: màn đọc bảng lịch sử riêng) — người dùng duyệt 2026-11-28 (#17): dùng bảng `trade_events` | Như P1 |
| P3 | Item 20 訂正反映後 hiện giá trị hiệu lực khi có đính chính đã duyệt | Chỉ hiện giá trị gốc; giá trị hiệu lực chỉ thấy ở khối 訂正申請 | Suy luận (FR-CORR-02, ADR-0004) — người dùng duyệt 2026-11-28 (#19) | Thêm dòng |
| P4 | Hộp thoại hủy (item 41) báo **số hiệu lực** sẽ trả về lô | Báo `trade.qty` gốc (`trade-detail.tsx:104`) trong khi `cancel_trade` trả `effective_qty` (0007:176) → sai khi đã có đính chính duyệt | Suy luận (khớp DB) — người dùng duyệt 2026-11-28 (#19) | Dùng `trade.effective.qty` |
| P5 | Cảnh báo sau xác nhận ở màn này → khung vàng item 8, không toast | Toast vàng 10 giây (`trade-detail.tsx:37`) | _common §6.6 E2 | Như E2 |
| P6 | Khung đỏ item 7 mất sau khi lưu nháp / xác nhận / hủy thành công | Mất khi xác nhận / hủy; lưu nháp xong vẫn còn | _common §6.1 (B mất khi thao tác lại) | Gọi `clearFlash` sau lưu nháp |
| P7 | Form sửa nháp kiểm đủ giới hạn item 22–25 (2 số lẻ, < 10^10, ≤ số còn lại, đơn giá ≤ 2,147,483,647, thành tiền < 10^15, giờ đấu giá không ở tương lai) khi rời ô | Chỉ kiểm > 0, số nguyên ≥ 0, giờ có nhập; đơn giá quá lớn → API 400 `MSG-C-305` | _common §4; như SC-TRD-02 P6 | Sửa `trade-entry-form.tsx` (dùng chung SC-TRD-02 / 03) |
| P8 | Khối đính chính kiểm ở màn: 2 số lẻ, < 10^10, ≥ đã giao, thành tiền < 10^15; đơn giá vượt max dùng câu `MSG-TRD02-05` | Chỉ kiểm > 0, đơn giá, "không đổi", lý do, file | _common §4 | Sửa `correction-form.tsx` (dùng chung SC-COR-02) |
| P9 | Item 26 và hộp thoại 42 hiện **ngày nghiệp vụ của nháp** | Hiện ngày hôm nay + 「（本日）」 — sai với nháp của ngày trước | Suy luận — người dùng duyệt 2026-11-28 (#19) | Truyền `business_date` vào form khi sửa nháp |
| P10 | Item 37 tải file thật theo _common §7 (1 file, ≤ 10MB, JPEG / PNG / HEIC / PDF, nút 削除; data-model D1, TBL-ATTACH-01) | Chỉ lưu tên file | GĐ6-(4), GĐ6-(7); _common §7 (người dùng duyệt 2026-11-28 (#2–#4)) | Theo D1; API-6 nhận `evidence` |
| P11 | Lỗi tải → khung đỏ + `MSG-C-308`; 500 hiện câu §6.3 | Chỉ hiện câu lỗi; API-1 lỗi truy vấn trả 500 **không có** `message` → màn hiện `MSG-C-307` | _common §6.3, E4 | `queryFailed` trả câu 500 chuẩn |
| P12 | Mã sai dạng → như không tồn tại (`MSG-TRD04-19`) | 400 `MSG-C-305` | Suy luận — người dùng duyệt 2026-11-28 (#19) | Trả 404 |
| P13 | Mất mạng: banner + khóa item 4, 5, 27, 38 | Lỗi chung khi gửi | _common §7, ADR-0006 | Phát hiện offline |
| P14 | Item 6 về SC-TRD-01 giữ bộ lọc | Bộ lọc SC-TRD-01 nằm trong state, về là mất | _common §3 | Giữ bộ lọc trên URL (việc của SC-TRD-01) |
| P15 | screen-list ghi "nút gửi đính chính (hộp thoại: lý do, bằng chứng)" | Khối trong trang + hộp thoại xác nhận | Quyết định GĐ6-(5), R8 | Sửa câu trong `02_requirements/screen-list.md` |
| P16 | Item 10 với nháp ở ngày đã khóa dùng câu riêng `MSG-TRD04-36`; nháp còn sót do SC-STL xử lý | Mọi trạng thái dùng `MSG-TRD04-01` (「変更は訂正申請で行います」 — sai với nháp, nháp không đính chính được) | Suy luận — người dùng duyệt 2026-11-28 (#18) | Chọn câu theo trạng thái |
| P17 | Item 25: giờ đấu giá không trước 00:00 JST của ngày nghiệp vụ của nháp | Nhận mọi giờ trong quá khứ | Giả định — người dùng duyệt 2026-11-28 (#15); khung giờ RFP chưa thống nhất (SC-TRD-03 A2) | Cùng việc SC-TRD-03 A2 |
| P18 | Item 2 và mọi chỗ hiện trạng thái: nhãn theo FIG-012 p.39 — **確認待ち** (`pending`), **更正** (`correcting`); câu `MSG-TRD04-18` dùng 「更正」. 訂正申請 giữ cho chính yêu cầu đính chính (FR-CORR) | Prototype hiện **確定待ち / 訂正中** (`src/lib/status/status-display.ts:19, 22`; comment 0003:4; câu `MSG-TRD04-18` 「訂正中」 ở `trade-correction-block.tsx:45`) | Trích FIG-012 p.39 — người dùng duyệt 2026-11-28 (quyết định A); data-model G12 | Đổi nhãn hiển thị + câu; enum không đổi |

## 5. Câu hỏi cho người dùng (đề xuất Suy luận chờ duyệt)

Không còn câu mở. U1–U4 đã được người dùng duyệt 2026-11-28: U1 → bảng `trade_events` (#17, item 28, P1, P2) · U2 → câu `MSG-TRD04-36`, nháp còn sót xử lý ở SC-STL (#18, item 10, P16) · U3 → giới hạn file chung _common §7 (item 37, P10) · U4 → item 20, dòng đính chính trong item 28, cột 申請 item 29, P4, P9, P12 (#19).

Câu hỏi KH ảnh hưởng màn này: Q11 (1) (ai xác nhận), Q11 (2) (hủy giao dịch đã 確定 — FIG-012 không có mũi tên 確定 → 取消), Q11 (3) / P-01 (người gửi ≠ người duyệt đính chính), Q10 (hạn mức), P-32 (đính chính đổi số lượng lô).
