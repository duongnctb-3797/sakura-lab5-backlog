# SC-TRD-02 相対取引登録 · Giao dịch thỏa thuận — Detail design

Màn hình, item, event: [screen-spec.md](screen-spec.md). Quy ước API chung (dạng lỗi, HTTP): [../_common.md §6](../_common.md). Câu của mã `MSG-…`: [../_messages.md](../_messages.md). Bảng dữ liệu: [data-model D-TRADE, D-LOT](../../system/data-model.md). Quyết định nền: [ADR-0002](../../decisions/ADR-0002-business-rules-in-postgres-functions.md) (luật ở hàm DB), [ADR-0004](../../decisions/ADR-0004-lot-quantity-ledger-and-correction-deltas.md) (sổ số lượng), [ADR-0005](../../decisions/ADR-0005-negotiated-and-auction-in-one-trade-table.md) (chung bảng với đấu giá).

SC-TRD-03 (đấu giá) dùng **chung** API-1, API-2 và hai hàm DB dưới đây; phần khác ghi ở detail design của SC-TRD-03.

## 1. API màn này gọi

### API-1 · `GET /api/trades/options` — lựa chọn lô và người mua

| Mục | Nội dung |
|---|---|
| Role | 003 (màn này), 005 (bộ lọc ở SC-TRD-01) |
| Request | Prototype: không tham số. **Thiết kế** (P2): `q` = chuỗi tìm (một phần mã lô **hoặc** tên mặt hàng / tên その他, không phân biệt hoa thường; cắt 30 ký tự, chỉ chữ / số / `-` / khoảng trắng như ô tìm mã ở SC-LOT-01) · `limit` = số lô trả về, mặc định và tối đa **50** · `lot` = id lô cần có trong kết quả (mở từ SC-LOT-03 `?lot=`) |
| Response 200 | `{ ok: true, data: { lots: [...], buyers: [...] } }` · **thiết kế thêm:** `lotsTotal` (số lô khớp `q`; > `limit` thì màn hiện `MSG-TRD02-31` dưới ô) |
| `lots[]` | `id, lot_code, business_date, unit, available_qty, other_item_name, item.name` — chỉ lô `status = public` và `available_qty > 0`, xếp ngày mới trước, rồi mã lô. **Prototype:** `limit(500)` cố định, không tìm — ngày cao điểm 600 lô (FIG-LOAD-01 p.52) thì 100 lô không chọn được. **Thiết kế:** tìm ở server theo `q`, trả tối đa `limit` (50) lô; **không** có trần 500 cố định (lô nào khớp `q` cũng tìm được). Ô chọn item 1 gọi lại API-1 khi gõ (ngừng gõ 300 ms) |
| `buyers[]` | `id, code, name, party_type, status, valid_from, valid_to, daily_limit_jpy` — mọi bên `party_type <> wholesaler`, xếp theo mã. **Thêm (thiết kế):** `today_amount_jpy` cho bên có `daily_limit_jpy` = tổng `effective_amount_jpy` của giao dịch 確定 / 更正 của bên đó trong ngày nghiệp vụ hôm nay (cùng công thức với `confirm_trade`) |
| Lỗi | 401 / 403 (_common §6); lỗi truy vấn → 500 |
| Code | `src/app/api/trades/options/route.ts` (`.limit(500)`) |

### API-2 · `POST /api/trades` — tạo nháp (và xác nhận)

