# SC-TRD-03 せり結果登録 · Kết quả đấu giá — Detail design

Màn hình, item, event: [screen-spec.md](screen-spec.md). Quy ước API chung: [../_common.md §6](../_common.md). Câu của mã `MSG-…`: [../_messages.md](../_messages.md). Quyết định nền: [ADR-0005](../../decisions/ADR-0005-negotiated-and-auction-in-one-trade-table.md) (thỏa thuận và đấu giá chung bảng `trades`; đấu giá chỉ ghi kết quả cuối).

**Phần chung với SC-TRD-02** — API-1 `GET /api/trades/options`, API-2 `POST /api/trades`, hàm `create_trade_draft` / `confirm_trade`, bảng đọc / ghi, lỗi khi tạo nháp và khi xác nhận, cảnh báo hạn mức, xử lý đồng thời, sequence: **xem [SC-TRD-02 detail-design](../SC-TRD-02-negotiated-trade/detail-design.md)**. File này chỉ ghi phần khác.

## 1. API màn này gọi

### API-1 · `GET /api/trades/options`

Giống hệt SC-TRD-02 API-1, kể cả tìm lô ở server (`q`, `limit` 50, `lot`; không có trần 500 cố định — SC-TRD-02 P2). Không có tham số theo loại giao dịch.

### API-2 · `POST /api/trades` — chỗ khác khi `kind = auction`

| Mục | Nội dung |
|---|---|
| Request | `{ kind: "auction", lotId, buyerId, qty, unitPrice, auctionAt: "2026-11-27T20:40:00.000Z", confirm?: true }` + **thiết kế** `id` (UUID sinh khi mở form, chống tạo trùng — như SC-TRD-02 API-2, _common §5) — `auctionAt` = item 8 (giờ JST) đổi sang ISO 8601 UTC ở màn (`{nhập}:00+09:00` → `toISOString()`) |
| Kiểm dạng ở API | Thêm: `auctionAt` là `null` hoặc chuỗi đọc được bằng `Date.parse`; sai → 400 `INVALID_INPUT` `MSG-C-305` (`tradeFields`). API **không** kiểm bắt buộc / tương lai; việc đó ở hàm DB |
| Code | `src/lib/trades/trade-input.ts:13`, `src/components/trades/trade-entry-form.tsx:24-26` (đổi giờ JST) |

**Lỗi riêng của đấu giá** (khi tạo nháp; HTTP ≠ 200, không tạo gì; màn hiện trong hộp thoại item 13, _common §6.2):

