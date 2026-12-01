# SC-LOT-03 ロット詳細 · Chi tiết lô (gồm thẩm định) — Screen spec

Quy ước chung (kiểm quyền, form, hộp thoại, lỗi và thông báo): [../_common.md](../_common.md). Mã message `MSG-…`: [../_messages.md](../_messages.md). Xử lý phía server, API: [detail-design.md](detail-design.md). Hình màn hình ở §2 (chụp từ [assets/wireframe.html](assets/wireframe.html)); số trên hình = cột **No** của §3.

**Loại · nguồn:** Trích = RFP nói thẳng · Suy luận = rút ra từ RFP · Giả định = RFP không nói, team chốt (mã Q / P / GĐ, xem [PREMISE](../../PREMISE.md)).

**Màn ghép:** một URL, nhiều vùng, mỗi vùng do một role thao tác. Ai cũng xem được mọi vùng (trừ chi tiết giao dịch); nút và form chỉ hiện cho role phụ trách vùng đó. Giao diện ẩn nút chỉ để dễ dùng; hàm DB kiểm lại role và luật (_common §1).

## 1. Thông tin màn

| Mục | Nội dung |
|---|---|
| Mã · tên | SC-LOT-03 · ロット詳細 (Chi tiết lô, gồm khối thẩm định 目視評価結果) |
| URL | `/lots/{id}` (`id` = uuid của lô) |
| Role mở được | **001** Tiếp nhận, **002** Thẩm định, **003** Giao dịch, **004** Bàn giao (chỉ mở từ SC-DLV-02), **005** Đối soát. Role khác: theo _common §1 |
| Thiết bị | **Màn hiện trường** (cỡ chạm, _common §2): 001, 002, 004 dùng tablet; 003 ở bàn điều hành, 005 ở văn phòng dùng PC. Màn ≥ 1280px: vùng A và B đứng cạnh nhau; nhỏ hơn thì xếp dọc |
| Mục đích | Xem toàn bộ một lô ở một chỗ: 001 / 005 sửa thuộc tính lô có lý do; 002 ghi / sửa kết quả thẩm định; 003 công khai lô và bắt đầu bán; 003 / 004 xem số khả dụng và lịch sử điều chỉnh |
| Nguồn | FR-LOT-02, FR-LOT-03, FR-LOT-04 p.38 · TBL-ROLE-01 p.14 · BR-LOT-02 p.36 · FIG-011 p.37 · TBL-ATTACH-01 p.48 · Story E-LOT-02, E-LOT-03, E-LOT-05 (E-LOT-04 chưa có story chi tiết) · FT-LOT-04-01, FT-LOT-02-01, -02, FT-LOT-03-04, FT-LOT-05-03, FT-OPS-01-02 |
| Vào từ | Link mã lô ở SC-LOT-01, SC-TRD-01, SC-TRD-04 · sau khi lưu ở SC-LOT-02 · link 「ロットを見る」 ở SC-DLV-02 (004) |
| Đi tới | SC-LOT-01 (item 3) · SC-TRD-02 / SC-TRD-03 với lô chọn sẵn (item 28, 29) · SC-TRD-04 (mã giao dịch ở item 31, 33) |

## 2. Hình màn hình

Hình có 4 khung, xếp từ trên xuống:

1. **001 Tiếp nhận** mở một lô 公開 đã có 1 giao dịch, khối sửa lô (item 10) đang mở. 002 / 003 / 004 / 005 thấy các vùng xem giống khung này, khác ở nút và form (bảng "Ai thấy gì" dưới hình).
2. **002 Thẩm định**: chỉ phần khác — form thẩm định (item 20–23).
3. **003 Giao dịch**: chỉ phần khác — nút đầu trang (item 26, 28, 29) và bảng giao dịch đầy đủ (item 33).
4. Ba hộp thoại xác nhận: sửa lô (item 18, sau item 17), sửa thẩm định (item 25, sau item 23), công khai (item 27, sau item 26).

Số trong chấm đen = **No** ở §3. Khung nét đứt = chỉ hiện khi có điều kiện (ghi ở cột "Hiển thị / quyền" §3). Dữ liệu trên hình là dữ liệu mẫu hư cấu.

![SC-LOT-03 wireframe — màn của 001, phần khác của 002 và 003, ba hộp thoại xác nhận](assets/wireframe.png)

