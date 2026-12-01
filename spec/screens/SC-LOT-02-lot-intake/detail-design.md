# SC-LOT-02 ロット受付登録 · Nhập lô — Detail design

Màn hình, item, event: [screen-spec.md](screen-spec.md). Quy ước API chung (dạng lỗi, HTTP, chỗ hiện lỗi): [../_common.md §6](../_common.md). Câu của mã `MSG-…`: [../_messages.md](../_messages.md). Bảng dữ liệu: [data-model D-LOT, D1, D2](../../system/data-model.md). Quyết định nền: [ADR-0002](../../decisions/ADR-0002-business-rules-in-postgres-functions.md) (luật ở hàm DB), [ADR-0004](../../decisions/ADR-0004-lot-quantity-ledger-and-correction-deltas.md) (sổ số lượng), [ADR-0006](../../decisions/ADR-0006-offline-intake-and-delivery-on-tablet.md) (mất mạng), [architecture §3.3](../../system/architecture.md).

API-4, API-5 (đồng bộ lô nhập lúc mất mạng) cũng được SC-LOT-01 gọi (nút 再送信, 破棄).

## 1. API màn này gọi

### API-1 · `GET /api/lots/options` — lựa chọn mặt hàng và đơn vị bán buôn

| Mục | Nội dung |
|---|---|
| Role | 001, 002, 003, 004, 005 (cũng dùng cho bộ lọc SC-LOT-01 và form sửa SC-LOT-03) |
| Request | Không tham số |
| Response 200 | `{ ok: true, data: { items: [...], wholesalers: [...] } }` |
| `items[]` | `id, code, name, unit, is_active, category { id, name, is_active, sort_order }` — **mọi** mặt hàng, kể cả ngừng dùng (màn tự lọc: item 2, 3 chỉ hiện cái đang dùng), xếp theo `code` |
| `wholesalers[]` | `id, code, name` — chỉ `party_type = wholesaler`, `status = active`, hôm nay (JST) trong `valid_from…valid_to`, xếp theo `code` |
| Lỗi | 401 / 403 (_common §6.5); lỗi truy vấn → 500 `SERVER_ERROR`. Màn hiện theo _common §6.3 (lỗi tải) |
| Thiết kế thêm | Màn lưu response vào IndexedDB (`options_cache`, kèm giờ tải) để dùng khi mất mạng (ADR-0006) |
| Code | `src/app/api/lots/options/route.ts` |

### API-2 · `POST /api/lots` — nhập lô khi có mạng

| Mục | Nội dung |
|---|---|
| Role | 001 (`requireApiUser(["intake"])`) |
| Request (prototype) | `{ wholesalerId: uuid, itemId: int \| null, otherName?: string, otherUnit?: "kg" \| "case", shipper: string, qty: number, documents: string[] }` — `documents` = tên file |
| Request (thiết kế) | Như trên, thêm **`id: uuid`** (form sinh khi mở, _common §5 — chống tạo trùng) và `documents: [{ path, name, size, mime }]` — `path` lấy từ API-3 sau khi đã tải file lên kho. Cùng `id` này dùng làm `clientId` nếu bản ghi phải lưu trên máy (mất mạng giữa chừng, §3.2) |
| Kiểm dạng ở API | `wholesalerId` uuid · `itemId` null hoặc số nguyên 1…2,147,483,647 · `shipper` là chuỗi (bắt buộc gửi, `""` = không có), sau khi cắt khoảng trắng ≤ 100 · `qty` số hữu hạn · `documents` mảng ≤ 10 phần tử, mỗi tên là chuỗi ≤ 200. `otherName` > 50 **không** bị 400 mà thành null → DB trả lỗi その他. Sai → 400 `INVALID_INPUT` `MSG-C-305` |
| Xử lý | Gọi `lot_create` (§2.1) |
| Response 200 | `{ ok: true, data: { id, lot_code } }` · **thiết kế:** thêm `already: boolean` — `true` khi lô cùng `id` của chính người gọi đã có (gửi lại sau khi mất phản hồi / bấm đúp): trả lô cũ, không tạo thêm; màn xử lý như tạo thành công |
| Code | `src/app/api/lots/route.ts:39-53`, `src/lib/lots/lot-input.ts` |

