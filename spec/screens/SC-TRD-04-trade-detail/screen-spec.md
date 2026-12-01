# SC-TRD-04 取引詳細 · Chi tiết giao dịch — Screen spec

Quy ước chung (kiểm quyền, form, hộp thoại, hiển thị lỗi): [../_common.md](../_common.md). Mã message `MSG-…`: [../_messages.md](../_messages.md). Xử lý phía server, API: [detail-design.md](detail-design.md). Hình màn hình ở §2 (chụp từ [assets/wireframe.html](assets/wireframe.html)); số trên hình = cột **No** của §3.

**Loại · nguồn:** Trích = RFP nói thẳng · Suy luận = rút ra từ RFP (đề xuất của người viết, cần người dùng duyệt) · Giả định = RFP không nói, team chốt (mã Q / P / GĐ, xem [PREMISE](../../PREMISE.md)).

## 1. Thông tin màn

| Mục | Nội dung |
|---|---|
| Mã · tên | SC-TRD-04 · 取引詳細 (Chi tiết giao dịch) |
| URL | `/trades/{id}` |
| Role mở được | **003** Giao dịch (xem + sửa nháp, xác nhận, hủy, gửi đính chính) · **005** Đối soát (chỉ xem, **gửi được đính chính**). Role khác: _common §1 |
| Thiết bị | PC ở bàn điều hành (cỡ PC) |
| Mục đích | Một trang cho cả vòng đời một giao dịch (FIG-012): xem nội dung và trạng thái, ai làm gì lúc nào; 003 sửa nháp / xác nhận / hủy khi ngày chưa khóa; 003, 005 gửi đính chính khi giao dịch đã 確定 — kể cả ngày đã khóa (đường duy nhất sau khi khóa) |
| Nguồn | FIG-012 p.39 · FR-AITAI-01, -02, -03, FR-SERI-03, FR-CORR-01, -02, -03 p.40 · BR-CLOSE-01 p.36 · B.4 p.70 · FORM-CORR-01 p.76 · Story E-COR-01 · FT-TRD-01-03, FT-TRD-02-01, FT-TRD-04-02, FT-COR-01-01, FT-OPS-01-01 |
| Vào từ | SC-TRD-01 (bấm mã) · SC-LOT-03 (bảng giao dịch của lô) · sau khi lưu / xác nhận ở SC-TRD-02, SC-TRD-03 · SC-COR-01 / SC-COR-02 (link mã giao dịch) |
| Đi tới | SC-TRD-01 (item 6) · SC-LOT-03 (item 12) · SC-COR-02 (item 28, 29, 39; sau khi gửi đính chính) |
| Bố cục | Màn ghép nhiều vùng trên một URL: **A** đầu trang · **B** thông báo · **C** 取引内容 (trái) · **D** 下書きを修正 (phải, chỉ nháp) · **E** 履歴 (phải; dưới cùng khi có D) · **F** 訂正申請 · **G** hộp thoại |

## 2. Hình màn hình

Hình 1: giao dịch **確定** do 003 mở (mọi vùng có điều kiện vẽ nét đứt; 履歴 có lần sửa nháp trước khi xác nhận và các bước đính chính). Hình 2: giao dịch **下書き** vừa bị từ chối xác nhận ở SC-TRD-02 (khung đỏ, form sửa nháp). Hình 3: hộp thoại xác nhận (item 40) và lưu nháp (item 42). Hình 4: hộp thoại hủy (item 41) và gửi đính chính (item 43).

Số trong chấm đen = **No** ở §3. Khung nét đứt = chỉ hiện khi có điều kiện (cột "Hiển thị / quyền" §3). Số chỉ đánh một lần; vùng lặp lại ở hình khác không đánh số. Dữ liệu trên hình là dữ liệu mẫu hư cấu.

![SC-TRD-04 wireframe — giao dịch 確定, giao dịch 下書き, bốn hộp thoại](assets/wireframe.png)

> Sửa hình: sửa `assets/wireframe.html` rồi chạy `python 04_prompts/artifact-generators/render-wireframes-png.py SC-TRD-04`.

## 3. Danh sách item

