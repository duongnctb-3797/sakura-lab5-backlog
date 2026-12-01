# SC-TRD-01 取引一覧 · Danh sách giao dịch — Screen spec

Quy ước chung (kiểm quyền, danh sách, lỗi server): [../_common.md](../_common.md). Mã message `MSG-…`: [../_messages.md](../_messages.md). Xử lý phía server, API: [detail-design.md](detail-design.md). Hình màn hình ở §2 (chụp từ [assets/wireframe.html](assets/wireframe.html)); số trên hình = cột **No** của §3.

**Loại · nguồn:** Trích = RFP nói thẳng · Suy luận = rút ra từ RFP · Giả định = RFP không nói, team chốt (mã Q / P / GĐ, xem [PREMISE](../../PREMISE.md)).

## 1. Thông tin màn

| Mục | Nội dung |
|---|---|
| Mã · tên | SC-TRD-01 · 取引一覧 (Danh sách giao dịch) |
| URL | `/trades` · bộ lọc và trang nằm trên URL: `?date=&q=&lot=&kind=&status=&party=&page=` (_common §3; Suy luận — người dùng duyệt 2026-11-28 (#14)) |
| Role mở được | **003** Giao dịch (trang chủ sau đăng nhập, mục đầu menu của 003) · **005** Đối soát (chỉ xem). Role khác: theo _common §1 |
| Thiết bị | PC (bàn điều hành, văn phòng); không phải màn hiện trường |
| Mục đích | Tìm giao dịch thỏa thuận (相対) và kết quả đấu giá (せり) theo ngày nghiệp vụ để mở chi tiết; 003 bắt đầu nhập giao dịch từ đây; 005 tra lại bản ghi đấu giá sau đính chính (lọc 種別 = せり) |
| Nguồn | FT-TRD-01-01, FT-TRD-04-01 · Story E-TRD-01 AC-9, E-TRD-03 · p.16 (tìm lịch sử theo ngày nghiệp vụ) · FR-SERI-03 p.40 · FIG-012 p.39 · FIG-009 p.22 · NFR-PERF-01 p.50 · FIG-LOAD-01 p.52 |
| Vào từ | Đăng nhập (003) · menu 「取引一覧」 · nút 「一覧へ戻る」 ở SC-TRD-02 / SC-TRD-03 · SC-TRD-04 |
| Đi tới | SC-TRD-04 (bấm mã giao dịch) · SC-LOT-03 (bấm mã lô) · SC-TRD-02 · SC-TRD-03 |

## 2. Hình màn hình

Màn hình của 003, lọc mặc định ngày hôm nay, có 132 giao dịch (2 trang).

Số trong chấm đen = **No** ở §3; số trên tiêu đề cột = cột đó của bảng. Khung nét đứt = chỉ hiện khi có điều kiện (điều kiện ghi ở cột "Hiển thị / quyền" §3). Dữ liệu trên hình là dữ liệu mẫu hư cấu.

![SC-TRD-01 wireframe — danh sách giao dịch](assets/wireframe.png)

> Sửa hình: sửa `assets/wireframe.html` rồi chạy `python 04_prompts/artifact-generators/render-wireframes-png.py SC-TRD-01`.

## 3. Danh sách item

Ô lọc: đổi là lọc ngay, không có nút tìm. Ô chữ gửi sau khi ngừng gõ 300 ms (thiết kế). Đổi bộ lọc thì về trang 1. Giá trị mặc định dưới đây dùng khi URL không có bộ lọc; có thì lấy theo URL (event 0).

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 1 | 業務日 | Date | — | Ngày nghiệp vụ hôm nay (JST, API-1 trả `today`) | Lọc `business_date = ngày chọn` | Dạng `YYYY-MM-DD`, ngày có thật (chọn bằng lịch). Xóa trống → về hôm nay. Sai dạng (chỉ xảy ra khi sửa URL) → API 400 `MSG-C-305`, hiện như lỗi tải (_common §6.3). Kiểm: màn (ô date) + API (`isIsoDate`) | Luôn hiện; bị khóa khi item 2 được tick | Suy luận p.16, AC-9; hôm nay: Giả định P-30 |
| 2 | 全期間 | Checkbox | — | Bỏ tick | Tick → gửi `date=all`, bỏ lọc ngày | — | Luôn hiện | Suy luận (FR-SERI-03 p.40: tra lại bản ghi cũ) |
| 3 | 取引コード | Text, placeholder 「一部でも可」 | — | Trống | Lọc `trade_code` chứa chuỗi nhập, không phân biệt hoa thường | **≤ 30 ký tự** (màn chặn gõ thêm); chỉ chữ, số, `-` → `MSG-C-108` (lỗi A, _common §6.1), không lọc tới khi sửa. Kiểm: màn + API (`clean`: cắt 30 ký tự, **bỏ ngầm** ký tự khác) | Luôn hiện | Suy luận (AC-9) |
| 4 | ロットコード | Text, placeholder 「一部でも可」 | — | Trống | Lọc `lots.lot_code` chứa chuỗi nhập | Như item 3 | Luôn hiện | Trích AC-9 (lọc theo lô) |
| 5 | 種別 | Select | — | すべて | Cố định: すべて / 相対 / せり → `kind` | Chỉ giá trị trong danh sách; sai (sửa URL) → 400. Kiểm: API | Luôn hiện | Trích FIG-009 p.22; せり = tra cứu đấu giá: FT-TRD-04-01 |
| 6 | 状態 + ⓘ | Select | — | すべて | Cố định: すべて / 下書き / 確認待ち / 確定 / 取消 / 更正 → `status`. ⓘ 「取引の状態」: câu giải thích từng trạng thái (`TRADE_STATUS_HELP`); 確認待ち: 「使用しません（取引担当が自ら確定します）。」 | Như item 5 | Luôn hiện | Trích FIG-012 p.39; 確認待ち không dùng: Giả định Q11 (1) |
| 7 | 買い手 | Select | — | すべて | API-2 `buyers[]`: mọi bên ACT-02 / 03 / 04, kể cả bên đã hết hiệu lực (để tra lịch sử), xếp theo mã. Mỗi dòng `{mã} {tên}` → `party` | uuid; sai (sửa URL) → 400. Kiểm: API | Luôn hiện | Trích AC-9; không có ACT-01: Giả định Q09 (3) |
| 8 | 全 N 件 | Text (đậm) | — | `MSG-C-004` (N = 「…」) khi đang tải | N = `total` của API-1: **tổng số giao dịch khớp bộ lọc** (đếm ở server), không phải số dòng của trang | — | Luôn hiện | _common §3 (R1); tổng thật: người dùng duyệt 2026-11-28 (#12) |
| 9 | 相対取引を登録 | Button (chính) | — | — | → SC-TRD-02 | — | **Chỉ 003** (API-1 trả `canCreate`) | Trích FR-AITAI-01 p.40 |
| 10 | せり結果を登録 | Button (phụ) | — | — | → SC-TRD-03 | — | **Chỉ 003** | Trích FR-SERI-01 p.40 |
| 11 | Cột No | Số | — | — | Số thứ tự nối tiếp qua các trang: (trang − 1) × 100 + 1, 2… | — | Luôn hiện | _common §3 (R1) |
| 12 | Cột 取引コード | Link (gạch chân) | — | — | `trade_code` (`T{yymmdd}-{nnnn}`). Bảng xếp theo cột này tăng dần (cũ → mới) | — | Luôn hiện | _common §3 (R5, R8) |
| 13 | Cột 種別 | Text | — | — | `kind`: 相対 / せり | — | Luôn hiện | Trích FIG-009 p.22 |
| 14 | Cột ロット | Link | — | — | `lot.lot_code` → SC-LOT-03 | — | Luôn hiện | _common §3 (R8) |
| 15 | Cột 品目 | Text | — | — | `lot.item.name`; lô 「その他」 → 「その他：{other_item_name}」 | — | Luôn hiện | Giả định Q16 |
| 16 | Cột 買い手 | Text | — | — | `buyer.name` | — | Luôn hiện | Trích B.3 p.70 |
| 17 | Cột 数量 | Số (canh phải) | — | — | **Số lượng hiệu lực** `effective_qty` (gốc + đính chính đã duyệt) + đơn vị lô, tối đa 2 số lẻ: `40 kg`, `8 ケース` | — | Luôn hiện | Suy luận — người dùng duyệt 2026-11-28 (#13) (FR-CORR-02 p.40: đính chính không ghi đè; data-model `trade_effective`); đơn vị: Q07 |
| 18 | Cột 単価 | Số | — | — | `effective_unit_price_jpy`, dạng `¥1,800` | — | Luôn hiện | Như item 17 |
| 19 | Cột 金額 | Số | — | — | `effective_amount_jpy` = floor(số lượng × đơn giá) gốc + chênh lệch đính chính đã duyệt | — | Luôn hiện | Như item 17; làm tròn xuống: Suy luận (giống DB) |
| 20 | Cột 状態 | Badge | — | — | `status`: 下書き / 確定 / 取消 / 更正 (確認待ち không xuất hiện) | — | Luôn hiện | Trích FIG-012 p.39 (nhãn 確認待ち / 更正; prototype hiện 確定待ち / 訂正中 — detail-design P8, người dùng duyệt 2026-11-28) |
| 21 | Cột 確定日時 | Text | — | — | `confirmed_at` theo JST, dạng `2026/11/28 5:12`; nháp: 「—」 | — | Luôn hiện | Trích FR-SERI-02 p.40 (người, giờ xác nhận) |
| 22 | Phân trang 前へ · {p} / {tổng} ページ · 次へ | Link | — | Trang 1 | 100 dòng / trang; tổng trang = ⌈N / 100⌉ | — | Chỉ khi N > 100; 前へ mờ ở trang 1, 次へ mờ ở trang cuối | Suy luận — người dùng duyệt 2026-11-28 (#12) (FIG-LOAD-01 p.52: cao điểm 1,200 giao dịch / ngày; NFR-PERF-01 p.50) |
| 23 | Dòng chú thích | Text (nhỏ) | — | — | Câu cố định `MSG-TRD01-01` | — | Luôn hiện | — |

## 4. Event

| No | Event | Xử lý | Kết quả / thông báo | API |
|---|---|---|---|---|
| 0 | Mở màn | Đọc bộ lọc từ URL (không có → mặc định: hôm nay, còn lại すべて / trống). Tải danh sách trang 1 và danh sách người mua cho item 7 | Đang tải: `MSG-C-001` trong bảng. Lỗi tải: _common §6.3 (khung đỏ thay bảng + `MSG-C-308`). Không có dòng: `MSG-C-003` (対象 = 取引) | API-1, API-2 |
| 1, 5, 6, 7 | Change | Ghi bộ lọc lên URL, về trang 1, tải lại | Dữ liệu cũ giữ trên màn tới khi có kết quả mới | API-1 |
| 2 | Change | Tick: khóa item 1, `date=all`. Bỏ tick: dùng lại ngày ở item 1 | Như trên | API-1 |
| 3, 4 | Input | Kiểm ký tự; hợp lệ và ngừng gõ 300 ms → như event 1 | Ký tự không hợp lệ: lỗi dưới ô, không lọc | API-1 |
| 8 | — | Cập nhật theo kết quả mới nhất | — | — |
| 9 / 10 | Click | Sang SC-TRD-02 / SC-TRD-03 | — | — |
| 12 | Click | Mở SC-TRD-04. Quay lại (nút trình duyệt hoặc link) → bộ lọc và trang giữ nguyên nhờ URL | — | — |
| 14 | Click | Mở SC-LOT-03 của lô | — | — |
| 22 | Click | Sang trang trước / sau, giữ bộ lọc | — | API-1 |

Màn này chỉ đọc: không có lỗi nghiệp vụ (B) hay cảnh báo (D); lỗi chung theo _common §6.3. Mã lỗi API: [detail-design §1](detail-design.md#1-api-màn-này-gọi).

## 5. Trạng thái màn

| Trạng thái | Khi nào | Màn hình |
|---|---|---|
| Đang tải | Mở màn, đổi bộ lọc | Lần đầu: `MSG-C-001` trong bảng. Sau đó: giữ dữ liệu cũ, item 8 hiện `MSG-C-004` (N = 「…」) |
| Lỗi tải | API-1 lỗi / mất mạng / tham số URL sai (400) | _common §6.3 dòng "Lỗi khi tải" |
| Rỗng | Không có giao dịch khớp | Một dòng `MSG-C-003` (対象 = 取引); item 8 `MSG-C-004` (N = 0); không có item 22 |
| Nhiều trang | N > 100 | Hiện item 22 |
| Không có quyền | Role khác 003 / 005 | _common §1 |
| Chỉ xem | 005 | Không có item 9, 10 |
| Mất mạng | Trình duyệt báo offline | Banner _common §7; giữ dữ liệu đã tải (màn chỉ đọc) |