**Lỗi** (không tạo gì; màn hiện **trong hộp thoại item 13**, _common §6.2):

| Code | HTTP | Câu báo | Khi nào |
|---|---|---|---|
| FORBIDDEN | 403 | `MSG-C-303` (API `requireApiUser` chặn trước). `MSG-LOT02-22` chỉ hiện khi gọi thẳng hàm DB, bỏ qua API | Không phải 001 |
| INVALID_INPUT | 400 | `MSG-C-305` | Sai dạng (dòng "Kiểm dạng ở API") |
| DOCUMENT_REQUIRED | 422 | `MSG-LOT02-08` | Không có chứng từ nào (tên rỗng bị bỏ) |
| INVALID_INPUT | 422 | `MSG-LOT02-09` | > 10 file hoặc tên > 200 (API đã chặn trước → thực tế không tới) |
| INVALID_INPUT | 422 | `MSG-LOT02-06` | Số lượng sau làm tròn 2 số lẻ ≤ 0 hoặc ≥ 10,000,000,000; hoặc chủ hàng > 100 (API đã chặn) |
| INVALID_INPUT | 422 | `MSG-LOT02-01` | `wholesalerId` không phải bên ACT-01 |
| ITEM_INACTIVE | 422 | `MSG-LOT02-02` | Mặt hàng hoặc nhóm của nó bị 009 ngừng dùng trong lúc đang nhập, hoặc không tồn tại |
| INVALID_INPUT | 422 | `MSG-LOT02-03` | その他 mà tên trống / > 50, hoặc đơn vị không phải kg / case |
| DAY_LOCKED | 409 | `MSG-LOT02-23` | Hôm nay đã khóa sổ |
| DUPLICATE | 409 | `MSG-LOT02-24` | Hai người lấy cùng số chạy (hiếm) |
| DUPLICATE | 409 | `MSG-C-501` | **Thiết kế** (quyết định B): `id` đã là lô của **người khác** |
| SERVER_ERROR | 500 | `MSG-C-306` | Lỗi hệ thống |