> Sửa hình: sửa `assets/wireframe.html` rồi chạy `python 04_prompts/artifact-generators/render-wireframes-png.py SC-LOT-03`.

**Ai thấy gì** (✓ thao tác được · 👁 chỉ xem · — không hiện):

| Vùng | 001 | 002 | 003 | 004 | 005 |
|---|---|---|---|---|---|
| A. Thông tin lô (item 1–9) | 👁 | 👁 | 👁 | 👁 | 👁 |
| A. Sửa lô (item 10–18) | ✓ | — | — | — | ✓ |
| Nút 一覧へ戻る (item 3) | ✓ | ✓ | ✓ | — | ✓ |
| B. Kết quả + lịch sử thẩm định (item 19, 24) | 👁 | 👁 | 👁 | 👁 | 👁 |
| B. Form thẩm định (item 20–25) | — | ✓ | — | — | — |
| C. Công khai, mở form bán (item 26–29) | — | — | ✓ | — | — |
| D. Số khả dụng + sổ số lượng (item 30, 31) | 👁 | 👁 | 👁 (mã GD có link) | 👁 | 👁 (mã GD có link) |
| E. Chứng từ (item 32) | 👁 | 👁 | 👁 | 👁 | 👁 |
| F. Giao dịch của lô: bảng đủ (item 33) / chỉ số lượng (item 34) | 34 | 34 | 33 | 34 | 33 |

## 3. Danh sách item

