# SC-TRD-01 取引一覧 · Danh sách giao dịch — Detail design

Màn hình, item, event: [screen-spec.md](screen-spec.md). Quy ước API chung (dạng lỗi, HTTP): [../_common.md §6](../_common.md). Câu của mã `MSG-…`: [../_messages.md](../_messages.md). Bảng dữ liệu: [data-model D-TRADE](../../system/data-model.md). Quyết định nền: [ADR-0005](../../decisions/ADR-0005-negotiated-and-auction-in-one-trade-table.md) (thỏa thuận và đấu giá chung bảng `trades`, lọc theo `kind`), [ADR-0004](../../decisions/ADR-0004-lot-quantity-ledger-and-correction-deltas.md) (đính chính ghi chênh lệch, không ghi đè).

## 1. API màn này gọi

### API-1 · `GET /api/trades` — danh sách giao dịch

| Mục | Nội dung |
|---|---|
| Role | 003, 005 (`TRADE_READ_ROLES`) |
| Query | `date` = `YYYY-MM-DD` (mặc định hôm nay JST) hoặc `all` · `status` ∈ `draft, pending, confirmed, cancelled, correcting` · `kind` ∈ `negotiated, auction` · `party` = uuid người mua · `q` = một phần mã giao dịch · `lot` = một phần mã lô · **`page`** ≥ 1, mặc định 1 (thiết kế) |
| Kiểm dạng ở API | `date` không phải ngày có thật và không phải `all`, `status` / `kind` ngoài danh sách, `party` không phải uuid, `page` không phải số nguyên ≥ 1 → 400 `INVALID_INPUT` `MSG-C-305`. `q`, `lot`: bỏ khoảng trắng hai đầu, **cắt 30 ký tự**, bỏ mọi ký tự không phải chữ / số / `-` (`clean`), để giá trị chỉ là chuỗi `ilike` an toàn |
| Response 200 | `{ ok: true, data: { trades: [...], total, page, pageSize: 100, today, canCreate } }` — `total`, `page`, `pageSize`: thiết kế |
| `trades[]` | `id, trade_code, kind, status, business_date, confirmed_at` · `qty, unit_price_jpy, amount_jpy` = **giá trị hiệu lực** từ view `trade_effective` (`effective_qty`, `effective_unit_price_jpy`, `effective_amount_jpy`; thiết kế) · `lot { id, lot_code, unit, other_item_name, item.name }` · `buyer { id, code, name, party_type, status }` |
| `canCreate` | `true` khi người gọi có role 003 → màn hiện item 9, 10 |
| Xếp | `trade_code` tăng dần (= thứ tự tạo trong ngày) |
| Lỗi | 400 như trên · 401 / 403 (_common §6.5) · lỗi truy vấn → 500 `SERVER_ERROR`. Màn hiện mọi lỗi theo _common §6.3 dòng "Lỗi khi tải" |
| Code | `src/app/api/trades/route.ts:16-38` (GET), `src/lib/trades/trade-queries.ts` (`TRADE_LIST_COLUMNS`, `TRADE_READ_ROLES`) |

### API-2 · `GET /api/trades/options` — danh sách người mua cho item 7

