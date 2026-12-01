# SC-LOT-01 ロット一覧 · Danh sách lô — Detail design

Màn hình, item, event: [screen-spec.md](screen-spec.md). Quy ước API chung (dạng lỗi, HTTP, chỗ hiện lỗi): [../_common.md §6](../_common.md). Câu của mã `MSG-…`: [../_messages.md](../_messages.md). Bảng dữ liệu: [data-model D-LOT, D2](../../system/data-model.md). Quyết định nền: [ADR-0006](../../decisions/ADR-0006-offline-intake-and-delivery-on-tablet.md) (mất mạng).

Màn này chỉ đọc dữ liệu server. Thao tác ghi duy nhất là xử lý lô nhập lúc mất mạng (再送信, 破棄): dùng **API-4, API-5 định nghĩa ở [SC-LOT-02 detail-design §1](../SC-LOT-02-lot-intake/detail-design.md#1-api-màn-này-gọi)**, không lặp lại ở đây.

## 1. API màn này gọi

### API-1 · `GET /api/lots` — danh sách lô

| Mục | Nội dung |
|---|---|
| Role | 001, 002, 003, 005 (`LOT_LIST_ROLES`) |
| Request (query) | `date` = `YYYY-MM-DD` \| `all` (trống = hôm nay JST) · `status` ∈ received, previewed, public, confirmed, delivered · `item` = id mặt hàng (1–9 chữ số) \| `other` · `q` = một phần mã lô · **thiết kế:** `page` (≥ 1, mặc định 1) |
| Kiểm ở API | `date` là ngày có thật · `status`, `item` đúng dạng → sai: 400 `INVALID_INPUT` `MSG-C-305`. `q`: cắt khoảng trắng, **cắt còn 30 ký tự, bỏ ngầm** ký tự khác chữ / số / `-` (để giữ mẫu `ilike` an toàn) |
| Xử lý | Đọc thẳng bảng `lots` qua Supabase (RLS `read_lots`: nhân viên nội bộ đọc mọi lô), kèm `items`, `parties` (卸売業者), `appraisals`. Lọc: `business_date = date` (trừ `all`) · `status` · `item_id = item` hoặc `item_id is null` khi `other` · `lot_code ilike %q%`. Xếp `lot_code` tăng dần. **Prototype:** `limit 500`. **Thiết kế:** 100 dòng / trang + đếm tổng (`count: exact`) |
| Response 200 | `{ ok: true, data: { lots: [...], today, canCreate } }` · **thiết kế thêm:** `total`, `page`, `pageSize` |
| `lots[]` | `id, lot_code, business_date, status, initial_qty, available_qty, unit, other_item_name, shipper_name, received_at, item { code, name }, wholesaler { code, name }, appraisals [{ grade, id }]` — màn lấy hạng có `id` lớn nhất. **Thiết kế:** thêm `temp_code` (D2); thay `appraisals[]` bằng `latest_grade` tính ở server (không tải mọi lần thẩm định) |
| `today` | Ngày JST hôm nay (giá trị mặc định item 1) |
| `canCreate` | `true` khi người dùng có role 001 → hiện item 7 |
| Lỗi | 400 như trên · 401 / 403 (_common §6.5) · lỗi truy vấn → 500 `SERVER_ERROR`. Màn hiện theo _common §6.3 (lỗi tải: khung đỏ trên bảng + `MSG-C-308`) |
| Code | `src/app/api/lots/route.ts:14-36`, `src/lib/lots/lot-queries.ts` |

### API-2 · `GET /api/lots/options` — lựa chọn cho ô lọc 品目

Như [SC-LOT-02 API-1](../SC-LOT-02-lot-intake/detail-design.md#api-1--get-apilotsoptions--lựa-chọn-mặt-hàng-và-đơn-vị-bán-buôn). Màn này chỉ dùng `items[]` (mọi mặt hàng, kể cả ngừng dùng), bỏ qua `wholesalers[]`.

### Dữ liệu trên máy (không phải API)

Item 9 đọc IndexedDB của trình duyệt: các bản ghi lô nhập lúc mất mạng của người đang đăng nhập (trạng thái 未同期 / 送信中 / 同期エラー, câu báo lỗi cuối). Cấu trúc bản ghi và vòng trạng thái: [SC-LOT-02 detail-design §3.2](../SC-LOT-02-lot-intake/detail-design.md#32-nhập-lô-khi-mất-mạng-và-đồng-bộ).

## 2. Xử lý phía server

Không có hàm DB riêng: API-1 là truy vấn đọc, RLS bảo vệ (lớp 3 của _common §1 với thao tác đọc là RLS, không phải hàm nghiệp vụ).

| Bảng | API-1 | API-2 |
|---|---|---|
| `lots` | đọc (lọc, xếp, đếm) | — |
| `items`, `item_categories` | đọc (tên mặt hàng) | đọc |
| `parties` | đọc (tên 卸売業者) | đọc |
| `appraisals` | đọc (hạng mới nhất) | — |

**Hiệu năng (thiết kế):** index sẵn có `lots(business_date)`, `lots(status)`, `lot_code` UNIQUE. Lọc một ngày cao điểm 600 lô (FIG-LOAD-01 p.52) + phân trang 100 dòng đủ nhanh. Tìm `ilike %q%` trên **toàn kỳ** (`date=all`, 7 năm × ~350 lô / ngày ≈ 900 nghìn dòng) cần index trigram `lots(lot_code gin_trgm_ops)` (Suy luận, NFR-PERF-01 p.50).

## 3. Sequence

Không vẽ: mở màn là một lời gọi đọc (API-1) + một lời gọi lựa chọn (API-2), đọc IndexedDB song song. Luồng đồng bộ lô nhập lúc mất mạng (event 9, 15a): [architecture §3.3](../../system/architecture.md), [SC-LOT-02 detail-design §3.2](../SC-LOT-02-lot-intake/detail-design.md#32-nhập-lô-khi-mất-mạng-và-đồng-bộ).

## 4. Prototype khác thiết kế

| # | Thiết kế | Prototype LAB-2 | Loại · nguồn | Việc LAB-5 |
|---|---|---|---|---|
| L1 | 100 dòng / trang, 「全 N 件」 = tổng thật ở server | Tối đa 500 dòng, 「全 N 件」 = số dòng nhận được, **không báo khi bị cắt** — ngày cao điểm 600 lô sẽ mất 100 lô mà không ai biết | Suy luận (FIG-LOAD-01 p.52) — người dùng duyệt 2026-11-28 (#12) | Thêm `page`, `count: exact`, item 25 |
| L2 | Bộ lọc nằm trên URL (giữ khi tải lại trang, gửi link được) | Giữ bộ lọc nhờ route được giữ sống (React Activity, `screen-frame.tsx`); tải lại trang thì mất | Suy luận (_common §3 giữ bộ lọc) — người dùng duyệt 2026-11-28 (#14) | Đưa bộ lọc lên URL |
| L3 | Item 3: chặn gõ quá 30 ký tự, báo ký tự không hợp lệ, gửi sau 300 ms ngừng gõ | Không giới hạn ở màn; API **cắt và bỏ ngầm** ký tự; gửi request mỗi lần gõ | Suy luận (_common §4) | Thêm `maxLength`, kiểm ký tự, debounce |
| L4 | Item 8, 9–15, 27: banner mất mạng, khối lô trên máy, 再送信 / 修正 / 破棄 (破棄 có lý do ≤ 500, ghi audit); bản ghi quá 24 giờ hiện câu riêng `MSG-LOT02-31`, xử lý bằng nhập lại + 破棄 | Không có (mock) | ADR-0006, P-22; 再送信 / 修正 / 破棄: người dùng duyệt 2026-11-28 (#5); quá 24 giờ: quyết định C | Làm cùng SC-LOT-02 §3.2 |
| L5 | Item 17 có dòng 「仮番号 TMP-…」 cho lô nhập lúc mất mạng | Không có cột `temp_code` | data-model D2, G2; tiền tố `TMP-`: người dùng duyệt 2026-11-28 (#1) | Thêm cột + hiển thị |
| L6 | Item 19: lô その他 **chữ đậm** | Chữ màu cam (`text-amber-700`) — chỉ dựa vào màu | Suy luận (P-17 WCAG 2.1 AA, 1.4.1) — người dùng duyệt 2026-11-28 (#8) | Đổi kiểu chữ |
| L7 | 500 trả `message` `MSG-C-306` | `queryFailed` trả `{ ok: false, code: "SERVER_ERROR" }` **không có `message`** → màn hiện `MSG-C-307` (câu dành cho mất mạng) | _common §6.3 | Thêm `message` vào `queryFailed` (dùng chung mọi API đọc) |
| L8 | API trả `latest_grade` | Trả mọi lần thẩm định của mỗi lô, màn tự chọn | Suy luận (tải ít hơn khi 600 lô) | Đổi truy vấn |

Câu hỏi KH ảnh hưởng màn này: Q07 (đơn vị), Q13 (trạng thái lô), Q16 (その他), Q19 (hạng thẩm định).