### A. ロット情報 · Thông tin lô và sửa lô

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 1 | ロットコード | Text (đậm) | — | — | `lots.lot_code`, dạng `L{yymmdd}-{nnnn}` | — | Mọi role mở được màn | Trích FR-LOT-01 p.38 |
| 2 | 状態 + ⓘ | Badge + ⓘ | — | — | `lots.status` → 受付 / 下見済 / 公開 / 確定 / 引渡し完了. ⓘ 「ロットの状態」: giải thích từng trạng thái, vd. 公開 「販売可能。この状態のロットだけ取引を登録・確定できます。」 | — | Mọi role | Trích FIG-011 p.37; nghĩa 公開: Giả định P-11 |
| 3 | 一覧へ戻る | Button (phụ) | — | — | — | — | 001, 002, 003, 005. **004 không thấy** (không mở được SC-LOT-01) | Quyết định screen-list §5 (4) |
| 4 | 業務日 | Text | — | — | `lots.business_date`, `YYYY-MM-DD` | — | Mọi role; không sửa được | Giả định P-30 |
| 5 | 品目 | Text | — | — | Tên mặt hàng; lô その他 → 「その他：{tên}」 | — | Mọi role | Trích FR-LOT-01; その他: Giả định Q16 |
| 6 | 卸売業者 | Text | — | — | `{mã} {tên}` của bên ACT-01 | — | Mọi role; không sửa được | Trích FR-LOT-01 |
| 7 | 荷主 | Text | — | — | `lots.shipper_name`; trống → 「—」 | — | Mọi role | Giả định Q22, P-19 |
| 8 | 初期数量 | Text | — | — | `{initial_qty} {kg / ケース}`, tối đa 2 số lẻ | — | Mọi role | Trích FR-LOT-01; đơn vị: Giả định Q07 |
| 9 | 受付 | Text | — | — | `{giờ JST YYYY/MM/DD H:mm}　{tên người nhập}` | — | Mọi role | Trích FR-LOT-01 (người, thời điểm) |
| 35 | Dòng ngày đã khóa | Text (khung xám) | — | — | Câu cố định `MSG-LOT03-31` | — | Mọi role, **chỉ khi** API-1 trả `dayLocked = true` | Trích BR-CLOSE-01 p.36; hiện như SC-TRD-04 item 10: Suy luận (review #23) |
| 10 | ロット情報を修正する（理由必須） | Khối gập | — | **Đóng** | — | — | **Chỉ 001, 005**; ẩn khi ngày của lô đã khóa (`dayLocked`, item 35) | Trích TBL-ROLE-01 p.14 (001), FR-LOT-04 p.38 (nghiệp vụ đối soát → 005); ẩn khi khóa: Suy luận (review #23) |
| 11 | 荷目 | Select | ○ | Nhóm hàng của mặt hàng hiện tại; lô その他 → 「その他（一覧にない品目）」 | Nhóm hàng có ít nhất một mặt hàng đang dùng (mặt hàng và nhóm đều `is_active`) hoặc là mặt hàng hiện tại của lô; xếp theo `sort_order`. Thêm 「選択してください」 đầu và 「その他（一覧にない品目）」 cuối (API-2) | Bỏ trống: câu khác mẫu — lỗi chung hiện dưới item 12 `MSG-C-102` (項目 = 品目) (màn) | Trong item 10 | Giả định Q22, Q16 cách B, GĐ5-(3) |
| 12 | 品目 | Select | ○ (khi item 11 ≠ その他) | Mặt hàng hiện tại | Mặt hàng thuộc nhóm ở item 11, cùng điều kiện lọc như item 11; mỗi dòng `{tên}（{kg / ケース}）`. Đổi item 11 → về 「選択してください」 | Mặt hàng đã ngừng (không phải mặt hàng hiện tại) → `MSG-LOT02-02` (DB). **Lô có giao dịch chưa hủy (kể cả 下書き; API-1 `unitLocked`)** mà chọn mặt hàng khác đơn vị → chữ đỏ dưới ô `MSG-LOT03-01` và không mở hộp thoại `MSG-LOT03-02` (màn + DB `UNIT_LOCKED`) | Trong item 10; ẩn khi item 11 = その他 | Giả định Q16; khóa đơn vị: Suy luận GĐ5-(3); tính cả 下書き: người dùng duyệt 2026-11-28 |
| 13 | 品目名（その他） | Text | ○ | Tên その他 hiện tại; trống nếu lô đang là mặt hàng chuẩn | Người dùng nhập; ⓘ `MSG-LOT02-04` | **≤ 50 ký tự** sau khi bỏ khoảng trắng đầu cuối (màn chặn gõ thêm; API; DB `app_lot_unit`). Bỏ trống: câu khác mẫu `MSG-C-101` (項目 = 品目名) (màn). Server: `MSG-LOT02-03` | Trong item 10; **chỉ khi item 11 = その他** | Giả định Q16 cách B |
| 14 | 単位 | Select | ○ | Đơn vị hiện tại của lô | Cố định: kg / ケース | Chỉ `kg` / `case` (API + DB). Lô đã có giao dịch mà đổi → như item 12 | Trong item 10; chỉ khi item 11 = その他 | Giả định Q07 |
| 15 | 荷主 | Text | — | `shipper_name` hiện tại; trống nếu chưa có | Người dùng nhập | **≤ 100 ký tự** sau khi bỏ khoảng trắng đầu cuối (màn chặn gõ thêm; API 400 `MSG-C-305`; DB `MSG-C-103` (項目 = 荷主, N = 100)). Trống = xóa chủ hàng | Trong item 10 | Không bắt buộc: R13; Giả định Q22, P-19; câu DB riêng: Suy luận — người dùng duyệt 2026-11-28 (#7, dùng chung với SC-LOT-02) |
| 16 | 初期数量（{đơn vị}） | Number (bàn phím số thập phân) | ○ | `initial_qty` hiện tại | Nhãn: đơn vị theo item 12 / 14 | > 0 và < 10,000,000,000; tối đa 2 số lẻ → `MSG-TRD02-01` / `MSG-C-105` / `MSG-TRD02-02` (màn khi rời ô; DB `app_clean_qty` → `MSG-LOT02-26`). Không nhỏ hơn số đã bán → `MSG-LOT03-04` (DB) | Trong item 10. **Lô đã có giao dịch** (≥ 1 giao dịch 確定 / 更正; **không tính 下書き và 取消**): ô khóa + dòng dưới ô `MSG-LOT03-03` | Trích FR-LOT-04; khóa khi có giao dịch: Suy luận GĐ5-(2), (3); không tính 下書き: Suy luận — người dùng duyệt 2026-11-28 (#9) |
| 17 | 修正を保存 | Button (canh phải) | — | Mờ | — | Kiểm item 11–16 | Trong item 10; **mờ tới khi có ô khác giá trị hiện tại** (item 12 / 13 / 14 / 15 / 16) | _common §4, §5 |
| 18 | Hộp thoại 「ロット情報を修正しますか」 | Dialog | — | — | `{mã lô}` + mỗi ô đổi một dòng `{tên ô}：{trước} → {sau}` (品目, 単位, 荷主, 初期数量; trống → 「（未入力）」) + `MSG-LOT03-05` | — | Mở từ item 17 | Trích FR-LOT-04 (reason, chủ thể, trước / sau) |
| 18a | 理由（履歴に残ります） | Textarea | ○ | Trống (focus sẵn) | Người dùng nhập | **≤ 500 ký tự** (màn chặn gõ thêm; API 400; DB `app_text_too_long`). Bỏ trống: câu khác mẫu — rời ô `MSG-C-107`, item 18b mờ (màn); server `MSG-LOT03-06` | Trong item 18 | Trích FR-LOT-04, TBL-ROLE-01 |
| 18b | 修正する | Button | — | Mờ khi item 18a trống | — | — | Trong item 18 | — |
| 18c | キャンセル | Button | — | — | — | — | Trong item 18 | — |

**Lịch sử sửa lô** (trước → sau + lý do của item 18) **không hiện trên màn này**: tra ở SC-AUD-01 (`audit_logs` `lot.update`). Để sau (LAB-5 cân nhắc). Suy luận — người dùng duyệt 2026-11-28 (#11).

### B. 目視評価結果 · Thẩm định

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 19 | Kết quả mới nhất + ⓘ | Badge + text | — | — | Lần ghi mới nhất: `{hạng}` `{ghi chú}` 「確認者 {tên}・{giờ JST}」. Chưa có → `MSG-LOT03-07`. ⓘ `MSG-LOT03-08` | — | Mọi role | Trích FR-LOT-02 p.38 (người xác nhận, thời điểm); chỉ truy vết: Giả định P-07 |
| 20 | 等級 | Nút chọn một (radio, nút to) | ○ | Hạng lần ghi mới nhất; chưa có → không nút nào chọn | Danh sách hạng **do chợ cấu hình** (đang dùng, theo thứ tự cấu hình). Dữ liệu mẫu: 特上 / 上 / 中 / 並 | Không có trong danh sách → `MSG-LOT03-09` (DB) | **Chỉ 002**; item 20–23 ẩn khi ngày của lô đã khóa (item 35) | Trích FR-LOT-02; hạng + cấu hình được: Giả định Q19 |
| 21 | 備考（任意） | Textarea | — | Ghi chú lần ghi mới nhất; chưa có → trống | Người dùng nhập | **≤ 500 ký tự** (màn chặn gõ thêm; API 400 `MSG-C-305`; DB `app_text_too_long`) | Chỉ 002 | Giả định Q19 |
| 22 | Nhắc bắt buộc lý do | Text (nhỏ) | — | — | Câu cố định `MSG-LOT03-10` | — | Chỉ 002; **chỉ khi lô đã có giao dịch** (như item 16) | Trích TBL-ROLE-01 p.14 |
| 23 | 評価を記録 / 評価を修正 | Button (chính, canh phải) | — | Mờ | Chưa có kết quả → 「評価を記録」; đã có → 「評価を修正」 | Kiểm item 20 | Chỉ 002; **mờ tới khi item 20 hoặc 21 khác lần ghi mới nhất** | _common §5 |
| 24 | Lịch sử thẩm định | Bảng | — | — | Mọi lần ghi, **cũ → mới**: No · 等級 · 備考 · 確認者 · 日時 (JST) | — | Mọi role; **chỉ khi có ≥ 2 lần ghi** | Trích FR-LOT-02 (truy ngược từng kết quả); thứ tự: R18 |
| 25 | Hộp thoại 「目視評価結果を記録しますか」 / 「目視評価結果を修正しますか」 | Dialog | — | — | `{mã lô}` · 「等級：{cũ} → {mới}」 (lần đầu chỉ `{mới}`) · 「備考：{…}」 nếu có · lô đang 受付 thêm `MSG-LOT03-11` · `MSG-LOT03-12` | — | Mở từ item 23 | Giả định Q13 (1) (ghi lần đầu → 下見済), P-07 |
| 25a | 理由（履歴に残ります） / 理由（任意・履歴に残ります） | Textarea | ○ khi lô đã có giao dịch | Trống (focus sẵn) | Người dùng nhập; lưu vào audit, không vào bảng lịch sử item 24 | **≤ 500 ký tự** (màn chặn gõ thêm; API 400; DB). Bắt buộc mà trống: câu khác mẫu — rời ô `MSG-C-107`, item 25b mờ (màn); server `MSG-LOT03-13` | Trong item 25. **Lần ghi đầu: không hiện.** Đã có kết quả, lô chưa có giao dịch: hiện, không bắt buộc. Lô đã có giao dịch: hiện, bắt buộc | Trích TBL-ROLE-01, E-LOT-02 AC-3; tùy chọn khi chưa giao dịch: Suy luận GĐ5-(2) |
| 25b | 記録する / 修正する | Button | — | Mờ khi item 25a bắt buộc mà trống | — | — | Trong item 25 | — |
| 25c | キャンセル | Button | — | — | — | — | Trong item 25 | — |

### C. 公開 · Công khai và mở form bán

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 26 | 公開する | Button (chính, đầu trang) | — | — | — | — | **Chỉ 003, khi lô 下見済** và ngày của lô chưa khóa | Trích FIG-011 (販売準備); người làm: Giả định Q13 (2) |
| 27 | Hộp thoại 「ロットを公開しますか」 | Dialog | — | — | `{mã lô}` + `MSG-LOT03-14` | — | Mở từ item 26; không có ô lý do | Giả định P-11 |
| 27a | 公開する | Button (focus sẵn) | — | — | — | — | Trong item 27 | — |
| 27b | キャンセル | Button | — | — | — | — | Trong item 27 | — |
| 28 | 相対取引を登録 | Link dạng nút (chính) | — | — | Tới `/trades/negotiated/new?lot={id}` | — | **Chỉ 003, khi lô 公開 và số khả dụng > 0** | Trích FR-AITAI-01 p.40; luồng chính ~90% |
| 29 | せり結果を登録 | Link dạng nút (phụ) | — | — | Tới `/trades/auction/new?lot={id}` | — | Như item 28 | Trích FR-SERI-01 p.40; Giả định P-10 |

### D. 利用可能数量と履歴 · Số khả dụng và sổ số lượng

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 30 | 利用可能数量 / 初期 + ⓘ | Text (số to) | — | — | `{available_qty} {đơn vị}` + 「/ 初期 {initial_qty} {đơn vị}」. ⓘ `MSG-LOT03-15` | — | Mọi role | Trích FR-LOT-03 p.38, BR-LOT-02 p.36 |
| 31 | Sổ số lượng | Bảng | — | — | `lot_qty_ledger`, **cũ → mới**: No · 日時 · 区分 (受付 / 取引確定 / 取引取消 / 訂正承認 / ロット修正) · 増減 (`+` / `-` + đơn vị) · 取引 (mã giao dịch gây ra, không có → 「—」) · 担当. Tổng cột 増減 = item 30 | — | Mọi role. **Mã giao dịch là link tới SC-TRD-04 chỉ với 003, 005**; 001, 002, 004 thấy mã dạng chữ. Dòng 訂正承認: 003, 005 có thêm link tới yêu cầu đính chính (SC-COR-02) | Trích BR-LOT-02, FT-LOT-03-04 (truy về giao dịch / yêu cầu đính chính); ADR-0004; thứ tự: R18 |

### E. 受入証憑 · Chứng từ tiếp nhận

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 32 | Danh sách chứng từ + ⓘ | Danh sách link | — | — | Chứng từ ghi lúc nhập lô (1–10 file, tên ≤ 200 ký tự, kiểm ở SC-LOT-02), xếp theo thứ tự tải: 📄 `{tên file}` (link mở / tải file qua `GET /api/attachments/{id}`, _common §7) + 「{người tải}・{giờ JST}」. Không có → `MSG-LOT03-16`. ⓘ `MSG-LOT02-07` | — | Mọi role xem / tải; **không ai thêm / xóa ở màn này** | Trích FR-LOT-01; lưu 7 năm: Giả định Q23 (TBL-ATTACH-01 p.48 và B.7 p.70 mâu thuẫn); Giả định Q21; xem / tải: FT-OPS-01-02, _common §7 (người dùng duyệt 2026-11-28 (#3)) |

### F. このロットの取引 · Giao dịch của lô

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 33 | Bảng giao dịch | Bảng | — | — | Tiêu đề 「このロットの取引（{n}件）」, n = mọi giao dịch kể cả 取消. Cột: No · 取引コード (link SC-TRD-04) · 種別 (相対 / せり) · 買い手 · 数量 · 金額 · 状態. Xếp theo mã giao dịch. Không có → `MSG-LOT03-17` | — | **Chỉ 003, 005** (role mở được giao dịch) | Giả định Q07 (một lô nhiều người mua); ẩn giá với role khác: quyết định review LAB-2 phase 5 |
| 34 | Số giao dịch | Text | — | — | `MSG-LOT03-18`, N = giao dịch chưa 取消 | — | **Chỉ 001, 002, 004**: không thấy giá, tiền, người mua | Như item 33 |

## 4. Event

Lỗi và thông báo hiện theo _common §6: lỗi nhập (A) dưới ô; lỗi nghiệp vụ (B) **trong hộp thoại** của vùng đang thao tác (§6.2, mọi thao tác ghi ở màn này đều qua hộp thoại); lỗi chung (C) theo §6.3; thành công (E) là toast. Màn này không có cảnh báo (D).

| No | Event | Xử lý | Kết quả / thông báo | API |
|---|---|---|---|---|
| 0 | Mở màn | Tải lô (mọi vùng). 001 / 005: tải thêm lựa chọn mặt hàng cho item 11, 12. Form sửa và form thẩm định lấy giá trị hiện tại (R19) | Đang tải: `MSG-C-001`. Lỗi tải, không có quyền, không tìm thấy: §5 | API-1, API-2 |
| 2 | Click ⓘ | Mở giải thích 5 trạng thái lô (tiếng Nhật) | — | — |
| 3 | Click | Về SC-LOT-01, giữ bộ lọc (_common §3) | — | — |
| 10 | Click | Mở / đóng khối sửa | — | — |
| 11 | Change | Cập nhật danh sách item 12; chọn その他 → ẩn item 12, hiện item 13, 14 | — | — |
| 12, 14 | Change | Lô đã có giao dịch mà đơn vị khác đơn vị hiện tại → chữ đỏ dưới ô (item 12). Cập nhật nhãn đơn vị item 16 | — | — |
| 11–16 | Rời ô / sửa | Kiểm ô đó (_common §4); bật / mờ item 17 theo có thay đổi hay không | Lỗi dưới ô | — |
| 17 | Click | Kiểm item 11–16. Đủ → mở item 18 | Thiếu / sai: lỗi dưới từng ô, focus ô lỗi đầu, không mở item 18 | — |
| 18b | Click / Enter | Lưu thay đổi kèm lý do | OK: toast `MSG-LOT03-19`, đóng item 18, tải lại lô (đổi số lượng → item 31 thêm dòng ロット修正). Lỗi (B / C): trong item 18 | API-3 |
| 18c / 25c / 27b | Click / Esc | Đóng hộp thoại, giữ dữ liệu đã nhập | — | — |
| 20, 21 | Click / Input | Bật / mờ item 23 | — | — |
| 23 | Click | Chưa chọn hạng → lỗi dưới item 20. Đủ → mở item 25 | `MSG-C-102` (項目 = 等級) | — |
| 25b | Click / Enter | Ghi một lần thẩm định mới (không ghi đè lần cũ) | OK: toast `MSG-LOT03-20`, tải lại: item 19 đổi, item 24 thêm dòng; lô 受付 → **下見済**. Lỗi: trong item 25 | API-4 |
| 26 | Click | Mở item 27 | — | — |
| 27a | Click / Enter | Chuyển lô 下見済 → 公開 | OK: toast `MSG-LOT03-21`, tải lại: item 26 mất, item 28, 29 hiện. Lỗi: trong item 27 | API-5 |
| 28 / 29 | Click | Sang SC-TRD-02 / SC-TRD-03, lô đã chọn sẵn | — | — |
| 31, 33 | Click mã giao dịch | Sang SC-TRD-04 (003, 005) | — | — |
| 31 | Click 訂正承認 | Sang SC-COR-02 của yêu cầu đính chính (003, 005) | — | — |
| 32 | Click tên file | Mở file ở tab mới (PDF / ảnh) hoặc tải về | Lỗi: khung đỏ đầu vùng E (_common §6.2) | API-6 |

**Sau lỗi 409** (`DAY_LOCKED`, `INVALID_STATUS`) trong hộp thoại: bấm キャンセル thì đóng và tải lại lô (API-1), để nút trên màn khớp trạng thái mới (vd. người khác đã công khai; 005 vừa khóa ngày → `dayLocked` thành `true`, các nút ghi ẩn). Suy luận — người dùng duyệt 2026-11-28 (#10).

Danh sách mã lỗi và câu báo: [detail-design §1](detail-design.md#1-api-màn-này-gọi).

## 5. Trạng thái màn

| Trạng thái | Khi nào | Màn hình |
|---|---|---|
| Đang tải | Mở màn, chờ API-1 | `MSG-C-001` thay cho nội dung |
| Lỗi tải | API-1 lỗi / mất mạng | _common §6.3 dòng "Lỗi khi tải". API-2 lỗi: khung đỏ + `MSG-C-308` trong item 10, các vùng khác vẫn hiện |
| Không tìm thấy | Mã lô không có / `id` sai dạng | Khung đỏ `MSG-TRD02-20` thay cho nội dung |
| Không có quyền | Role khác 001–005 | _common §1 |
| Mất mạng | Trình duyệt báo offline | Banner _common §7; khóa item 17, 23, 26 (thẩm định, sửa, công khai không làm offline: E-LOT-02 AC-4, P-22) |
| Đang gửi | Sau 18b / 25b / 27a | Khóa nút trong hộp thoại, chữ nút `MSG-C-002`, không đóng được |
| Lô đã có giao dịch | ≥ 1 giao dịch 確定 / 更正 (**không tính 下書き, 取消** — người dùng duyệt 2026-11-28 (#9)) | Item 16 khóa, item 12 / 14 không đổi đơn vị, item 22 hiện, item 25a bắt buộc |
| Lô chỉ có 下書き | Có giao dịch chưa hủy nhưng tất cả là 下書き | **Số lượng (item 16) và thẩm định (item 22, 25a)** như lô chưa có giao dịch (#9; nháp được kiểm lại số khả dụng khi xác nhận ở SC-TRD-04). **Đơn vị vẫn khóa** (item 12 / 14 → `MSG-LOT03-01`): nháp giữ số lượng / đơn giá theo đơn vị cũ (người dùng duyệt 2026-11-28) |
| Ngày nghiệp vụ của lô đã khóa | API-1 trả `dayLocked = true` | Dòng xám đầu trang `MSG-LOT03-31` (item 35); **ẩn** item 10 (sửa lô), item 20–23 (form thẩm định), item 26 (公開する). Vẫn xem mọi vùng; item 28, 29 theo `can.sell` (giao dịch mới ghi vào hôm nay). Ẩn nút chỉ để dễ dùng — hàm DB vẫn chặn `DAY_LOCKED` (BR-CLOSE-01 p.36, FT-STL-02-03); cần sửa thì 005 mở khóa kỳ ở SC-STL-01 trước (FT-STL-02-02). Suy luận — thống nhất với SC-TRD-04 (review #23) |

**Theo trạng thái lô (FIG-011):**

| Trạng thái lô | 001 / 005 | 002 | 003 | Ghi chú |
|---|---|---|---|---|
| 受付 | Sửa được (item 10) | 「評価を記録」; ghi xong → 下見済 | Không có nút | Chưa có giao dịch: sửa được số lượng, đơn vị |
| 下見済 | Sửa được | 「評価を修正」 (lý do tùy chọn) | **公開する** (item 26) | |
| 公開, còn số khả dụng | Sửa được; có giao dịch thì khóa số lượng, đơn vị | Sửa được; có giao dịch thì bắt lý do | **相対取引を登録 / せり結果を登録** (item 28, 29) | Giao dịch chỉ tạo / xác nhận được ở trạng thái này (P-11) |
| 確定 (số khả dụng = 0) | Như trên | Như trên | Không có nút | Tự chuyển khi bán hết; đính chính cộng lại → về 公開 (P-32) |
| 引渡し完了 | Như trên | Như trên | Không có nút | Tự chuyển khi mọi giao dịch giao xong |

Chuyển 公開 → 確定 → 引渡し完了 do hệ thống tự làm khi xác nhận / hủy giao dịch, duyệt đính chính, ghi bàn giao (`app_recompute_lot_status`), không có nút ở màn này.