Viết tắt điều kiện: **nháp** = trạng thái 下書き (hoặc 確認待ち — không dùng, Q11 (1)); **khóa** = ngày nghiệp vụ của giao dịch đã khóa sổ (`day_locks.locked`); **đã giao** = `引渡し済数量 > 0`. Câu lỗi khi bỏ trống theo mẫu _common §4, chỉ ghi khi khác mẫu. Lỗi từ server hiện theo _common §6.2 (cột "Kết quả" ở §4).

### A. Đầu trang

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 1 | 取引コード | Text (đậm) | — | — | `trade.trade_code` (`T{yymmdd}-{nnnn}`) | — | Luôn hiện | Trích FR-AITAI-01, 08-05 p.48 |
| 2 | 状態 | Badge | — | — | `trade.status` → 下書き / 確認待ち / 確定 / 取消 / 更正 (enum `draft` / `pending` / `confirmed` / `cancelled` / `correcting`) | — | Luôn hiện | Trích FIG-012 p.39 (nhãn); prototype hiện 確定待ち / 訂正中 (detail-design P18) — đổi theo RFP: người dùng duyệt 2026-11-28 |
| 3 | ⓘ 取引の状態 | Icon → popover | — | — | Câu giải thích từng trạng thái (`TRADE_STATUS_HELP`, chỉ tiếng Nhật) | — | Luôn hiện | _common §7 |
| 4 | 確定する | Button (chính) | — | — | — | — | **003** · nháp · chưa khóa. 005 không thấy | Trích FR-AITAI-01, -02; 003 tự xác nhận: Giả định Q11 (1); xác nhận nháp ở đây: GĐ5-(7) |
| 5 | 取り消す | Button (phụ) | — | — | — | — | **003** · trạng thái nháp hoặc 確定 · chưa khóa · chưa giao. Ẩn khi 更正 / 取消 / khóa / đã giao | Trích FR-AITAI-03; hủy cả 確定: Giả định Q11 (2); đã giao thì không hủy: Suy luận (0007) |
| 6 | 一覧へ戻る | Button (viền) | — | — | — | — | Luôn hiện | — |