| Code | HTTP | Câu báo | Khi nào |
|---|---|---|---|
| INVALID_INPUT | 422 | `MSG-TRD03-02` | `auctionAt` trống, hoặc muộn hơn giờ server + 5 phút |
| INVALID_INPUT | 422 | `MSG-TRD03-03` | **Thiết kế** (Suy luận — người dùng duyệt 2026-11-28 (#15)): `auctionAt` trước 00:00 JST của ngày nghiệp vụ hôm nay |

Các lỗi khác (FORBIDDEN, DAY_LOCKED, LOT_NOT_PUBLIC, BUYER_NOT_ALLOWED, lỗi xác nhận PARTY_INVALID, QTY_EXCEEDS…) và cảnh báo LIMIT_EXCEEDED: như SC-TRD-02 §1. Màn hiện đúng câu của server, không đổi theo loại.

## 2. Xử lý phía server — chỗ khác

### `create_trade_draft` (migration 0023)

Bước 3 trong [danh sách kiểm của SC-TRD-02](../SC-TRD-02-negotiated-trade/detail-design.md#2-xử-lý-phía-server) có hiệu lực với đấu giá: `app_auction_time_ok(kind, at)` (migration 0022) = `kind <> 'auction' OR (at IS NOT NULL AND at <= now() + 5 phút)`. Sai → `app_reject` `INVALID_INPUT` + audit `blocked`.

**Thiết kế thêm** (Suy luận — người dùng duyệt 2026-11-28 (#15)): thêm điều kiện `at >= (ngày nghiệp vụ)::timestamp AT TIME ZONE 'Asia/Tokyo'` (00:00 JST); sai → `INVALID_INPUT` `MSG-TRD03-03`. Ở màn này ngày nghiệp vụ = hôm nay. Lý do: ngày nghiệp vụ của giao dịch là hôm nay (P-30), nên giờ chốt đấu giá không thể thuộc ngày trước; prototype nhận cả giờ của tuần trước. **Không** trích được khung giờ từ RFP: bảng 02-07 p.18 coi 02:30–05:00 là cao điểm giao dịch, còn FIG-002 p.12 đặt ghi kết quả đấu giá lúc 06:30 — chính RFP ghi chú cần làm rõ khung nào là chuẩn. Mốc 00:00 JST là **Giả định** do người dùng chốt (#15), không phải trích p.18. ADR-0005 đã ghi đây là việc LAB-5. Hàm `update_trade_draft` (sửa nháp ở SC-TRD-04) dùng cùng `app_auction_time_ok`, truyền **ngày nghiệp vụ của nháp** (không đổi khi sửa), nên nháp của ngày trước chưa khóa vẫn sửa được với giờ của ngày đó.

Bước 8: ghi `trades.auction_at = at` (chỉ khi `kind = auction`; CHECK `trades_auction_at_kind` chặn giờ đấu giá trên giao dịch thỏa thuận). `audit_logs` `trade.create` lưu cả dòng giao dịch, gồm `auction_at`.

### `confirm_trade` (migration 0007)

Không khác: không kiểm lại giờ đấu giá; đấu giá đi qua đủ các kiểm của thỏa thuận (hiệu lực người thắng, số khả dụng, lô 公開, ngày chưa khóa, hạn mức ACT-03), không có đường tắt (ADR-0005).

### Dữ liệu FR-SERI-02 nằm ở đâu

| FR-SERI-02 p.40 cần | Cột |
|---|---|
| Người thắng | `trades.buyer_party_id` |
| Số lượng · đơn giá | `trades.qty` · `trades.unit_price_jpy` (sau đính chính: view `trade_effective`, FR-SERI-03) |
| Thời điểm | `trades.auction_at` (timestamptz, hiển thị JST) |
| Người xác nhận | `trades.confirmed_by` · `confirmed_at` |
| Loại | `trades.kind = 'auction'` |

**Không có** (Trích FR-SERI-01 p.40, SCOPE-OUT-02 p.25; Giả định P-10): API nhận ảnh / file, OCR, nhận dạng ký hiệu ra giá, bảng phiên đấu giá hay giá trả từng lượt.

## 3. Sequence

Như [SC-TRD-02 §3](../SC-TRD-02-negotiated-trade/detail-design.md#3-sequence--lưu--xác-nhận), với request mang `kind: "auction"` và `auctionAt`; lỗi giờ đấu giá dừng ở bước kiểm của `create_trade_draft` (không tạo nháp).

## 4. Prototype khác thiết kế

Gap P1–P3, P5, P6, P8 của [SC-TRD-02 §4](../SC-TRD-02-negotiated-trade/detail-design.md#4-prototype-khác-thiết-kế) áp y nguyên cho màn này (cùng component `trade-entry-form.tsx`). Gap chung ở _common §6.6. Chỉ riêng màn này:

| # | Thiết kế | Prototype LAB-2 | Loại · nguồn | Việc LAB-5 |
|---|---|---|---|---|
| A1 | Item 8 báo ngay khi rời ô nếu giờ ở tương lai | Màn chỉ kiểm trống; giờ tương lai chỉ biết sau khi bấm 確定 → 確定する (lỗi từ DB trong hộp thoại) | Suy luận (_common §4: giới hạn server kiểm thì màn cũng kiểm) | Thêm kiểm ở màn (`max` của ô + câu lỗi) |
| A2 | Giờ đấu giá không trước 00:00 JST của ngày nghiệp vụ hôm nay (màn + DB) | Nhận mọi giờ trong quá khứ (vd. tuần trước) trong khi `business_date` = hôm nay | Giả định — người dùng duyệt 2026-11-28 (#15); dựa trên P-30 (ngày nghiệp vụ = hôm nay). Khung giờ RFP chưa thống nhất (02-07 p.18 vs FIG-002 p.12, ghi chú dưới bảng p.18) nên không trích được; ADR-0005 "Mất / phải lo" | Sửa `app_auction_time_ok` (thêm tham số ngày nghiệp vụ) + kiểm ở màn |
| A3 | Item 2 và tóm tắt hộp thoại item 13 dùng nhãn **落札者**; nguồn và luật chọn như SC-TRD-02 | Nhãn 「買い手」 như SC-TRD-02 (`trade-entry-form.tsx` dùng chung) | Trích FR-SERI-02 p.40; Suy luận — người dùng duyệt 2026-11-28 (#16) | Nhãn theo `kind` trong form dùng chung |

Câu hỏi KH ảnh hưởng màn này: Q11 (1) (ai xác nhận kết quả đấu giá), Q09 (3), Q10 — như SC-TRD-02. Ngoài phạm vi: P-10.
