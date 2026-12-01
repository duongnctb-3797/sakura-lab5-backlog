# SC-LOT-03 ロット詳細 · Chi tiết lô — Detail design

Màn hình, item, event: [screen-spec.md](screen-spec.md). Quy ước API chung (dạng lỗi, HTTP, chỗ hiện lỗi): [../_common.md §6](../_common.md). Câu của mã `MSG-…`: [../_messages.md](../_messages.md). Bảng dữ liệu: [data-model D-LOT](../../system/data-model.md). Quyền: [permissions-matrix PERM005–008](../../system/permissions-matrix.md). Quyết định nền: [ADR-0002](../../decisions/ADR-0002-business-rules-in-postgres-functions.md) (luật ở hàm DB), [ADR-0004](../../decisions/ADR-0004-lot-quantity-ledger-and-correction-deltas.md) (sổ số lượng), [ADR-0008](../../decisions/ADR-0008-append-only-audit-and-entity-histories.md) (audit chỉ ghi thêm, lịch sử thẩm định một dòng mỗi lần).

Mọi API ghi (API-3…5) đi qua `readJsonBody`: chỉ nhận JSON cùng origin, sai thì 403 `FORBIDDEN_ORIGIN` / 400 (_common §6.5). Mọi lần hàm DB từ chối đều ghi `audit_logs` `blocked` qua `app_reject` (ADR-0002).

## 1. API màn này gọi

### API-1 · `GET /api/lots/{id}` — đọc lô cho mọi vùng