### B. Thông báo

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 7 | Khung đỏ — xác nhận bị từ chối | Banner (đỏ) | — | — | Mang từ SC-TRD-02 / 03 (flash): `MSG-TRD02-14` + `MSG-TRD02-15` | — | Chỉ ngay sau khi lưu ở SC-TRD-02 / 03 mà xác nhận bị từ chối, **chỉ trong tab đó**. Mất khi bấm item 9, hoặc sau khi lưu nháp / xác nhận / hủy thành công (thiết kế) | _common §6.2; GĐ5-(7), P-18 |
| 8 | Khung vàng — cảnh báo | Banner (vàng) | — | — | `warnings[].message`, vd. `MSG-TRD02-30` | — | Sau khi xác nhận thành công mà có cảnh báo: mang từ SC-TRD-02 / 03, **hoặc** xác nhận bằng item 40a trên màn này (thiết kế, không dùng toast) | _common §6.1 D; Giả định Q10 |
| 9 | 閉じる | Link | — | — | — | — | Trong item 7, 8 | — |
| 10 | Dòng ngày đã khóa | Text (khung xám) | — | — | Câu cố định: 下書き → `MSG-TRD04-36`; trạng thái khác → `MSG-TRD04-01`. Nháp còn sót ở ngày đã khóa không xử lý ở màn này: SC-STL (bảng đối soát đếm nháp, `draft_trades`) xử lý | — | Khi khóa (mọi trạng thái). Khi đó item 4, 5 và vùng D ẩn | Trích BR-CLOSE-01, FR-CORR-03; câu cho nháp và xử lý ở SC-STL: Suy luận — người dùng duyệt 2026-11-28 (#18) |

### C. 取引内容

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 11 | 種別 | Text | — | — | `trade.kind` → 相対 / せり | — | Luôn hiện | Trích ADR-0005, C.5 p.73 |
| 12 | ロット | Link + text | — | — | `{lot.lot_code}`（link → SC-LOT-03）+ `lot.item.name`, hoặc 「その他：{lot.other_item_name}」 | — | Luôn hiện | Trích FR-AITAI-01 |
| 13 | 買い手 | Text | — | — | `{buyer.code} {buyer.name}（{loại}）`, loại: 仲卸（許可） / 売買参加者（承認） / 買出人… | — | Luôn hiện | Trích FR-AITAI-01; ba loại không gộp (p.18, p.62) |
| 14 | 数量 | Text | — | — | `trade.qty` + đơn vị — **giá trị gốc**, không đổi sau đính chính | — | Luôn hiện | Trích FR-CORR-02, B.4 |
| 15 | 単価 | Text | — | — | `trade.unit_price_jpy` (gốc) | — | Luôn hiện | Như item 14 |
| 16 | 金額 | Text | — | — | `trade.amount_jpy` = floor(数量 × 単価) (gốc) | — | Luôn hiện | Như item 14; làm tròn xuống: Suy luận (data-model D-TRADE) |
| 17 | 業務日 | Text | — | — | `trade.business_date` (`YYYY-MM-DD`) | — | Luôn hiện | Trích FR-AITAI-01; P-30 |
| 18 | せり時刻 | Text | — | — | `trade.auction_at`, giờ JST `YYYY/MM/DD H:mm` | — | Chỉ khi 種別 = せり | Trích FR-SERI-02 |
| 19 | 引渡し済数量 | Text | — | — | `trade.delivered_qty` + đơn vị | — | Luôn hiện | Trích FR-DEL-05 p.42 |
| 20 | 訂正反映後 | Text | — | — | `{effective.qty} × {effective.unit_price_jpy} = {effective.amount_jpy}` (view `trade_effective` = gốc + tổng chênh lệch đã duyệt) | — | Chỉ khi có ≥ 1 đính chính đã duyệt (item 29 có dòng) | Suy luận — người dùng duyệt 2026-11-28 (#19) (FR-CORR-02, ADR-0004: đối soát dùng giá trị hiệu lực) |

### D. 下書きを修正 (form sửa nháp, dùng chung form của SC-TRD-02 / 03)

Hiện khi: **003** · trạng thái **下書き** (không gồm 確認待ち) · chưa khóa. Lô **không đổi được** (không có ô lô). Dòng `MSG-C-005` đầu form.

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 21 | 買い手 | Select | ○ | Người mua hiện tại của nháp | Như SC-TRD-02 item 2 (API-2); cảnh báo hiệu lực và hạn mức như SC-TRD-02 item 3, 4 | Kiểm: màn + API (uuid) + DB (`update_trade_draft`: không tồn tại → NOT_FOUND, ACT-01 → BUYER_NOT_ALLOWED) | Trong vùng D | Như SC-TRD-02 item 2–4; sửa nháp: GĐ5-(7) |
| 22 | 数量（{đơn vị}・残 {SL}） | Number (thập phân) | ○ | Số lượng hiện tại của nháp | Nhãn: đơn vị + số còn lại của lô (khi lô còn 公開 và còn số) | Bỏ trống / ≤ 0 → `MSG-TRD02-01`. Tối đa 2 số lẻ → `MSG-C-105`. < 10,000,000,000 → `MSG-TRD02-02`. > số còn lại → `MSG-TRD02-03`. Kiểm: màn (thiết kế) + DB (`app_clean_qty` trong `update_trade_draft`; số còn lại kiểm lại ở `confirm_trade`) | Trong vùng D | Trích FR-AITAI-01; giới hạn: _common §4 |
| 23 | 単価（円／{đơn vị}） | Number | ○ | Đơn giá hiện tại của nháp | — | Bỏ trống / không nguyên / < 0 → `MSG-TRD02-04`. > 2,147,483,647 → `MSG-TRD02-05`. Kiểm: màn (max: thiết kế) + API (`tradeFields`) + DB | Trong vùng D | Trích FR-AITAI-01 |
| 24 | 金額 | Text (đậm) | — | Thành tiền hiện tại | = item 22 × item 23, làm tròn xuống tới yên; tính lại mỗi lần gõ | < 10^15 → `MSG-TRD02-18`. Kiểm: màn (thiết kế) + DB (`app_amount_too_large`) | Trong vùng D | Suy luận (giống DB) |
| 25 | せり時刻（JST） | Datetime | ○ | `auction_at` của nháp | — | Không được sau hiện tại quá 5 phút → `MSG-TRD03-02`. Không trước 00:00 JST của **ngày nghiệp vụ của nháp** → `MSG-TRD03-03`. Kiểm: màn (thiết kế) + API (ngày giờ hợp lệ) + DB (`app_auction_time_ok`) | Chỉ khi 種別 = せり | Trích FR-SERI-02; Giả định P-10; trong ngày nghiệp vụ: Suy luận — người dùng duyệt 2026-11-28 (#15, SC-TRD-03) |
| 26 | 業務日 + dòng nhắc | Text (nhỏ) | — | Ngày nghiệp vụ **của nháp** | `MSG-TRD04-02` (日付 = `trade.business_date`) | — | Trong vùng D; không sửa được | Giả định P-30, GĐ5-(6); Trích FR-AITAI-02; ngày của nháp: Suy luận — người dùng duyệt 2026-11-28 (#19) |
| 27 | 下書きを保存 | Button (chính, canh phải) | — | — | — | Kiểm item 21–25 | Trong vùng D | GĐ5-(7) |

### E. 履歴

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 28 | 履歴 | Bảng | — | — | Bảng `trade_events` (data-model D8), mỗi thao tác một dòng. Cột: No · 操作 · 担当 · 日時 · 変更内容 · 理由. Xếp cũ → mới (_common §3). 操作 theo `action` (một giá trị một nhãn): 登録（下書き） (`create`) · **下書き修正** (`edit_draft`) · 確定 (`confirm`) · 取消 (`cancel`, 理由 = lý do hủy) · **訂正申請** (`correction_request`) · **訂正再申請** (`correction_resubmit`) · **訂正差戻し** (`correction_return`) · **訂正承認** (`correction_approve`) · **訂正却下** (`correction_reject`) — 5 giá trị đính chính khớp `correction_events.action` (0025). 変更内容 = các trường đổi, trước → sau (`before_values` → `after_values`), vd. 「数量 40 kg → 38 kg」「単価 ¥1,750 → ¥1,800」; 理由 = `reason` (lý do / lời nhắn; sửa nháp không có). Dòng đính chính: tên thao tác là link → SC-COR-02 của yêu cầu (`correction_id`) | — | Luôn hiện, 003 và 005 như nhau. Có vùng D thì nằm dưới cùng, không thì ở cột phải | Trích FR-SERI-03 (trước / sau + lý do), FT-TRD-04-02, FR-AITAI-03 (lưu lịch sử hủy); bảng `trade_events`, dòng 下書き修正 và dòng đính chính: Suy luận — người dùng duyệt 2026-11-28 (#17, #19) |
| 29 | 訂正による変更（承認済み） | Bảng | — | — | `trade_adjustments`: No · 数量の差 · 金額の差 · 新単価 · 日時 · 申請 (link 「開く」 → SC-COR-02 của yêu cầu sinh ra dòng này) | — | Chỉ khi có ≥ 1 đính chính đã duyệt | Trích FR-CORR-02 (delta, truy về yêu cầu), B.4; cột 申請: Trích FR-CORR-02, người dùng duyệt 2026-11-28 (#19) |
| 30 | Dòng nhắc | Text (nhỏ) | — | — | Câu cố định `MSG-TRD04-03` | — | Chỉ khi trạng thái 確定 | Trích FR-CORR-01 |

### F. 訂正申請 (khối trong trang, không phải màn riêng — GĐ6-(5), R8)

Item 31–38 hiện khi: **003 hoặc 005** · trạng thái **確定** (khóa hay không đều được) · không có yêu cầu đang mở. Dòng `MSG-C-005` đầu khối.

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 31 | Dòng phạm vi + ⓘ | Text + ⓘ | — | — | `MSG-TRD04-04`; ⓘ `MSG-TRD04-05` | — | Trong khối | GĐ6-(6); E-COR-01 AC-5 |
| 32 | 現在 | Text | — | — | 「現在：{effective.qty} × {effective.unit_price_jpy} = {floor(tích)}」 (`trade_effective`) | — | Trong khối | Trích FR-CORR-02 |
| 33 | 訂正後の数量（{đơn vị}） | Number (thập phân) | ○ | Số lượng hiệu lực hiện tại | — | Bỏ trống / ≤ 0 → `MSG-TRD02-01`. Tối đa 2 số lẻ → `MSG-C-105`. < 10,000,000,000 → `MSG-TRD02-02`. Nhỏ hơn item 19 (引渡し済数量) → `MSG-TRD04-06`. Kiểm: màn (trừ > 0: thiết kế) + DB (`app_correction_input_error`) | Trong khối | Trích FR-CORR-01; ≥ đã giao: Suy luận (0030) |
| 34 | 訂正後の単価（円／{đơn vị}） | Number | ○ | Đơn giá hiệu lực hiện tại | — | Bỏ trống / không nguyên / < 0 → `MSG-TRD02-04`. > 2,147,483,647 → `MSG-TRD02-05`. Item 33 và 34 cùng bằng hiện tại → `MSG-TRD04-07` (dưới khối số). Kiểm: màn + API (`correctionFields`) + DB (`NO_CHANGE`) | Trong khối | Trích FR-CORR-01; chỉ số lượng + đơn giá: GĐ6-(6) |
| 35 | 訂正後の金額 | Text (đậm) | — | Thành tiền hiệu lực | = item 33 × item 34, làm tròn xuống tới yên | < 10^15 → `MSG-TRD02-18`. Kiểm: màn (thiết kế) + DB (`app_amount_too_large`) | Trong khối | Suy luận (giống DB) |
| 36 | 訂正理由 + ⓘ | Textarea | ○ | Trống | ⓘ `MSG-TRD04-08` | ≤ 500 ký tự (sau khi bỏ khoảng trắng hai đầu): màn chặn gõ quá 500 + API (`str(…, 500)` → 400 `MSG-C-305`) + DB (trống → `MSG-TRD04-09`) | Trong khối | Trích FR-CORR-01, FORM-CORR-01 p.76 (lý do bắt buộc), E-COR-01 AC-1 |
| 37 | 証憑（ファイル名）+ ⓘ | File (1 file) | ○ | Trống | Nút chọn file + 「選択中：{tên}（{cỡ}MB）」 + link 「削除」; ⓘ `MSG-TRD04-10`. Thiết kế: lưu file thật (data-model D1), tải lên và xem theo _common §7 | Bỏ trống → `MSG-C-102` (項目 = 証憑のファイル) (DB: `MSG-TRD04-11`). Riêng màn này: **1 file** (chọn lại = thay file). Cỡ ≤ 10MB, loại JPEG / PNG / HEIC / PDF: theo _common §7 → `MSG-LOT02-10`. Tên ≤ 200 ký tự: màn cắt còn 200 + API (`str(…, 200)` → 400) + DB (≤ 500) | Trong khối | Trích FR-CORR-01 (bằng chứng đính kèm); luôn bắt buộc: Suy luận từ FORM-CORR-01 p.76 (bắt buộc khi ảnh hưởng quyết toán / bàn giao; đính chính luôn đổi số lượng hoặc đơn giá nên luôn ảnh hưởng quyết toán) — GĐ6-(7); cỡ / loại: _common §7 (Giả định — người dùng duyệt 2026-11-28 (#2)) |
| 38 | 訂正を申請 | Button (chính, canh phải) | — | — | — | Kiểm item 33–37 | Trong khối | Trích E-COR-01 AC-1, AC-2 |
| 39 | Dòng yêu cầu đang mở | Text + badge + link | — | — | `MSG-TRD04-12` + trạng thái yêu cầu (承認待ち / 差戻し) + link 「訂正申請を開く」 → SC-COR-02 | — | Thay cho item 31–38 khi giao dịch có yêu cầu 承認待ち / 差戻し (trạng thái 更正). 003, 005 | Trích FIG-012 (更正); một yêu cầu mở / giao dịch, gửi lại ở SC-COR-02: GĐ6-(8) |

### G. Hộp thoại (_common §5)

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 40 | Hộp thoại xác nhận | Dialog | — | — | 「取引を確定しますか」. 「{mã}　{tên người mua}　{数量} × {単価} = {金額}」 + `MSG-TRD04-13` | — | Mở từ item 4 | Trích FR-AITAI-02 |
| 40a | 確定する | Button (focus sẵn) | — | — | Đang gửi: `MSG-C-002` | — | Trong item 40 | — |
| 40b | キャンセル | Button | — | — | — | — | Trong item 40 | — |
| 41 | Hộp thoại hủy | Dialog | — | — | 「取引を取り消しますか」. `MSG-TRD04-14` + khi 確定: `MSG-TRD04-15` (数量 = `effective.qty`) + `MSG-TRD04-16` | — | Mở từ item 5 | Trích FR-AITAI-03; số hoàn = số hiệu lực: khớp `cancel_trade` — người dùng duyệt 2026-11-28 (#19) |
| 41a | 理由（履歴に残ります） | Textarea (focus sẵn) | ○ | Trống | — | Bỏ trống → `MSG-C-107` (khi rời ô; item 41b mờ khi còn trống). ≤ 500 ký tự: màn chặn gõ quá 500 + API (`str` → 400 `MSG-C-305`). DB: trống → `MSG-TRD04-17` | Trong item 41 | Trích FR-AITAI-03 (kèm lý do); _common §5 |
| 41b | 取り消す | Button | — | — | — | Mờ khi item 41a trống | Trong item 41 | — |
| 41c | キャンセル | Button | — | — | — | — | Trong item 41 | — |
| 42 | Hộp thoại lưu nháp | Dialog | — | — | 「下書きとして保存しますか」. 「{相対／せり}　業務日 {trade.business_date}」 · 「ロット：{mã lô} {mặt hàng}」 (lô không còn trong danh sách bán: 「（変更なし）」) · 「買い手：{mã} {tên}」 · 「数量：…　単価：…　金額：…」 · せり thêm 「せり時刻：{…}（JST）」 | — | Mở từ item 27 | GĐ5-(7) |
| 42a | 保存する | Button (focus sẵn) | — | — | — | — | Trong item 42 | — |
| 42b | キャンセル | Button | — | — | — | — | Trong item 42 | — |
| 43 | Hộp thoại gửi đính chính | Dialog | — | — | 「訂正を申請しますか」. 「取引 {mã}」 · 「数量：a → b」 · 「単価：¥a → ¥b」 · 「金額：¥a → ¥b（差 ±¥d）」 · `MSG-TRD04-18` (a = giá trị hiệu lực) | — | Mở từ item 38 | Trích FR-CORR-01 (gốc không đổi trước khi duyệt), 08-05 (trước / sau) |
| 43a | 訂正を申請 | Button (focus sẵn) | — | — | — | — | Trong item 43 | — |
| 43b | キャンセル | Button | — | — | — | — | Trong item 43 | — |

## 4. Event

| No | Event | Xử lý | Kết quả / thông báo | API |
|---|---|---|---|---|
| 0 | Mở màn | Tải giao dịch (luôn dữ liệu mới, R19). Có vùng D thì tải thêm danh sách người mua / lô. Đọc flash của tab (item 7, 8) | Đang tải `MSG-C-001`. Lỗi tải: _common §6.3 (khung đỏ thay vùng dữ liệu + `MSG-C-308`). Không có: `MSG-TRD04-19` | API-1, API-2 |
| 3 | Click | Mở popover giải thích trạng thái | — | — |
| 4 | Click | Mở item 40 | — | — |
| 5 | Click | Mở item 41 | — | — |
| 6 | Click | Về SC-TRD-01, giữ bộ lọc (_common §3) | — | — |
| 9 | Click | Xóa flash của tab | Item 7 / 8 mất | — |
| 12 | Click | Mở SC-LOT-03 của lô | — | — |
| 21 | Change | Cảnh báo hiệu lực / hạn mức như SC-TRD-02 event 2 | — | — |
| 22, 23 | Input | Tính lại item 24 | — | — |
| 21–25 | Rời ô | Kiểm ô đó (_common §4) | Lỗi dưới ô | — |
| 27 | Click / Enter trong form | Kiểm item 21–25. Đủ → mở item 42 | Thiếu: lỗi dưới từng ô, focus ô lỗi đầu | — |
| 28, 29 | Click link | Mở SC-COR-02 của yêu cầu | — | — |
| 33, 34 | Input | Tính lại item 35 | — | — |
| 33–37 | Rời ô | Kiểm ô đó; 33 / 34 kiểm thêm "không đổi" | Lỗi dưới ô | — |
| 38 | Click / Enter trong khối | Kiểm item 33–37. Đủ → mở item 43 | Như event 27 | — |
| 39 | Click link | Mở SC-COR-02 của yêu cầu đang mở | — | — |
| 40a | Click / Enter | Xác nhận nháp | **OK:** toast `MSG-TRD04-20`, đóng hộp thoại, tải lại → trạng thái 確定, item 7 mất. Có cảnh báo hạn mức → item 8 (khung vàng, không toast). **Bị từ chối** (hết hiệu lực, vượt số khả dụng, lô hết 公開, ngày khóa, sai trạng thái): câu báo **trong hộp thoại**, nháp giữ nguyên | API-4 |
| 41a | Rời ô | Trống → lỗi dưới ô | `MSG-C-107` | — |
| 41b | Click | Hủy giao dịch | **OK:** toast `MSG-C-204` (対象 = 取引), tải lại → 取消, 履歴 có dòng 取消 + lý do; 確定 thì số hiệu lực trả về lô (SC-LOT-03 có dòng sổ 取引取消). **Lỗi** (ngày khóa, đã giao, sai trạng thái): trong hộp thoại | API-5 |
| 42a | Click / Enter | Lưu nháp đã sửa | **OK:** toast `MSG-C-202` (対象 = 下書き), tải lại, form lấy giá trị mới, item 7 mất (thiết kế). **Lỗi:** trong hộp thoại | API-3 |
| 43a | Click / Enter | Tạo yêu cầu đính chính | **OK:** toast `MSG-TRD04-21` → SC-COR-02 của yêu cầu mới; giao dịch thành 更正, số liệu gốc không đổi. **Lỗi:** trong hộp thoại | API-6 |
| 40b, 41c, 42b, 43b | Click / Esc | Đóng hộp thoại, giữ dữ liệu đã nhập ở form | — | — |

Mã lỗi, HTTP và câu báo từng API: [detail-design §1](detail-design.md#1-api-màn-này-gọi). Lỗi 401 / 403 / 500 / mất mạng: _common §6.3.

## 5. Trạng thái màn

**Theo trạng thái giao dịch và role** (✓ = hiện):

| Biến thể | Khi nào | 4 確定する | 5 取り消す | D sửa nháp | F khối 31–38 | 39 | Ghi chú |
|---|---|---|---|---|---|---|---|
| 下書き · 003 | Nháp, chưa khóa | ✓ | ✓ | ✓ | — | — | 履歴 nằm dưới D. Hình 2 |
| 下書き · 005 | Nháp | — | — | — | — | — | Chỉ xem |
| 下書き · khóa | Nháp của ngày đã khóa | — | — | — | — | — | Item 10 (`MSG-TRD04-36`); không xác nhận / hủy / sửa ở màn này, nháp còn sót do SC-STL xử lý (#18) |
| 確認待ち | Không dùng (Q11 (1)); nếu có dữ liệu | ✓ (003) | ✓ (003) | — | — | — | Như nháp nhưng không sửa |
| 確定 · 003 | Chưa khóa, chưa giao | — | ✓ | — | ✓ | — | Hình 1 |
| 確定 · đã giao | Đã giao ≥ 1 phần | — | — | — | ✓ | — | Hủy không được; sửa qua đính chính (item 33 ≥ đã giao) |
| 確定 · khóa | Ngày đã khóa | — | — | — | ✓ | — | Item 10; đính chính là đường duy nhất (E-COR-01 AC-5) |
| 確定 · 005 | Bất kỳ | — | — | — | ✓ | — | 005 không có nút nào ngoài item 6 nhưng gửi được đính chính |
| 更正 | Có yêu cầu 承認待ち / 差戻し | — | — | — | — | ✓ | Không hủy, không gửi yêu cầu thứ hai |
| 取消 | Đã hủy | — | — | — | — | — | Chỉ xem; 履歴 có dòng 取消 + lý do |

**Trạng thái màn hình:**

| Trạng thái | Khi nào | Màn hình |
|---|---|---|
| Đang tải | Mở màn, chờ API-1 (và API-2 cho vùng D) | `MSG-C-001` thay vùng tương ứng |
| Lỗi tải | API-1 / API-2 lỗi | _common §6.3: khung đỏ + `MSG-C-308` |
| Không tìm thấy | Mã không tồn tại **hoặc sai dạng** (người dùng duyệt 2026-11-28 (#19)) | `MSG-TRD04-19` + link về SC-TRD-01 |
| Không có quyền | Role khác 003, 005 | _common §1 |
| Mất mạng | Trình duyệt báo offline | Banner _common §7; khóa item 4, 5, 27, 38 |
| Đang gửi | Sau 40a / 41b / 42a / 43a | Khóa nút trong hộp thoại, nút chính `MSG-C-002`, không đóng được |