Cùng API với [SC-TRD-02 API-1](../SC-TRD-02-negotiated-trade/detail-design.md#1-api-màn-này-gọi). Màn này chỉ dùng `buyers[]` (mọi bên `party_type <> wholesaler`, kể cả bên hết hiệu lực). Role 005 được gọi để có bộ lọc này.

## 2. Xử lý phía server

### API-1 — theo thứ tự

1. `requireApiUser(['trader','settlement'])`: chưa đăng nhập → 401; không có role → 403 (_common §1 lớp 2).
2. Kiểm dạng query (bảng §1); sai → 400, không truy vấn.
3. Truy vấn `trade_effective` (thiết kế; prototype: bảng `trades`) join `lots` (**inner**, để lọc theo mã lô), `items`, `parties` (người mua):
   - `date ≠ all` → `business_date = date`
   - `status`, `kind`, `party` → so bằng; `q` → `trade_code ILIKE %q%`; `lot` → `lots.lot_code ILIKE %lot%`
   - `ORDER BY trade_code` · `LIMIT 100 OFFSET (page − 1) × 100` · `total` = `count(*)` cùng điều kiện (thiết kế)
4. Trả `canCreate` theo role.

Màn chỉ đọc: không gọi hàm DB, không ghi `audit_logs`.

### RLS

Chính sách `read_trades` (migration 0006): người dùng nội bộ (`app_is_internal()`, gồm 003, 005) thấy **mọi** giao dịch; người dùng bên ngoài chỉ thấy giao dịch mình là người mua hoặc lô của mình (Q08). API-1 chặn role trước, nên ở màn này RLS là lớp bảo vệ thứ hai. `lots`, `parties` cũng có RLS tương tự; view `trade_effective` là `security_invoker` nên chịu RLS của `trades`.

### Dữ liệu đọc

| Bảng / view | Đọc | Ghi chú |
|---|---|---|
| `trade_effective` (thiết kế) / `trades` (prototype) | ● | Index sẵn có: `business_date`, `status`, `buyer_party_id`, `lot_id`, UNIQUE `trade_code` (migration 0003) |
| `trade_adjustments` | ● (qua view) | Tổng chênh lệch đính chính đã duyệt |
| `lots`, `items`, `parties` | ● | Embed để hiện mã lô, mặt hàng, người mua |

### Hiệu năng (NFR-PERF-01 p.50: tìm kiếm thường p95 ≤ 2 giây)

| Tình huống | Khối lượng | Thiết kế |
|---|---|---|
| Mặc định một ngày | Cao điểm **1,200** giao dịch / ngày (FIG-LOAD-01 p.52) | Index `business_date`; 100 dòng / trang → trả nhanh |
| 全期間 | Tra cứu online **7 năm** (FIG-LOAD-01) ≈ 1.8–3.1 triệu dòng (700–1,200 / ngày × 365 × 7, Suy luận) | Không lọc: `ORDER BY trade_code LIMIT` dùng index UNIQUE. `count(*)` và `ILIKE '%…%'` trên toàn bảng phải quét hết → thêm index trigram (`pg_trgm`) cho `trades.trade_code`, `lots.lot_code`; đo bằng load test LAB-5, nếu `count` vẫn chậm thì dùng số ước lượng cho 全期間 (Suy luận) |

## 3. Sequence

Không vẽ: màn chỉ có một request đọc (API-1), không nhiều bước.

## 4. Prototype khác thiết kế

Gap chung (401, toast, 404, `MSG-C-308`, focus lỗi) ở _common §6.6, không lặp lại.

| # | Thiết kế | Prototype LAB-2 | Loại · nguồn | Việc LAB-5 |
|---|---|---|---|---|
| P1 | Phân trang 100 dòng (item 22); 「全 N 件」 = tổng thật đếm ở server | `limit(1000)`, không phân trang; 「全 N 件」 = số dòng nhận được → khi bị cắt vẫn báo 「全 1000 件」, không nói là thiếu. Ngày cao điểm có **1,200** giao dịch nên **ngay cả lọc mặc định hôm nay** cũng mất 200 dòng cuối | Suy luận (FIG-LOAD-01 p.52, NFR-PERF-01 p.50, _common §3 R1); ghi chú review đã biết — người dùng duyệt 2026-11-28 (#12) | Thêm `page`, `total` ở API-1; thêm item 22 |
| P2 | Bộ lọc và trang nằm trên URL → quay lại từ SC-TRD-04 / SC-LOT-03 giữ nguyên | Bộ lọc ở `useState` của `trade-list.tsx:25` → rời màn rồi quay lại là về mặc định | _common §3 — người dùng duyệt 2026-11-28 (#14) | Đồng bộ bộ lọc với query string |
| P3 | Cột 数量 / 単価 / 金額 hiện **giá trị hiệu lực** (gốc + đính chính đã duyệt), khớp SC-TRD-04 và đối soát | Hiện giá trị gốc `qty`, `unit_price_jpy`, `amount_jpy` của bảng `trades` → sau khi đính chính được duyệt, danh sách lệch với số dùng để đối soát | Suy luận (FR-CORR-02 p.40; data-model: `trade_effective` dùng cho đối soát, báo cáo) — người dùng duyệt 2026-11-28 (#13) | Đọc từ `trade_effective` |
| P4 | Item 3, 4: tối đa 30 ký tự ở màn; ký tự ngoài chữ / số / `-` báo lỗi A | Ô không giới hạn; API cắt 30 ký tự và **bỏ ngầm** ký tự lạ (vd. gõ `T261128 0001` thành tìm `T2611280001`, ra 0 dòng không giải thích) | _common §4 (giới hạn server kiểm thì màn cũng kiểm) | `maxLength=30` + kiểm ký tự |
| P5 | Ô chữ gửi sau khi ngừng gõ 300 ms | Mỗi phím gõ một request | Suy luận (NFR-PERF-01, 60 người dùng đồng thời FIG-LOAD-01) | Debounce |
| P6 | Index trigram cho tìm một phần khi 全期間 | Chưa có | Suy luận (NFR-PERF-01, 7 năm dữ liệu) | Migration + load test |
| P7 | Doc cũ `03_spec/ui/sc-trd-01-trade-list.md` (LAB-2, đã xóa 2026-11-28 — xem git history) ghi "Quay lại từ chi tiết thì bộ lọc vẫn giữ" | Code không giữ (xem P2) | Đối chiếu code | — (doc cũ đã xóa; làm P2) |
| P8 | Item 6, 20: nhãn trạng thái theo FIG-012 p.39 — **確認待ち** (`pending`), **更正** (`correcting`) | Hiện **確定待ち / 訂正中** (`src/lib/status/status-display.ts:19, 22`) | Trích FIG-012 p.39 — người dùng duyệt 2026-11-28 (quyết định A); data-model G12 | Đổi nhãn hiển thị (enum không đổi), cùng việc SC-TRD-04 P18 |

Câu hỏi KH ảnh hưởng màn này: Q08 (người dùng bên ngoài có xem danh sách không), Q09 (3) (ACT-04 là người mua), Q11 (1) (trạng thái 確認待ち).