| Mục | Nội dung |
|---|---|
| Role | 001, 002, 003, 004, 005 (`LOT_DETAIL_ROLES`) |
| Request | `id` = uuid trong URL |
| Response 200 | `{ ok: true, data: { lot, appraisals[], ledger[], documents[], trades[], inTrading, can } }` · **thiết kế thêm:** `unitLocked`, `dayLocked` |
| `lot` | `id, lot_code, business_date, status, item_id, other_item_name, shipper_name, initial_qty, available_qty, unit, received_at, received_by_name, item{code,name}, wholesaler{code,name}` |
| `appraisals[]` | `id, grade, note, recorded_at, recorded_by_name` — **mới → cũ** (màn đảo lại cho item 24) |
| `ledger[]` | `id, delta, reason, created_at, created_by_name, trade_id, trade{trade_code}, correction_id` — mới → cũ (màn đảo lại) |
| `documents[]` | `id, file_name, uploaded_at, uploaded_by_name` — theo thứ tự tải. **Thiết kế:** đọc từ `attachments` (`owner_type = lot_document`, `owner_id` = id lô; data-model D1): `id, file_name, mime, size, uploaded_at, uploaded_by_name` (tên của `uploaded_by`) — `id` dùng cho API-6 |
| `trades[]` | 003, 005: `id, trade_code, kind, status, qty, unit_price_jpy, amount_jpy, delivered_qty, buyer{code,name}`, xếp theo mã. **Role khác chỉ nhận `id, status`** (không lộ giá, tiền, người mua) |
| `inTrading` | `true` khi có ≥ 1 giao dịch `status ∉ (draft, cancelled)` (**không tính 下書き**, Suy luận — người dùng duyệt 2026-11-28 (#9)) — cùng định nghĩa với `app_lot_has_trade`. Dùng cho khóa **số lượng** (item 16) và lý do thẩm định (item 22, 25a). Prototype: tính cả 下書き |
| `unitLocked` (thiết kế) | `true` khi có ≥ 1 giao dịch `status ≠ cancelled` (**tính cả 下書き**) — cùng định nghĩa với `app_lot_has_live_or_draft_trade` (§2 bước 8). Dùng cho khóa **đơn vị** (item 12, 14). Người dùng duyệt 2026-11-28 |
| `dayLocked` (thiết kế) | `day_locks.locked` của `lot.business_date` (đọc bảng, như SC-TRD-04 API-1). `true` → màn hiện item 35, ẩn item 10, 20–23, 26 (review #23). Chỉ để ẩn nút; hàm DB vẫn kiểm `app_day_guard` |
| `can` | `edit` = 001 / 005 · `appraise` = 002 · `publish` = 003 và lô `previewed` · `sell` = 003, lô `public` và `available_qty > 0` · `openTrades` = 003 / 005 · `list` = 001 / 002 / 003 / 005. **Thiết kế:** `edit`, `appraise`, `publish` thêm điều kiện `¬dayLocked`. Chỉ để ẩn / hiện; hàm DB kiểm lại |
| **Thêm (thiết kế)** | `grades[]` = `{ code, name }` của hạng đang dùng, theo `sort_order` (bảng `appraisal_grades`, data-model D4) — chỉ trả khi `can.appraise` |
| Lỗi | 401 / 403 (_common §6.3) · `id` sai dạng → **thiết kế:** 404 như mã không có (prototype: 400) · không có → 404 `NOT_FOUND` `MSG-TRD02-20` · lỗi truy vấn → 500 `SERVER_ERROR` `MSG-C-306` |
| Code | `src/app/api/lots/[id]/route.ts:15-68`, `src/lib/lots/lot-queries.ts` |

### API-2 · `GET /api/lots/options` — lựa chọn mặt hàng cho form sửa

| Mục | Nội dung |
|---|---|
| Role | 001–005 (màn chỉ gọi khi `can.edit`) |
| Response 200 | `{ ok: true, data: { items: [{ id, code, name, unit, is_active, category{ id, name, is_active, sort_order } }], wholesalers: [...] } }` — `items` xếp theo mã; `wholesalers` không dùng ở màn này |
| Lọc ở màn | Hiện mặt hàng có `is_active` và nhóm `is_active`, **cộng** mặt hàng hiện tại của lô dù đã ngừng (`keepId`) |
| Lỗi | 401 / 403; lỗi truy vấn → 500 |
| Code | `src/app/api/lots/options/route.ts` |

### API-3 · `PATCH /api/lots/{id}` — sửa lô có lý do (item 18b)

| Mục | Nội dung |
|---|---|
| Role | 001, 005 |
| Request | `{ itemId: int \| null, otherName?: string, otherUnit?: "kg" \| "case", shipper: string, qty: number, reason: string }` — `itemId = null` nghĩa là その他 |
| Kiểm dạng ở API (`lotFields`, `str`) | `id` uuid · `itemId` null hoặc số nguyên 1…2,147,483,647 · `shipper` **phải gửi** (`""` = xóa), chuỗi ≤ 100 ký tự sau trim · `qty` số hữu hạn · `reason` chuỗi ≤ 500 sau trim · `otherName` > 50 ký tự hoặc `otherUnit` lạ → coi như không gửi (DB báo lỗi その他). Sai → 400 `INVALID_INPUT` `MSG-C-305` |
| Xử lý | Gọi `lot_update` |
| Response 200 | `{ ok: true, data: { id } }` |
| Code | `src/app/api/lots/[id]/route.ts:71-86`, `src/lib/lots/lot-input.ts` |

| Code | HTTP | Câu báo | Khi nào |
|---|---|---|---|
| FORBIDDEN | 403 | `MSG-C-303` (API `requireApiUser` chặn trước). `MSG-LOT03-22` chỉ hiện khi gọi thẳng hàm DB, bỏ qua API | Không phải 001 / 005 |
| INVALID_INPUT | 400 | `MSG-C-305` | Sai dạng (dòng trên) |
| REASON_REQUIRED | 422 | `MSG-LOT03-06` | Lý do trống |
| INVALID_INPUT | 422 | `MSG-LOT02-06` | Số lượng ≤ 0 hoặc ≥ 10,000,000,000 (sau làm tròn 2 số lẻ); chủ hàng > 100. **Thiết kế:** tách câu như SC-LOT-02 — số lượng `MSG-LOT02-26`, chủ hàng `MSG-C-103` (#7) |
| NOT_FOUND | 404 | `MSG-TRD02-20` | Mã lô không có |
| ITEM_INACTIVE | 422 | `MSG-LOT02-02` | Mặt hàng (hoặc nhóm) đã ngừng và không phải mặt hàng hiện tại |
| INVALID_INPUT | 422 | `MSG-LOT02-03` | その他 thiếu tên / tên > 50 / đơn vị lạ |
| DAY_LOCKED | 409 | `MSG-LOT03-23` | Ngày của lô đã khóa (BR-CLOSE-01) |
| QTY_LOCKED | 422 | `MSG-LOT03-24` | Lô có giao dịch 確定 / 更正 (không tính 下書き) mà đổi số lượng |
| UNIT_LOCKED | 422 | `MSG-LOT03-02` | Lô có giao dịch chưa hủy, **kể cả 下書き**, mà đổi đơn vị |
| QTY_EXCEEDS | 422 | `MSG-LOT03-04` | Số lượng mới < số đã bán (phòng thủ: lô có giao dịch đã bị chặn ở QTY_LOCKED) |

Mọi lỗi trên hiện **trong hộp thoại item 18** (_common §6.2).

### API-4 · `POST /api/lots/{id}/appraisal` — ghi / sửa thẩm định (item 25b)

| Mục | Nội dung |
|---|---|
| Role | 002 |
| Request | `{ grade: string, note?: string, reason?: string }` |
| Kiểm dạng ở API | `id` uuid · `grade` là chuỗi · `note`, `reason` chuỗi ≤ 500 sau trim (thiếu = `""`). Sai → 400 `MSG-C-305` |
| Xử lý | Gọi `lot_record_appraisal` |
| Response 200 | `{ ok: true, data: { id } }` (id dòng `appraisals` mới) |
| Code | `src/app/api/lots/[id]/appraisal/route.ts` |

| Code | HTTP | Câu báo | Khi nào |
|---|---|---|---|
| FORBIDDEN | 403 | `MSG-C-303` (API `requireApiUser` chặn trước). `MSG-LOT03-25` chỉ hiện khi gọi thẳng hàm DB, bỏ qua API | Không phải 002 |
| INVALID_INPUT | 400 | `MSG-C-305` | Sai dạng, ghi chú / lý do > 500 |
| INVALID_INPUT | 422 | `MSG-LOT03-09` | Hạng không có trong danh sách |
| NOT_FOUND | 404 | `MSG-TRD02-20` | |
| DAY_LOCKED | 409 | `MSG-LOT03-26` | Ngày của lô đã khóa |
| REASON_REQUIRED | 422 | `MSG-LOT03-13` | Lô có giao dịch mà lý do trống |

Hiện trong hộp thoại item 25.

### API-5 · `POST /api/lots/{id}/publish` — công khai (item 27a)

| Mục | Nội dung |
|---|---|
| Role | 003 |
| Request | `{}` (body JSON rỗng, chỉ để qua kiểm cùng origin) |
| Xử lý | Gọi `lot_publish` |
| Response 200 | `{ ok: true, data: { id } }` |
| Code | `src/app/api/lots/[id]/publish/route.ts` |

| Code | HTTP | Câu báo | Khi nào |
|---|---|---|---|
| FORBIDDEN | 403 | `MSG-C-303` (API `requireApiUser` chặn trước). `MSG-LOT03-27` chỉ hiện khi gọi thẳng hàm DB, bỏ qua API | Không phải 003 |
| INVALID_INPUT | 400 | `MSG-C-305` | `id` sai dạng |
| NOT_FOUND | 404 | `MSG-TRD02-20` | |
| INVALID_STATUS | 409 | `MSG-LOT03-28` | Lô không ở 下見済 (chưa thẩm định, hoặc người khác vừa công khai) |
| DAY_LOCKED | 409 | `MSG-LOT03-29` | Ngày của lô đã khóa |

Hiện trong hộp thoại item 27.

### API-6 · `GET /api/attachments/{id}` — mở / tải chứng từ (item 32) · API chung _common §7, **thiết kế, chưa có ở prototype**

| Mục | Nội dung |
|---|---|
| Role | Role mở được bản ghi gốc; với chứng từ lô: 001–005 |
| Xử lý | Đọc `attachments` (data-model D1), kiểm role theo `owner_type` (`lot_document` → role mở được SC-LOT-03; `correction_evidence` → 003, 005, 006), trả **302** tới URL tải có hạn ngắn của kho file. Chỉ đọc, không ghi audit (như xem ở SC-AUD-01, GĐ7-12) |
| Lỗi | 401 / 403 · 404 `MSG-LOT03-30` |
| Loại · nguồn | Suy luận (FT-OPS-01-02; D1). Chứng từ lô lưu online 7 năm: Giả định Q23 (TBL-ATTACH-01 p.48 và B.7 p.70 mâu thuẫn). API xem / tải dùng chung theo _common §7 (người dùng duyệt 2026-11-28 (#3)); câu 404 `MSG-LOT03-30` cần người đọc tiếng Nhật soát |

## 2. Xử lý phía server

Ba hàm đều `security definer`, chạy trong một transaction, kiểm **theo thứ tự**, dừng ở lỗi đầu tiên. `app_has_role` cho `super_admin` qua mọi kiểm (chỉ môi trường phát triển, data-model G7). `app_day_guard(ngày)` giữ khóa advisory dùng chung của ngày đó, nên không chạy chen với thao tác khóa sổ.

### `lot_update` (migration 0024 — bản cuối, thay 0022)

1. Role 001 hoặc 005 (`app_has_role('intake', 'settlement')`) → `FORBIDDEN`.
2. Lý do: bỏ khoảng trắng, không trống, ≤ 500 (`app_text_too_long`) → `REASON_REQUIRED`.
3. Số lượng: làm tròn 2 số lẻ, > 0, < 10,000,000,000 (`app_clean_qty`); chủ hàng ≤ 100 (trống → null) → `INVALID_INPUT`.
4. Khóa dòng lô (`FOR UPDATE`) → không có thì `NOT_FOUND`.
5. Đơn vị mới (`app_lot_unit`): mặt hàng đang dùng (mặt hàng + nhóm `is_active`) **hoặc** là mặt hàng hiện tại của lô; hoặc その他 có tên 1–50 ký tự và đơn vị `kg` / `case` → `ITEM_INACTIVE` / `INVALID_INPUT`.
6. Ngày nghiệp vụ **của lô** chưa khóa (`app_day_guard`) → `DAY_LOCKED`.
7. Lô có giao dịch (`app_lot_has_trade`: ≥ 1 giao dịch `∉ (draft, cancelled)`; prototype `≠ cancelled`, tính cả 下書き — đổi theo người dùng duyệt 2026-11-28 (#9)) mà số lượng đổi → `QTY_LOCKED`.
8. Lô có **bất kỳ giao dịch chưa hủy nào, kể cả 下書き** (vị từ **thứ hai**, hàm mới `app_lot_has_live_or_draft_trade`: ≥ 1 giao dịch `≠ cancelled` — chính là định nghĩa `app_lot_has_trade` của prototype), mà đơn vị đổi → `UNIT_LOCKED` (khác bước 7: nháp không khóa số lượng, nhưng khóa đơn vị vì nháp giữ số lượng / đơn giá theo đơn vị cũ và `confirm_trade` không kiểm đơn vị — người dùng duyệt 2026-11-28).
9. Số lượng mới < `initial_qty − available_qty` (đã bán) → `QTY_EXCEEDS`.
10. Ghi `lots`: mặt hàng, tên その他 (chỉ khi その他), chủ hàng, đơn vị, `initial_qty`, `available_qty += (mới − cũ)`, `updated_at`.
11. Số lượng đổi → thêm `lot_qty_ledger` (`delta = mới − cũ`, `reason = lot_edit`).
12. `audit_logs` `lot.update` ok, kèm lý do, **trước / sau** (`item_id, other_item_name, shipper_name, unit, initial_qty, available_qty`).

Không kiểm trạng thái lô; không gọi `app_recompute_lot_status` (chỉ đổi số lượng khi chưa có giao dịch, nên trạng thái không đổi).

### `lot_record_appraisal` (migration 0021)

1. Role 002 (`app_has_role('judge')`) → `FORBIDDEN`.
2. Hạng thuộc `app_appraisal_grades()`; ghi chú, lý do ≤ 500 → `INVALID_INPUT`. **Thiết kế:** hạng thuộc bảng `appraisal_grades` đang dùng (D4).
3. Khóa dòng lô → `NOT_FOUND`.
4. Ngày của lô chưa khóa → `DAY_LOCKED`.
5. Lô có giao dịch (`app_lot_has_trade`, không tính 下書き — #9) mà lý do trống → `REASON_REQUIRED`.
6. Đọc lần ghi trước; **thêm** một dòng `appraisals` (hạng, ghi chú, người ghi = người gọi, giờ = now). Không sửa / xóa dòng cũ (ADR-0008).
7. Lô đang `received` (受付) → `previewed` (下見済) (Giả định Q13 (1)).
8. `audit_logs` `lot.appraise` ok, lý do, trước `{grade, note}` (null nếu lần đầu) / sau.

Không kiểm trạng thái lô: thẩm định ghi / sửa được ở mọi trạng thái, kể cả sau khi bán (TBL-ROLE-01: "cập nhật kết quả sau khi lô đã vào giao dịch"). Lý do chỉ lưu trong audit, không có cột trong `appraisals`.

### `lot_publish` (migration 0021)

1. Role 003 (`app_has_role('trader')`) → `FORBIDDEN`.
2. Khóa dòng lô → `NOT_FOUND`.
3. Lô ở `previewed` → `INVALID_STATUS`.
4. Ngày của lô chưa khóa → `DAY_LOCKED`.
5. `lots.status = public`.
6. `audit_logs` `lot.publish` ok, trước / sau `{status}`.

### Dữ liệu đọc / ghi

| Bảng | API-1 | API-2 | `lot_update` | `lot_record_appraisal` | `lot_publish` |
|---|---|---|---|---|---|
| `lots` | đọc | — | khóa + ghi | khóa + ghi `status` | khóa + ghi `status` |
| `items`, `item_categories` | đọc (tên) | đọc | đọc | — | — |
| `parties` | đọc (卸売業者; người mua cho 003 / 005) | — | — | — | — |
| `appraisals` | đọc | — | — | đọc + ghi | — |
| `lot_qty_ledger` | đọc | — | ghi (khi đổi số lượng) | — | — |
| `lot_documents` (thiết kế: `attachments`) | đọc | — | — | — | — |
| `trades` | đọc | — | đọc (`app_lot_has_trade`, `app_lot_has_live_or_draft_trade`) | đọc (`app_lot_has_trade`) | — |
| `profiles` (`staff_names`) | đọc (tên người) | — | — | — | — |
| `day_locks` | đọc (thiết kế, `dayLocked`) | — | đọc | đọc | đọc |
| `audit_logs` | — | — | ghi | ghi | ghi |

Đọc qua RLS (`read_lots`, `read_trades`, `read_internal`): nhân viên nội bộ đọc được mọi lô; giới hạn theo role ở trên do API làm.

## 3. Sequence

### 3.1 Sửa lô có lý do (001 / 005)

```mermaid
sequenceDiagram
    participant U as 001 / 005 (SC-LOT-03)
    participant A as API-3 PATCH /api/lots/{id}
    participant F as lot_update
    participant D as Postgres
    U->>U: sửa item 11–16 · kiểm ở màn · item 17
    U->>U: hộp thoại item 18: thay đổi trước → sau + lý do
    U->>A: itemId / otherName / otherUnit, shipper, qty, reason
    A->>A: requireApiUser(intake, settlement) · cùng origin · kiểm dạng
    A->>F: rpc
    F->>F: role · lý do · số lượng, chủ hàng
    F->>D: khóa lots (FOR UPDATE)
    F->>F: mặt hàng / その他 · ngày khóa · có GD 確定/更正? (số lượng) · có GD chưa hủy kể cả nháp? (đơn vị) · ≥ số đã bán
    alt bị từ chối
        F->>D: audit blocked
        F-->>A: { ok: false, code, message }
        A-->>U: 4xx → lỗi trong hộp thoại item 18
    else hợp lệ
        F->>D: update lots · ledger lot_edit (nếu đổi số lượng) · audit ok (trước / sau, lý do)
        F-->>A: { ok: true }
        A-->>U: 200 → toast, tải lại API-1
    end
```

### 3.2 Sửa thẩm định sau khi lô đã vào giao dịch (002)

```mermaid
sequenceDiagram
    participant U as 002 (SC-LOT-03)
    participant A1 as API-1 GET /api/lots/{id}
    participant A as API-4 POST /api/lots/{id}/appraisal
    participant F as lot_record_appraisal
    participant D as Postgres
    U->>A1: mở màn
    A1-->>U: inTrading = true, appraisals[0] = 上
    U->>U: hiện item 22 · chọn 特上 · item 23
    U->>U: hộp thoại item 25, lý do bắt buộc (item 25a)
    U->>A: grade 特上, note, reason
    A->>F: rpc
    F->>D: khóa lots
    F->>F: hạng hợp lệ · ngày khóa · có giao dịch → cần lý do
    alt lý do trống (gọi thẳng API) / ngày đã khóa
        F->>D: audit blocked
        F-->>A: REASON_REQUIRED / DAY_LOCKED
        A-->>U: 422 / 409 → lỗi trong hộp thoại item 25
    else hợp lệ
        F->>D: insert appraisals (dòng mới) · audit ok (trước 上 / sau 特上, lý do)
        F-->>A: { ok: true }
        A-->>U: 200 → toast, tải lại: item 19 = 特上, item 24 thêm dòng
    end
```

Công khai (API-5) chỉ một bước, không vẽ.

## 4. Prototype khác thiết kế

Chỉ ghi chênh lệch riêng của màn này; chênh lệch chung (401, toast, 404, `MSG-C-308`, focus lỗi) ở _common §6.6 E1–E5.

| # | Thiết kế | Prototype LAB-2 | Loại · nguồn | Việc LAB-5 |
|---|---|---|---|---|
| P1 | Danh sách hạng (item 20) **do chợ cấu hình**: bảng `appraisal_grades`, API-1 trả `grades[]`, hàm DB kiểm theo bảng | Cố định 特上 / 上 / 中 / 並 ở **hai nơi**: `app_appraisal_grades()` (0021) và `APPRAISAL_GRADES` (`lot-constants.ts`) | **Lệch giả định Q19** (data-model G3, D4) | Thêm bảng + màn cấu hình (cụm dữ liệu nền); bỏ hằng số ở FE |
| P2 | Chứng từ (item 32) mở / tải được file thật (API-6, bảng `attachments`) | Chỉ lưu và hiện **tên file** (`lot_documents.file_name`), không mở được | Mock GĐ5-(5) (data-model G1, D1); FT-OPS-01-02 | Kho file + API-6 + link |
| P3 | Mất mạng: banner + khóa item 17, 23, 26 | Không phát hiện; gửi thì báo lỗi chung | E-LOT-02 AC-4, P-22, _common §7 | Phát hiện offline |
| P4 | Item 16 kiểm ở màn: tối đa 2 số lẻ, < 10,000,000,000, ≥ số đã bán; DB tách câu số lượng / chủ hàng (`MSG-LOT02-26`, `MSG-C-103`) | Màn chỉ kiểm > 0. Quá 2 số lẻ: server làm tròn ngầm. Quá lớn: câu DB nhắc cả 荷主 (khó hiểu) | Suy luận (_common §4); tách câu: người dùng duyệt 2026-11-28 (#7) | Thêm kiểm ở màn; tách `app_reject` trong `lot_update` (cùng việc SC-LOT-02 P6) |
| P5 | Đổi **chỉ đơn vị** của lô その他 (item 14) là một thay đổi: bật item 17, hộp thoại item 18 có dòng 「単位：kg → ケース」 | Không tính đổi đơn vị là thay đổi (`lot-info-panel.tsx` mảng `changes`): item 17 vẫn mờ, không lưu được; đổi cùng ô khác thì hộp thoại không liệt kê đơn vị | Lỗi prototype (phát hiện khi đọc code) | Thêm dòng đơn vị vào `changes` |
| P6 | API-1 lỗi truy vấn trả câu 500 chuẩn; `id` sai dạng → 404 `MSG-TRD02-20` | `queryFailed` trả 500 **không có** `message` → màn hiện `MSG-C-307` thay vì câu 500; `id` sai dạng → 400 `MSG-C-305` | _common §6.3 | Thêm `message` trong `queryFailed` (dùng chung các route lô); `id` sai → 404 |
| P7 | API-2 lỗi: khung đỏ + `MSG-C-308` trong item 10 | Lỗi bị bỏ qua, khối sửa (item 10) **biến mất** không báo | Suy luận (_common §6.3) | Hiện lỗi trong vùng A |
| P8 | Dòng 訂正承認 ở item 31 link tới yêu cầu đính chính (003, 005) | API có `correction_id` nhưng màn không dùng; chỉ hiện mã giao dịch | Trích FT-LOT-03-04, BR-LOT-02 (truy về yêu cầu đính chính) | Thêm link |
| P9 | Sau lỗi 409 trong hộp thoại, đóng thì tải lại lô | Không tải lại; nút trên màn giữ trạng thái cũ | Suy luận — người dùng duyệt 2026-11-28 (#10) | Gọi `reload` khi đóng sau lỗi 409 |
| P10 | **Hai vị từ**, không gộp: (a) số lượng (bước 7) và lý do thẩm định: `app_lot_has_trade` / `inTrading` = có giao dịch 確定 / 更正 (**bỏ** `draft`, `cancelled`); (b) đơn vị (bước 8): hàm mới `app_lot_has_live_or_draft_trade` / `unitLocked` = có giao dịch `≠ cancelled` (**gồm** `draft`). Câu `MSG-LOT03-03`, `-08`, `-10`, `-13`, `-24` nói 「確定済みの取引がある」; `MSG-LOT03-01`, `-02` nói 「取引（下書きを含む）がある」 | Một vị từ `app_lot_has_trade` (`≠ cancelled`, tính cả 下書き) cho cả QTY_LOCKED và UNIT_LOCKED (0024); item 16 và `QTY_LOCKED` vẫn bảo 「訂正申請で対応 / を利用してください」, trong khi đính chính chỉ áp cho giao dịch đã 確定 (nháp thì hủy ở SC-TRD-04) | Suy luận — người dùng duyệt 2026-11-28 (#9: số lượng, thẩm định; đơn vị tính cả nháp); đổi luật GĐ5-(2) | Thêm `app_lot_has_live_or_draft_trade` (giữ nguyên định nghĩa cũ) và dùng ở bước 8 **trước khi** đổi `app_lot_has_trade` sang bỏ `draft` — nếu chỉ sửa `app_lot_has_trade` thì mất khóa đơn vị; API-1 trả `unitLocked`; sửa câu báo; test lô chỉ có nháp (số lượng sửa được, đơn vị bị chặn) |
| P11 | API-1 trả `dayLocked`; ngày của lô đã khóa thì hiện item 35, ẩn sửa lô / thẩm định / công khai | Không trả; nút vẫn hiện, bấm rồi mới báo `DAY_LOCKED` trong hộp thoại | Suy luận — thống nhất với SC-TRD-04 API-1 (review #23) | Đọc `day_locks` trong API-1; thêm item 35, điều kiện `can` |

**Đã chốt** (phát sinh từ #9, người dùng duyệt 2026-11-28): đơn vị vẫn khóa khi lô có giao dịch chưa hủy, kể cả 下書き (bước 8); số lượng và thẩm định theo #9 (không tính nháp).

Câu hỏi KH ảnh hưởng màn này: Q07 (lô, đơn vị), Q13 (下見済 / 公開 do ai, lúc nào), Q16 (その他), Q19 (nội dung thẩm định, thang hạng), Q21 (chứng từ bắt buộc), Q22 (荷目, chủ hàng).