| Mục | Nội dung |
|---|---|
| Role | 003 |
| Request | `{ kind: "negotiated", lotId: uuid, buyerId: uuid, qty: number, unitPrice: integer, auctionAt: null, confirm?: true }` · **thiết kế:** thêm `id: uuid` — form sinh khi mở, dùng cho cả 下書き保存 và 確定 (_common §5, chống tạo trùng) |
| Kiểm dạng ở API | `lotId`, `buyerId` là uuid · `qty` là số hữu hạn · `unitPrice` là số nguyên 0…2,147,483,647 · `kind` hợp lệ. Sai → 400 `INVALID_INPUT` `MSG-C-305` |
| Xử lý | Gọi `create_trade_draft`. Không có `confirm` → trả kết quả. Có `confirm: true` và tạo nháp OK → gọi tiếp `confirm_trade`. **Thiết kế** (quyết định B): `create_trade_draft(p_id, …)` — đã có `trades.id = p_id` của chính người gọi → trả lại giao dịch đó (`already: true`, không tạo dòng mới); có `confirm: true` mà giao dịch đó đã 確定 → trả kết quả như xác nhận thành công, không gọi lại `confirm_trade` (không trừ lô lần hai); còn 下書き → gọi `confirm_trade` như thường |
| Response 200 (chỉ lưu nháp) | `{ ok: true, data: { id, trade_code } }` · **thiết kế:** thêm `already: boolean` |
| Response 200 (có xác nhận) | `{ ok: true, data: { id, trade_code }, confirm: { ok, code?, message?, warnings? } }` — **luôn 200 khi nháp đã tạo**, kể cả xác nhận bị từ chối; màn đọc `confirm.ok` |
| Code | `src/app/api/trades/route.ts:44-65`, `src/lib/trades/trade-input.ts` |

**Lỗi khi tạo nháp** (HTTP ≠ 200, không tạo gì; màn hiện trong hộp thoại):

| Code | HTTP | Message | Khi nào |
|---|---|---|---|
| FORBIDDEN | 403 | `MSG-C-303` (API `requireApiUser` chặn trước). `MSG-TRD02-16` chỉ hiện khi gọi thẳng hàm DB, bỏ qua API | Không phải 003 |
| INVALID_INPUT | 422 | `MSG-TRD02-17` | Số lượng ≤ 0 (sau làm tròn 2 số lẻ), đơn giá < 0 |
| INVALID_INPUT | 422 | `MSG-TRD02-18` | Thành tiền vượt giới hạn |
| DAY_LOCKED | 409 | `MSG-TRD02-19` | Hôm nay đã khóa sổ |
| NOT_FOUND | 404 | `MSG-TRD02-20` / `MSG-TRD02-21` | Mã không tồn tại |
| LOT_NOT_PUBLIC | 422 | `MSG-TRD02-22` | Lô không ở 公開 |
| BUYER_NOT_ALLOWED | 422 | `MSG-TRD02-23` | Người mua là ACT-01 |
| DUPLICATE | 409 | `MSG-C-501` | **Thiết kế** (quyết định B): `id` đã là giao dịch của **người khác** |

**Lỗi khi xác nhận** (nằm trong `confirm`, HTTP vẫn 200; nháp đã lưu, màn chuyển SC-TRD-04 khung đỏ):

| Code | Message | Khi nào |
|---|---|---|
| FORBIDDEN | `MSG-TRD02-24` — thực tế API đã chặn ở bước tạo nháp (`MSG-C-303`), chỉ gặp khi gọi thẳng hàm | Không phải 003 |
| DAY_LOCKED | `MSG-TRD02-25` | Ngày của giao dịch hoặc hôm nay đã khóa |
| LOT_NOT_PUBLIC | `MSG-TRD02-26` | Lô đã chuyển khỏi 公開 (vd. bán hết → 確定) |
| PARTY_INVALID | `MSG-TRD02-27` | Người mua không 有効 hoặc ngoài kỳ hiệu lực |
| QTY_EXCEEDS | `MSG-TRD02-28` | Số lượng > số khả dụng hiện tại |
| SERVER_ERROR | `MSG-TRD02-29` | Lời gọi xác nhận lỗi hệ thống |

**Cảnh báo** (xác nhận vẫn OK): `warnings[] = [{ code: "LIMIT_EXCEEDED", message }]`, message = `MSG-TRD02-30`.

## 2. Xử lý phía server

### `create_trade_draft` (migration 0023) — kiểm theo thứ tự, dừng ở lỗi đầu tiên