**Thiết kế thêm** (§4 P5, P6 — Suy luận — người dùng duyệt 2026-11-28 (#7)): `WHOLESALER_INVALID` 422 `MSG-LOT02-25` khi bên ACT-01 hết hiệu lực ở ngày nghiệp vụ của lô; tách câu số lượng / chủ hàng: `INVALID_INPUT` `MSG-LOT02-26` (số lượng) và `MSG-C-103` (項目 = 荷主, N = 100) thay cho `MSG-LOT02-06`; `DOCUMENT_NOT_UPLOADED` 422 `MSG-LOT02-27` khi `path` không có trong kho. Câu mới cần người đọc tiếng Nhật soát.

### API-3 · `POST /api/attachments/upload-url` — xin URL tải file lên kho (API chung, _common §7; thiết kế, prototype không có)

Cách tải (thẳng lên Storage, không qua API route), cỡ ≤ 10MB, loại JPEG / PNG / HEIC / PDF, tên ≤ 200: theo [_common §7](../_common.md) (người dùng duyệt 2026-11-28 (#2, #3)). Chỉ ghi phần riêng của màn này:

| Mục | Nội dung |
|---|---|
| Role | 001 khi `purpose = lot_document` |
| Request | `{ purpose: "lot_document", files: [{ name, size, mime }] }` |
| Kiểm riêng | **1–10 file** (số file tối đa của màn này). Sai số file / tên → 422 `INVALID_INPUT` `MSG-LOT02-09`; sai cỡ / loại → `MSG-LOT02-10` |
| Nơi lưu | Bucket riêng tư `lot-documents`, đường dẫn `pending/{user_id}/{uuid}`; link tải lên hiệu lực 15 phút. Response `{ ok: true, data: { uploads: [{ path, signedUrl }] } }` → màn `PUT` file thẳng lên kho |
| Dọn rác | File trong `pending/` quá 24 giờ mà không gắn vào bản ghi nào → job xóa |

### API-4 · `POST /api/lots/sync` — gửi một lô nhập lúc mất mạng (thiết kế, prototype không có)

| Mục | Nội dung |
|---|---|
| Role | 001; chỉ gửi bản ghi **do chính người đó** ghi trên máy |
| Request | `{ clientId: uuid, tempCode: string, recordedAt: ISO 8601, wholesalerId, itemId, otherName?, otherUnit?, shipper, qty, documents: [{ path, name, size, mime }] }`. `clientId` = UUID form sinh **khi mở form** (cùng giá trị `id` của API-2), dùng làm **khóa idempotent** và làm luôn `lots.id` (data-model D2, D9 — không có cột `client_id`); file đã tải bằng API-3 trước |
| Kiểm dạng ở API | Như API-2 + `clientId` uuid · `tempCode` khớp `^TMP-\d{6}-[A-Z0-9]{4}-\d{3}$` · `recordedAt` là thời điểm hợp lệ. Sai → 400 `MSG-C-305` |
| Xử lý | Gọi `lot_create_offline` (§2.2) |
| Response 200 | `{ ok: true, data: { id, lot_code, already: boolean } }` — `already = true` khi lô `id = clientId` của chính người gọi đã có (gửi lại sau khi mất phản hồi, hoặc API-2 đã tạo xong nhưng màn không nhận được phản hồi): trả lại lô cũ, không tạo thêm |
| Máy xử lý kết quả | 200 → xóa bản ghi và file trên máy · 4xx có `code` → bản ghi chuyển **同期エラー**, lưu câu báo; hiện ở SC-LOT-01 (khối máy) và item 15 SC-LOT-02 · 401 / 500 / mất mạng → giữ **未同期**, thử lại sau (30 giây, 1, 2, 5 phút…) |

**Lỗi riêng của API-4** (ngoài các lỗi như API-2; câu báo lưu nguyên văn vào bản ghi trên máy):

| Code | HTTP | Câu báo | Khi nào |
|---|---|---|---|
| INVALID_INPUT | 422 | `MSG-LOT02-28` | `recordedAt` muộn hơn giờ server quá 5 phút (đồng hồ máy sai) (Suy luận — người dùng duyệt 2026-11-28 (#6)) |
| RECORD_TOO_OLD | 422 | `MSG-LOT02-31` | `recordedAt` cũ hơn giờ server quá 24 giờ (vd. tablet tắt qua đêm). Bản ghi ở lại khối 同期エラー của SC-LOT-01, xử lý theo §3.2 "Bản ghi quá 24 giờ" (Suy luận — người dùng duyệt 2026-11-28 (#6, quyết định C)) |
| DAY_LOCKED | 409 | `MSG-LOT02-29` | Ngày nghiệp vụ của lô (ngày JST của `recordedAt`) đã khóa |
| DUPLICATE | 409 | `MSG-LOT02-30` | Cùng `clientId` nhưng lô đó do **người khác** ghi |

Câu báo của API-3, API-4 là câu mới của thiết kế (Suy luận), cần người đọc tiếng Nhật soát.

### API-5 · `POST /api/lots/sync/discard` — ghi lại việc bỏ một lô lỗi đồng bộ (thiết kế, gọi từ SC-LOT-01)

| Mục | Nội dung |
|---|---|
| Role | 001; chỉ bản ghi của chính người đó |
| Request | `{ clientId, tempCode, recordedAt, reason, payload }` — `payload` = nội dung bản ghi (để audit giữ lại) |
| Kiểm | `reason` 1–500 ký tự (`app_text_too_long`) → 422 `REASON_REQUIRED` `MSG-LOT01-06` · `clientId` chưa thành lô → nếu đã là lô: 409 `INVALID_STATUS` `MSG-LOT01-07` |
| Xử lý | Hàm `lot_offline_discard`: ghi `audit_logs` `lot.offline_discard` (reason, payload); không ghi bảng nghiệp vụ. OK → máy xóa bản ghi và file |
| Response 200 | `{ ok: true }` |

## 2. Xử lý phía server

### 2.1 `lot_create` (migration 0024 — bản mới nhất; 0021 là bản đầu) — kiểm theo thứ tự, dừng ở lỗi đầu tiên

Ngày nghiệp vụ `v_today = app_business_date()` (ngày JST hiện tại, P-30). Số lượng `v_qty = app_clean_qty(p_qty)`: làm tròn 2 số lẻ; null nếu < 0, = 0, ≥ 1e10.

1. Role 001 (`app_has_role('intake')`) → `FORBIDDEN`.
2. Chứng từ: cắt khoảng trắng, bỏ tên rỗng; còn 0 → `DOCUMENT_REQUIRED`.
3. > 10 chứng từ hoặc tên > 200 ký tự → `INVALID_INPUT`.
4. `v_qty` null hoặc chủ hàng > 100 ký tự → `INVALID_INPUT` (một câu cho cả hai).
5. `p_wholesaler` tồn tại và `party_type = wholesaler` → không thì `INVALID_INPUT`. **Không** kiểm trạng thái / kỳ hiệu lực (§4 P5).
6. Đơn vị (`app_lot_unit`): có `p_item_id` → mặt hàng và nhóm đều `is_active`, lấy `items.unit`; không thì `ITEM_INACTIVE`. Không có `p_item_id` (その他) → tên 1–50 ký tự và đơn vị kg / case; không thì `INVALID_INPUT`.
7. Hôm nay chưa khóa sổ (`app_day_guard`: khóa advisory chia sẻ theo ngày rồi đọc `day_locks`) → `DAY_LOCKED`.
8. Ghi `lots`: `lot_code = app_next_code('L', hôm nay)` → `L{yymmdd}-{nnnn}` (số chạy theo ngày trong `app_counters`, P-29); trạng thái mặc định **受付**; `available_qty = initial_qty = v_qty`; chủ hàng trống → null; `received_by = auth.uid()`. Trùng `lot_code` → `DUPLICATE`.
9. Ghi `lot_documents` (mỗi tên một dòng) · `lot_qty_ledger` (`+v_qty`, reason `intake`) · `audit_logs` `lot.create` ok, kèm toàn bộ dòng lô + danh sách chứng từ.

Mỗi bước bị từ chối → `app_reject`: ghi `audit_logs` `blocked` + `code: message`, trả `{ ok: false, code, message }`.

**Thiết kế thêm (LAB-5):** **chống tạo trùng** (quyết định B, _common §5): hàm nhận `p_id`; ngay sau bước 1, đã có `lots.id = p_id` → cùng `received_by = auth.uid()` thì trả `{ ok: true, already: true, id, lot_code }` (không kiểm tiếp, không ghi gì) · khác người → `DUPLICATE` `MSG-C-501`; bước 8 ghi `lots.id = p_id` · bước 4 tách thành hai lỗi: số lượng → `MSG-LOT02-26`, chủ hàng → `MSG-C-103` (#7) · bước 5 kiểm thêm hiệu lực ACT-01 ở ngày nghiệp vụ (`app_party_is_valid`) → `WHOLESALER_INVALID` `MSG-LOT02-25` (#7) · bước 2 nhận `path` thay cho tên và kiểm từng `path` có trong `storage.objects`, nằm dưới `pending/{auth.uid()}/` · bước 9 ghi `attachments` (`owner_type = lot_document`, `owner_id` = id lô, `file_name`, `mime`, `size`, `uploaded_by`, `uploaded_at`, `retention_class = 7y` — Giả định Q23, data-model D1) và chuyển file từ `pending/` sang `lots/{lot_id}/`.

### 2.2 `lot_create_offline` (thiết kế) — như 2.1, khác ở chỗ

1. Role 001.
2. **Idempotent** (cùng quy tắc với 2.1, quyết định B): đã có `lots.id = p_client_id` → cùng người ghi (`received_by = auth.uid()`; kể cả lô do API-2 tạo xong mà màn không nhận phản hồi, khi đó `temp_code` null) thì trả `{ ok: true, already: true, id, lot_code }`; khác người → `DUPLICATE` `MSG-LOT02-30`. Bước này đứng **trước** bước 3, nên bản ghi đã thành lô thì gửi lại lúc nào cũng nhận `already`.
3. `p_recorded_at` ≤ giờ server + 5 phút → không thì `INVALID_INPUT` `MSG-LOT02-28`; ≥ giờ server − 24 giờ → không thì `RECORD_TOO_OLD` `MSG-LOT02-31` (Suy luận — người dùng duyệt 2026-11-28 (#6); câu riêng cho quá 24 giờ: quyết định C). Ngày nghiệp vụ = ngày JST của `p_recorded_at` (P-30), không phải ngày đồng bộ.
4. Bước 2–6 của 2.1 (gồm phần thiết kế thêm: tách câu, `WHOLESALER_INVALID`); bước 5 kiểm hiệu lực ACT-01 ở **ngày nghiệp vụ của lô**.
5. Ngày nghiệp vụ của lô chưa khóa → `DAY_LOCKED` (câu có ngày).
6. Ghi `lots` với `id = p_client_id`, `lot_code = app_next_code('L', ngày nghiệp vụ)`, `temp_code`, `client_recorded_at` (data-model D2); `received_at` = giờ đồng bộ. Ghi chứng từ, ledger, audit `lot.create` (kèm `temp_code`, `client_recorded_at`).

### Dữ liệu đọc / ghi

| Bảng / view | API-1 | API-2 | API-4 | API-5 |
|---|---|---|---|---|
| `items`, `item_categories` | đọc | đọc | đọc | — |
| `parties` | đọc | đọc | đọc | — |
| `day_locks` | — | đọc | đọc | — |
| `lots` | — | ghi | đọc + ghi | đọc |
| `lot_documents` (thiết kế: `attachments`) | — | ghi | ghi | — |
| `lot_qty_ledger` | — | ghi | ghi | — |
| `app_counters` | — | ghi | ghi | — |
| `audit_logs` | — | ghi | ghi | ghi |
| Storage `lot-documents` (thiết kế) | — | đọc + chuyển | đọc + chuyển | — |

## 3. Sequence

### 3.1 Nhập lô khi có mạng (thiết kế, có lưu file thật)

```mermaid
sequenceDiagram
    participant U as 001 (SC-LOT-02)
    participant A3 as API-3 upload-url
    participant S as Supabase Storage
    participant A2 as API-2 POST /api/lots
    participant F as lot_create
    participant D as Postgres
    U->>A3: tên, cỡ, loại của 1–10 file
    A3-->>U: path + signedUrl cho từng file
    U->>S: PUT từng file (pending/{user}/…)
    alt tải file lỗi / mất mạng
        U-->>U: lỗi trong hộp thoại, mất mạng → lưu trên máy (3.2)
    end
    U->>A2: id (UUID sinh khi mở form), wholesaler, item, shipper, qty, documents[path]
    A2->>A2: requireApiUser(intake) · kiểm dạng
    A2->>F: rpc
    F->>D: id đã có? cùng người → trả lô cũ (already), khác người → DUPLICATE
    F->>D: kiểm bước 1–7 (§2.1)
    alt bị từ chối
        F->>D: audit blocked
        F-->>A2: { ok: false, code, message }
        A2-->>U: 4xx → lỗi trong hộp thoại, không tạo lô
    else hợp lệ
        F->>D: lots (受付) · attachments · ledger +qty · audit ok
        F-->>A2: { ok: true, id, lot_code }
        A2-->>U: 200 → toast, SC-LOT-03
    end
```

### 3.2 Nhập lô khi mất mạng và đồng bộ

Luồng tổng: [architecture §3.3](../../system/architecture.md), quyết định: [ADR-0006](../../decisions/ADR-0006-offline-intake-and-delivery-on-tablet.md). Phần riêng của màn này:

- **Số tạm** `TMP-{yymmdd}-{mã máy}-{nnn}`, vd. `TMP-261128-K7Q2-003`: `yymmdd` = ngày JST lúc ghi; `mã máy` = 4 ký tự ngẫu nhiên tạo lần đầu app chạy trên máy, lưu trong IndexedDB; `nnn` = số chạy trong ngày trên máy. Tiền tố `TMP-` để không lẫn với mã giao dịch `T{yymmdd}-…`. Số tạm để người đọc (ghi lên hàng / phiếu); khóa chống trùng là `clientId` (Suy luận — người dùng duyệt 2026-11-28 (#1)) = UUID form sinh khi mở (cùng `id` của API-2, _common §5).
- **Lưu trên máy** (IndexedDB, theo người ghi): `clientId`, `tempCode`, `recordedAt`, `recordedBy`, các ô của form, file (Blob), `state`, `lastError`.
- **Trạng thái bản ghi trên máy:**

| Trạng thái | Nghĩa | Sang |
|---|---|---|
| 未同期 | Đã lưu trên máy, chờ gửi | 送信中 khi có mạng và người ghi đang đăng nhập |
| 送信中 | Đang tải file (API-3 + PUT) rồi gọi API-4 | Xóa khỏi máy (200) · 同期エラー (4xx có `code`) · 未同期 (401, 500, mất mạng) |
| 同期エラー | Server từ chối; giữ nguyên, **không tự sửa, không tự bỏ** (ADR-0006 quyết định 4) | 未同期 khi người ghi sửa ở SC-LOT-02 (`?temp=`) hoặc bấm 再送信 ở SC-LOT-01 · xóa khỏi máy khi 破棄 có lý do, ghi audit (API-5). Ba cách xử lý: Suy luận — người dùng duyệt 2026-11-28 (#5) |

- **Sửa rồi gửi lại** (`?temp=`): giữ `clientId`, `tempCode` và **`recordedAt` gốc** (giờ ghi thật, P-30); chỉ các ô của form và file đổi (người dùng duyệt 2026-11-28, quyết định C).
- **Bản ghi quá 24 giờ** (`RECORD_TOO_OLD` `MSG-LOT02-31`; người dùng duyệt 2026-11-28, quyết định C): server vẫn từ chối, gửi lại hay sửa đều không qua (vì giữ `recordedAt` gốc). Bản ghi ở lại khối 同期エラー của SC-LOT-01 kèm câu báo. Cách xử lý: (1) 001 liên hệ 005 (照合担当) để 005 biết lô vào trễ; (2) 001 **nhập lại bằng form thường** (SC-LOT-02 có mạng, mở mới — giờ ghi = giờ nhập lại, ngày nghiệp vụ = hôm nay); (3) 001 **破棄** bản ghi cũ ở SC-LOT-01, lý do ghi **giờ ghi thật** của bản ghi cũ và mã lô mới (vd. 「3:52に受付、24時間超過のため L261129-0012 で再登録」); API-5 ghi audit kèm `recordedAt` và toàn bộ nội dung, nên giờ thật vẫn truy được. Bản ghi "không mất" theo nghĩa: nằm trên máy tới khi 破棄 có lý do, và nội dung vào audit khi 破棄 (ADR-0006).

- Gửi **lần lượt theo `recordedAt`**; một bản ghi lỗi không chặn các bản ghi sau (mỗi lô độc lập).
- Đăng xuất khi còn bản ghi 未同期 / 同期エラー: cảnh báo trong hộp thoại đăng xuất, bản ghi giữ trên máy (ADR-0006 quyết định 5). Thiết kế sync engine chạy ở khung app, không phụ thuộc màn đang mở.

## 4. Prototype khác thiết kế

| # | Thiết kế | Prototype LAB-2 | Loại · nguồn | Việc LAB-5 |
|---|---|---|---|---|
| P1 | Lưu file thật (API-3, Storage, `attachments`, giữ 7 năm) | Chỉ lưu tên file (`lot_documents.file_name`) | Lưu file: Trích FR-LOT-01 p.38 (必須証憑を保存); 7 năm: Giả định Q23 (TBL-ATTACH-01 p.48 và B.7 p.70 mâu thuẫn); data-model D1, G1 | Làm API-3, bucket, đổi `lot_create`, job dọn `pending/` |
| P2 | Chọn file **cộng dồn** + 「削除」 từng file (_common §7); quá 10 file báo lỗi | Mỗi lần chọn thay toàn bộ; quá 10 file thì **bỏ ngầm** phần thừa (`lot-intake-form.tsx:95`, `.slice(0, 10)`) | Suy luận — người dùng duyệt 2026-11-28 (#4) (chụp từng ảnh trên tablet, NFR-USE-01) | Sửa ô file |
| P3 | Màn kiểm tên file ≤ 200, cỡ ≤ 10MB, loại JPEG / PNG / HEIC / PDF (_common §7) | Không kiểm; tên > 200 bị API trả 400 `MSG-C-305` (không biết file nào) | Suy luận (_common §4); cỡ / loại: RFP không nói — Giả định, người dùng duyệt 2026-11-28 (#2) | Thêm kiểm ở màn + API-3 |
| P4 | Item 7: màn kiểm tối đa 2 số lẻ và < 10,000,000,000 | Màn chỉ kiểm > 0; server **làm tròn ngầm** 2 số lẻ (0.004 → 0 → lỗi); ≥ 10 tỷ → câu `MSG-LOT02-06` khó hiểu | Suy luận (_common §4) | Thêm kiểm ở màn; tách câu ở DB (P6) |
| P5 | DB kiểm ACT-01 còn hiệu lực (`WHOLESALER_INVALID`) | Chỉ màn lọc bên hiệu lực; DB chỉ kiểm loại bên — gọi thẳng API với bên hết hạn vẫn tạo được lô | Suy luận (GĐ5-(4); luật nghiệp vụ kiểm ở giao diện (báo sớm) và ở DB (quyết định) — ADR-0002) — người dùng duyệt 2026-11-28 (#7) | Thêm bước 5 vào `lot_create` + test |
| P6 | Mỗi lỗi một câu riêng cho đúng ô | DB gộp số lượng và chủ hàng trong một câu | Suy luận (NFR-USE-01 "thông báo lỗi dễ hiểu") — người dùng duyệt 2026-11-28 (#7) | Tách `app_reject` |
| P7 | Nhập khi mất mạng: số tạm `TMP-…`, lưu trên máy, item 14, 15, API-4, API-5, `lots.id = clientId`, cột `temp_code`, `client_recorded_at`; server chỉ nhận bản ghi ghi ≤ 24 giờ trước (quá thì `MSG-LOT02-31`, xử lý theo §3.2), lệch ≤ 5 phút; sửa rồi gửi lại giữ `recordedAt` gốc | Không có (mock) | ADR-0006, P-22, P-29, data-model D2, G2; người dùng duyệt 2026-11-28 (#1, #5, #6, quyết định C) | Làm theo §3.2; PoC trên tablet thật (R-006) |
| P8 | Lựa chọn (API-1) lưu trên máy để dùng khi mất mạng | Không | ADR-0006 | Cache IndexedDB |
| P9 | `aria-describedby` nối ô với câu lỗi | Chưa có (chỉ `aria-invalid`, `role="alert"`) | P-17 (WCAG 2.1 AA) | Bổ sung |
| P10 | Chống tạo trùng: form sinh UUID khi mở, gửi `id` ở API-2; `lot_create` trả lại lô cũ nếu cùng `id` cùng người (`already`), khác người → `MSG-C-501` | API-2 không nhận `id`; mất phản hồi rồi bấm lại (hoặc lưu trên máy rồi đồng bộ) tạo **lô thứ hai** | Suy luận — người dùng duyệt 2026-11-28 (quyết định B); _common §5, data-model D9, G13 | Thêm `p_id` vào `lot_create`, sinh UUID ở form, test gửi lại |

Câu hỏi KH ảnh hưởng màn này: Q07 (đơn vị), Q12 (thiết bị), Q16 (その他), Q21 (chứng từ bắt buộc, in phiếu), Q22 (荷目, chủ hàng).
