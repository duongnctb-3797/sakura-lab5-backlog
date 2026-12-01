# SC-LOT-01 ロット一覧 · Danh sách lô — Screen spec

Quy ước chung (kiểm quyền, danh sách, lỗi, mất mạng): [../_common.md](../_common.md). Mã message `MSG-…`: [../_messages.md](../_messages.md). Xử lý phía server, API: [detail-design.md](detail-design.md). Hình màn hình ở §2 (chụp từ [assets/wireframe.html](assets/wireframe.html)); số trên hình = cột **No** của §3.

**Loại · nguồn:** Trích = RFP nói thẳng · Suy luận = rút ra từ RFP · Giả định = RFP không nói, team chốt (mã Q / P / GĐ, xem [PREMISE](../../PREMISE.md)).

## 1. Thông tin màn

| Mục | Nội dung |
|---|---|
| Mã · tên | SC-LOT-01 · ロット一覧 (Danh sách lô) |
| URL | `/lots` · bộ lọc và trang nằm trên URL: `?date=&q=&item=&status=&page=` (Suy luận — người dùng duyệt 2026-11-28 (#14); _common §3) |
| Role mở được | **001** Tiếp nhận (trang chủ sau đăng nhập, mục đầu menu của 001) · **002** Thẩm định · **003** Giao dịch · **005** Đối soát (xem, chọn lô). 004 không mở được (mở SC-LOT-03 từ SC-DLV-02 — screen-list, quyết định 2026-11-18). Role khác: theo _common §1 |
| Thiết bị | Tablet ở khu tiếp nhận / xem hàng — **màn hiện trường** (_common §2). Tablet dọc (< 1024px): 荷主 dồn thành dòng nhỏ dưới 卸売業者 (tiêu đề 「卸売業者 / 荷主」), cột 業務日 ẩn khi đang lọc một ngày, để bảng vừa 800px |
| Mục đích | Tìm lô theo ngày nghiệp vụ, mã, mặt hàng, trạng thái để mở chi tiết; tìm lô 「その他」 cần sửa về mặt hàng chuẩn; 001 bắt đầu nhập lô từ đây và **thấy lô nhập lúc mất mạng chưa gửi được** để xử lý |
| Nguồn | FT-LOT-01-01 · Story E-LOT-01 (AC-4, AC-5) · FR-LOT-01 p.38 · FIG-011 p.37 · FIG-LOAD-01 p.52 · NFR-AVL-02 p.50 · 09-04 p.53 · ADR-0006 |
| Vào từ | Đăng nhập (001) · menu 「ロット一覧」 · nút 「一覧へ戻る」 ở SC-LOT-02 · sau khi lưu lô bằng số tạm ở SC-LOT-02 |
| Đi tới | SC-LOT-03 (bấm mã lô) · SC-LOT-02 (nút 受付登録, hoặc 「修正」 một lô lỗi đồng bộ) |

## 2. Hình màn hình

Hình 1: màn hình của 001 khi có mạng, lọc mặc định hôm nay, 128 lô (2 trang), trên máy còn 2 lô nhập lúc mất mạng (một chờ gửi, một lỗi đồng bộ). Hình 2: phần đầu màn khi mất mạng. Hình 3: hộp thoại 破棄 sau khi bấm item 15c.

Số trong chấm đen = **No** ở §3; số trên tiêu đề cột = cột đó của bảng. Khung nét đứt = chỉ hiện khi có điều kiện (điều kiện ghi ở cột "Hiển thị / quyền" §3). Dữ liệu trên hình là dữ liệu mẫu hư cấu.

![SC-LOT-01 wireframe — danh sách lô, mất mạng, hộp thoại 破棄](assets/wireframe.png)

> Sửa hình: sửa `assets/wireframe.html` rồi chạy `python 04_prompts/artifact-generators/render-wireframes-png.py SC-LOT-01`.

## 3. Danh sách item

Ô lọc: đổi là lọc ngay, không có nút tìm. Ô chữ gửi sau khi ngừng gõ 300 ms (thiết kế). Đổi bộ lọc thì về trang 1. Chữ trên màn tiếng Nhật; câu ghi "(Suy luận)" là câu mới của thiết kế, cần người đọc tiếng Nhật soát.

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 1 | 業務日 | Date | — | **Hôm nay (JST)**; có `?date=` → ngày đó | Lọc `lots.business_date` | Dạng `YYYY-MM-DD`, ngày có thật (chọn bằng lịch). Sai (sửa URL) → API 400 `MSG-C-305` hiện trên bảng. Kiểm: màn (ô date) + API (`isIsoDate`) | Luôn hiện; bị khóa khi item 2 được tick | Ngày nghiệp vụ = ngày tiếp nhận: Giả định P-30 |
| 2 | 全期間 | Checkbox | — | Bỏ tick | Tick = mọi ngày (`date=all`) | — | Luôn hiện | Suy luận (tìm lô ngày cũ, vd. lô その他 chưa sửa) |
| 3 | ロットコード | Text, placeholder 「一部でも検索できます」 | — | Trống | Tìm một phần `lot_code`, không phân biệt hoa thường | **≤ 30 ký tự** (màn chặn gõ thêm); chỉ chữ, số, `-` → `MSG-C-108`, không lọc tới khi sửa. Kiểm: màn + API (cắt 30 ký tự, bỏ ký tự khác) | Luôn hiện | Trích FT-LOT-01-01 (tìm theo mã lô) |
| 4 | 品目 | Select | — | すべて | すべて · 「その他（未登録品目）」 (= lô không có mặt hàng chuẩn, `item_id` null) · mọi mặt hàng kể cả đã ngừng dùng (để tìm lô cũ), xếp theo mã, hiện `{tên}` | Chỉ giá trị trong danh sách (id 1–9 chữ số hoặc `other`); sai (sửa URL) → 400. Kiểm: API | Luôn hiện | Trích FR-LOT-01 p.38 (品目); その他: Giả định Q16 cách B (AC-4) |
| 5 | 状態 + ⓘ | Select | — | すべて | すべて · 受付 · 下見済 · 公開 · 確定 · 引渡し完了. ⓘ 「ロットの状態」: mỗi trạng thái một câu (vd. 受付 「受付済み。目視評価（下見）の記録待ち。」) | Chỉ giá trị trong danh sách; sai (sửa URL) → 400. Kiểm: API | Luôn hiện | Trích FIG-011 p.37; điều kiện chuyển: Giả định Q13, P-11 |
| 6 | 全 N 件 | Text (đậm) | — | `MSG-C-004` (N = 「…」) khi đang tải | N = **tổng số lô khớp bộ lọc** (đếm ở server), không phải số dòng của trang. Không đếm lô ở item 9 | — | Luôn hiện | _common §3 (R1); tổng thật: người dùng duyệt 2026-11-28 (#12) |
| 7 | 受付登録 | Button (chính) | — | — | → SC-LOT-02 | — | **Chỉ 001** (API trả `canCreate`). Mất mạng vẫn bấm được | Trích FR-LOT-01 p.38 |
| 8 | Banner mất mạng | Text (khung) | — | — | `MSG-LOT01-01` (Suy luận) | — | Chỉ khi trình duyệt báo offline | ADR-0006; khác banner chung _common §7 vì màn này có 受付登録 làm được khi mất mạng |
| 9 | この端末の未同期ロット（{n}件） | Khối + bảng | — | — | Bản ghi trong **bộ nhớ máy này** (IndexedDB) do **người đang đăng nhập** ghi lúc mất mạng, chưa thành lô trên server; xếp theo giờ ghi (cũ → mới), cột No 1, 2…. Không theo bộ lọc item 1–5. Gửi thành công thì dòng biến mất và lô hiện ở bảng chính (item 17 có số tạm) | — | Chỉ khi máy có ≥ 1 bản ghi 未同期 / 送信中 / 同期エラー của người đang đăng nhập (thực tế chỉ 001) | Trích p.14 (仮番号作成), NFR-AVL-02 p.50; Giả định P-22; screen-list (hiện lô chưa đồng bộ / lỗi đồng bộ) |
| 10 | Cột 仮番号 | Text | — | — | Số tạm `TMP-{yymmdd}-{mã máy}-{nnn}` (SC-LOT-02 detail-design §3.2) | — | Trong item 9 | Giả định P-22, P-29; dạng số: Suy luận — người dùng duyệt 2026-11-28 (#1) |
| 11 | Cột 記録日時 | Text | — | — | Giờ ghi thật trên máy, JST, `2026/11/28 3:52` | — | Trong item 9 | Giả định P-30 (ngày nghiệp vụ theo giờ ghi) |
| 12 | Cột 品目 | Text | — | — | Tên mặt hàng; その他 → 「その他：{tên}」 | — | Trong item 9 | Giả định Q16 |
| 13 | Cột 初期数量 | Số | — | — | Số lượng + đơn vị, tối đa 2 số lẻ | — | Trong item 9 | Giả định Q07 |
| 14 | Cột 同期状態 | Badge + chữ | — | — | 未同期 (chờ gửi) · 送信中 · 同期エラー + dòng nhỏ: câu báo server nguyên văn (_common §6.4). Bản ghi ghi quá 24 giờ trước: câu `MSG-LOT02-31` (nói rõ lý do, bảo liên hệ 005); 再送信 / 修正 không qua được (giờ ghi gốc giữ nguyên) → 001 báo 005, nhập lại lô bằng SC-LOT-02 (item 7), rồi 破棄 bản ghi này (item 15c) | — | Trong item 9 | ADR-0006 quyết định 4; quá 24 giờ: người dùng duyệt 2026-11-28 (quyết định C) |
| 15 | Cột 操作 | Link | — | — | Dòng 同期エラー: item 15a, 15b, 15c. Dòng 未同期 / 送信中: 「—」 | — | Trong item 9 | Suy luận — người dùng duyệt 2026-11-28 (#5) (ADR-0006: người ghi xử lý lỗi đồng bộ) |
| 15a | 再送信 | Link | — | — | Đưa dòng về 未同期 và gửi ngay (dùng khi lỗi đã được xử lý ở chỗ khác, vd. 009 bật lại mặt hàng) | — | Dòng 同期エラー; mờ khi mất mạng | Suy luận — người dùng duyệt 2026-11-28 (#5) |
| 15b | 修正 | Link | — | — | → SC-LOT-02 `?temp={仮番号}` (điền sẵn, sửa rồi gửi lại) | — | Dòng 同期エラー | Suy luận — người dùng duyệt 2026-11-28 (#5) |
| 15c | 破棄 | Link | — | — | Mở item 27 | — | Dòng 同期エラー; mờ khi mất mạng | Suy luận — người dùng duyệt 2026-11-28 (#5) |
| 16 | Cột No | Số | — | — | 1, 2… nối tiếp qua các trang (trang 2 bắt đầu 101) | — | Luôn hiện | _common §3 (R1) |
| 17 | Cột ロットコード | Link (gạch chân) | — | — | `L{yymmdd}-{nnnn}` → SC-LOT-03. Lô nhập lúc mất mạng thêm dòng nhỏ 「仮番号 {TMP-…}」 (`lots.temp_code`) để đối chiếu với nhãn / phiếu đã ghi số tạm. Bảng xếp theo cột này tăng dần (cũ → mới) | — | Luôn hiện | Mã lô: Giả định P-29; dòng số tạm: Suy luận (data-model D2), tiền tố `TMP-`: người dùng duyệt 2026-11-28 (#1) |
| 18 | Cột 業務日 | Text | — | — | `lots.business_date`, `YYYY-MM-DD` | — | Luôn hiện; tablet dọc: ẩn khi lọc một ngày | Giả định P-30 |
| 19 | Cột 品目 | Text | — | — | Tên mặt hàng; lô その他 hiện 「その他：{tên}」 **chữ đậm** (đậm thay cho màu cam, không chỉ dựa vào màu — P-17) để thấy cần sửa về mặt hàng chuẩn | — | Luôn hiện | Giả định Q16 cách B; chữ đậm: Suy luận — người dùng duyệt 2026-11-28 (#8) |
| 20 | Cột 卸売業者 | Text | — | — | Tên bên ACT-01 của lô | — | Luôn hiện | Trích p.13 (ACT-01 tạo, bán lô) |
| 21 | Cột 荷主 | Text | — | — | `shipper_name`; trống → 「—」 | — | Luôn hiện; tablet dọc: dòng nhỏ dưới item 20 | Suy luận ASIS-01 p.27; không bắt buộc: Giả định Q22, P-19 |
| 22 | Cột 利用可能 / 初期数量 | Số (canh phải) | — | — | `{available_qty} / {initial_qty} {đơn vị}`, tối đa 2 số lẻ, vd. `80 / 120 kg` | — | Luôn hiện | Trích FR-LOT-03 p.38, BR-LOT-02 p.36; đơn vị: Giả định Q07 |
| 23 | Cột 状態 | Badge | — | — | 受付 / 下見済 / 公開 / 確定 / 引渡し完了 | — | Luôn hiện | Trích FIG-011 p.37 |
| 24 | Cột 評価 | Text | — | — | Hạng thẩm định **mới nhất** (特上 / 上 / 中 / 並); chưa có → 「未記録」 | — | Luôn hiện | Trích FR-LOT-02 p.38; hạng: Giả định Q19 |
| 25 | Phân trang 前へ · {p} / {tổng} ページ · 次へ | Link | — | Trang 1 | 100 dòng / trang | — | Chỉ khi N > 100; 前へ mờ ở trang 1, 次へ mờ ở trang cuối | Suy luận (FIG-LOAD-01 p.52: cao điểm 600 lô / ngày) — người dùng duyệt 2026-11-28 (#12) |
| 26 | Dòng chú thích | Text (nhỏ) | — | — | `MSG-LOT01-02` | — | Luôn hiện | — |
| 27 | Hộp thoại 破棄 | Dialog | — | — | Tiêu đề 「仮番号のロットを破棄しますか」 (Suy luận). Tóm tắt: 仮番号 (giờ ghi) · 卸売業者 · 品目 · 初期数量 · 受入証憑 {n}件 · `MSG-LOT01-04` (Suy luận) | — | Mở từ item 15c | _common §5 (thao tác cần lý do); 破棄 có lý do, ghi audit: Suy luận — người dùng duyệt 2026-11-28 (#5) |
| 27a | 破棄する | Button (focus sẵn) | — | — | — | Bị khóa tới khi item 27c có chữ | Trong item 27 | — |
| 27b | キャンセル | Button | — | — | — | — | Trong item 27 | — |
| 27c | 破棄理由 | Textarea | ○ | Trống | Gõ tự do, cắt khoảng trắng. Bản ghi quá 24 giờ đã nhập lại: lý do ghi giờ ghi thật của bản ghi này và mã lô mới (audit giữ cả nội dung bản ghi — SC-LOT-02 detail-design §3.2) | **≤ 500 ký tự** (màn chặn gõ thêm). Kiểm: màn + DB (`app_text_too_long` → `MSG-LOT01-06`) | Trong item 27 | _common §4, §5; nội dung lý do khi quá 24 giờ: người dùng duyệt 2026-11-28 (quyết định C) |

## 4. Event

| No | Event | Xử lý | Kết quả / thông báo | API |
|---|---|---|---|---|
| 0 | Mở màn | Đọc bộ lọc từ URL (không có → mặc định: hôm nay, còn lại すべて / trống). Tải danh sách trang 1 và lựa chọn cho item 4. Đọc bản ghi trên máy cho item 9 | Đang tải: `MSG-C-001` trong bảng. Lỗi tải: _common §6.3 (khung đỏ trên bảng + `MSG-C-308`). Không có dòng: `MSG-C-003` (対象 = ロット) | API-1, API-2 |
| 1, 4, 5 | Change | Ghi bộ lọc lên URL, về trang 1, tải lại | Dữ liệu cũ giữ trên màn tới khi có kết quả mới | API-1 |
| 2 | Change | Tick: khóa item 1, `date=all`. Bỏ tick: dùng lại ngày ở item 1 | Như trên | API-1 |
| 3 | Input | Kiểm ký tự; hợp lệ và ngừng gõ 300 ms → như event 1 | Ký tự không hợp lệ: lỗi dưới ô, không lọc | API-1 |
| 7 | Click | Sang SC-LOT-02 | — | — |
| 9 | Có mạng lại / mở màn khi có mạng | Bộ đồng bộ (chạy ở khung app) gửi lần lượt các bản ghi 未同期; item 14 cập nhật theo từng bản ghi. Thành công: bỏ dòng khỏi item 9, tải lại bảng | Toast `MSG-LOT01-03` (Suy luận). Bị từ chối: dòng chuyển 同期エラー + câu báo server (không toast — _common §6.1) | API-4 (SC-LOT-02) |
| 15a | Click | Đưa dòng về 未同期, gửi ngay | Như event 9 | API-4 (SC-LOT-02) |
| 15b | Click | Sang SC-LOT-02 `?temp=` (điền sẵn, sửa rồi gửi lại) | — | — |
| 15c | Click | Mở item 27, focus item 27c | — | — |
| 17 | Click | Mở SC-LOT-03. Quay lại → bộ lọc và trang giữ nguyên nhờ URL | — | — |
| 25 | Click | Sang trang trước / sau, giữ bộ lọc | — | API-1 |
| 27a | Click / Enter | Ghi việc bỏ vào audit, rồi xóa bản ghi và file khỏi máy | OK: toast `MSG-LOT01-05` (Suy luận), dòng biến mất. Lỗi: khung đỏ trong item 27, hộp thoại vẫn mở (_common §6.2) | API-5 (SC-LOT-02) |
| 27b | Click / Esc | Đóng item 27, không làm gì | — | — |
| 8 | Mạng đổi (online / offline) | Offline: hiện item 8, giữ dữ liệu đã tải, mờ item 15a, 15c, phân trang và ô lọc (không tải được). Online lại: ẩn item 8, tải lại, chạy đồng bộ | — | API-1 |

Danh sách mã lỗi: [detail-design §1](detail-design.md#1-api-màn-này-gọi).

## 5. Trạng thái màn

| Trạng thái | Khi nào | Màn hình |
|---|---|---|
| Đang tải | Mở màn, đổi bộ lọc | Lần đầu: `MSG-C-001` trong bảng. Sau đó: giữ dữ liệu cũ, item 6 hiện `MSG-C-004` (N = 「…」) |
| Lỗi tải | API-1 lỗi | _common §6.3 |
| Rỗng | Không có lô khớp | Một dòng `MSG-C-003` (対象 = ロット); item 6 `MSG-C-004` (N = 0); không có item 25 |
| Nhiều trang | N > 100 | Hiện item 25 |
| Có lô trên máy | Máy còn bản ghi của người đang đăng nhập | Hiện item 9 trên bảng chính |
| Không có quyền | Role khác 001 / 002 / 003 / 005 | _common §1 |
| Chỉ xem | 002, 003, 005 | Không có item 7 (và không có item 9) |
| Mất mạng | Trình duyệt báo offline | Item 8; giữ dữ liệu đã tải; item 7 vẫn dùng được (event 8) |
| Đang gửi | Sau 27a | Nút trong item 27 bị khóa, không đóng được |