1. Role 003 (`app_has_role('trader')`). **Thiết kế** (quyết định B), ngay sau bước này: đã có `trades.id = p_id` → cùng `created_by = auth.uid()` thì trả `{ ok: true, already: true, id, trade_code }`, dừng · khác người → `DUPLICATE` `MSG-C-501`. Bước 8 ghi `trades.id = p_id`.
2. Làm tròn số lượng 2 số lẻ (`app_clean_qty`); số lượng > 0, đơn giá ≥ 0.
3. Giờ đấu giá hợp lệ theo loại (thỏa thuận: không có).
4. Thành tiền không tràn (`app_amount_too_large`).
5. Hôm nay chưa khóa sổ (`app_day_guard`).
6. Lô tồn tại và ở 公開.
7. Người mua tồn tại và **không** phải 卸売業者.
8. Ghi `trades` (mã `T{yymmdd}-{nnnn}` từ `app_next_code`, trạng thái 下書き, ngày nghiệp vụ hôm nay, người tạo). **Chưa** trừ số lượng lô.
9. Ghi `audit_logs` `trade.create` ok.

Mỗi bước bị từ chối → `app_reject`: ghi `audit_logs` `blocked` + lý do, trả `{ ok: false, code, message }`.

### `confirm_trade` (migration 0007) — trong một transaction

1. Role 003.
2. Khóa dòng giao dịch (`FOR UPDATE`); phải ở 下書き (hoặc 確認待ち — không dùng, Q11 (1)).
3. Ngày của giao dịch **và** hôm nay chưa khóa (xác nhận ghi sổ lô hôm nay).
4. Khóa dòng lô (`FOR UPDATE`); lô ở 公開.
5. Người mua hiệu lực hôm nay: `status = active` và hôm nay trong `valid_from…valid_to` (`app_party_is_valid`, BR-PERM-01).
6. Số lượng ≤ số khả dụng của lô (BR-LOT-02).
7. Người mua có hạn mức (chỉ ACT-03): tổng `effective_amount_jpy` giao dịch 確定 / 更正 cùng ngày nghiệp vụ + giao dịch này > hạn mức → thêm cảnh báo, **không chặn** (Q10).
8. Ghi: `lots.available_qty −= qty` · `lot_qty_ledger` (−qty, reason `trade`) · `trades` → 確定, người + giờ xác nhận · tính lại trạng thái lô (`app_recompute_lot_status`: hết số khả dụng → 確定).
9. Ghi `audit_logs` `trade.confirm` ok, kèm trước / sau.

**Đồng thời:** hai người xác nhận cùng một lô → người sau chờ khóa dòng lô, rồi bị `QTY_EXCEEDS` nếu không đủ; không bao giờ âm (`scripts/test-trade-concurrency.mjs`).

### Dữ liệu đọc / ghi

| Bảng / view | API-1 | Tạo nháp | Xác nhận |
|---|---|---|---|
| `lots` | đọc | đọc | đọc + khóa + ghi `available_qty`, `status` |
| `parties` | đọc | đọc | đọc |
| `trade_effective` | đọc (thiết kế, `today_amount_jpy`) | — | đọc (hạn mức) |
| `trades` | — | ghi | khóa + ghi |
| `lot_qty_ledger` | — | — | ghi |
| `app_counters` | — | ghi (số chạy) | — |
| `audit_logs` | — | ghi | ghi |

## 3. Sequence — Lưu + xác nhận

```mermaid
sequenceDiagram
    participant U as 003 (SC-TRD-02)
    participant A as API-2 POST /api/trades
    participant C as create_trade_draft
    participant F as confirm_trade
    participant D as Postgres
    U->>A: id (UUID sinh khi mở form), lot, buyer, qty, price, confirm: true
    A->>A: requireApiUser(trader) · kiểm dạng
    A->>C: rpc
    C->>D: id đã có? cùng người → trả giao dịch cũ (already)
    C->>D: kiểm bước 1–7, ghi trades (下書き) + audit
    C-->>A: { ok, id, trade_code }
    A->>F: rpc confirm_trade(id)
    F->>D: khóa trades, lots (FOR UPDATE)
    F->>F: kiểm ngày khóa · lô 公開 · hiệu lực người mua · số lượng
    alt bị từ chối
        F->>D: audit blocked
        F-->>A: { ok: false, code, message }
        A-->>U: 200 + confirm.ok = false → SC-TRD-04 khung đỏ (nháp giữ lại)
    else hợp lệ
        F->>D: trừ available_qty, ghi ledger, trades = 確定, audit ok
        F-->>A: { ok: true, warnings? }
        A-->>U: 200 → SC-TRD-04 (khung vàng nếu vượt hạn mức ACT-03)
    end
```

## 4. Prototype khác thiết kế

| # | Thiết kế | Prototype LAB-2 | Loại · nguồn | Việc LAB-5 |
|---|---|---|---|---|
| P1 | Item 4 hiện **số đã mua hôm nay / hạn mức** và báo trước khi sắp vượt; API-1 trả thêm `today_amount_jpy` | Chỉ hiện hạn mức; biết vượt sau khi xác nhận | Người dùng duyệt 2026-11-28; Giả định Q10 | Thêm field API-1 + hiển thị |
| P2 | Item 1 tìm được bằng gõ mã lô / tên hàng (tới 600 lô / ngày cao điểm); tìm ở server (API-1 `q`, `limit` 50), không có trần 500 | Ô chọn thường; API trả cố định tối đa 500 lô (`limit(500)`), không tìm | Suy luận (FIG-LOAD-01 p.52, NFR-USE-01) | API-1 thêm `q`, `limit`, `lot`; ô chọn có tìm kiếm, giữ thao tác bàn phím |
| P3 | Không có lô bán được → chữ giải thích ở item 1 | Ô chọn rỗng | Suy luận (NFR-USE-01) | Thêm chữ |
| P4 | Lỗi tải có nút 「再読み込み」 | Chỉ hiện lỗi | Suy luận | Thêm nút |
| P5 | Mất mạng: banner + khóa item 10, 11 | Lỗi chung khi gửi | ADR-0006, P-22 | Phát hiện offline |
| P6 | Màn kiểm đủ giới hạn của item 5, 6, 7 (2 số lẻ, < 10 tỷ, ≤ số còn lại; đơn giá ≤ 2,147,483,647; thành tiền < 10^15) và báo khi rời ô | Màn chỉ kiểm > 0 và số nguyên ≥ 0; quá 2 số lẻ thì server làm tròn ngầm; đơn giá quá lớn bị API trả 400 `MSG-C-305` (khó hiểu); thành tiền quá lớn chỉ báo sau khi bấm xác nhận | Suy luận (_common §4, NFR-USE-01) | Thêm kiểm ở màn |
| P7 | Story E-TRD-01: AC-1 ghi "nhập ngày nghiệp vụ", AC-3 / AC-4 ghi "không tạo giao dịch" | Ngày chỉ hiển thị; bị từ chối thì giữ nháp | Quyết định GĐ5-(6), GĐ5-(7) (người dùng duyệt 2026-11-21) | Sửa câu AC trong `02_requirements/user-stories.md` |
| P8 | `aria-describedby`, `aria-required` cho từng ô | Chưa có | P-17 (WCAG 2.1 AA) | Bổ sung |
| P9 | Có test cho ACT-03 / ACT-04 làm người mua và cảnh báo hạn mức | Chưa có test | ADR-0003 | Viết test |
| P10 | Chống tạo trùng: form sinh UUID khi mở, gửi `id` ở API-2; `create_trade_draft` trả lại giao dịch cũ nếu cùng `id` cùng người, khác người → `MSG-C-501`; xác nhận không chạy lần hai | API-2 không nhận `id`; mất phản hồi rồi bấm lại (hoặc bấm đúp) tạo **nháp thứ hai** (với `confirm: true` có thể xác nhận hai giao dịch) | Suy luận — người dùng duyệt 2026-11-28 (quyết định B); _common §5, data-model D9, G13 | Thêm `p_id` vào `create_trade_draft`, sinh UUID ở form (`trade-entry-form.tsx`, dùng chung SC-TRD-03), test gửi lại |

Câu hỏi KH ảnh hưởng màn này: Q07 (đơn vị), Q09 (3) (ACT-04 mua trực tiếp), Q10 (hạn mức), Q11 (1) (ai xác nhận), Q13 (trạng thái 公開).
