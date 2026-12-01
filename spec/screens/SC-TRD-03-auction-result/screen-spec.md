# SC-TRD-03 せり結果登録 · Kết quả đấu giá — Screen spec

Quy ước chung (kiểm quyền, form, hộp thoại, lỗi và thông báo): [../_common.md](../_common.md). Mã message `MSG-…`: [../_messages.md](../_messages.md). Xử lý phía server, API: [detail-design.md](detail-design.md). Hình màn hình ở §2 (chụp từ [assets/wireframe.html](assets/wireframe.html)); số trên hình = cột **No** của §3.

Màn này dùng **cùng form** với [SC-TRD-02](../SC-TRD-02-negotiated-trade/screen-spec.md) (một component, `kind = auction`). Khác SC-TRD-02: loại giao dịch せり, thêm item 8 せり時刻, câu tóm tắt trong hộp thoại. Chỗ ghi "= SC-TRD-02 item n" là giống hệt, xem chi tiết ở đó.

**Loại · nguồn:** Trích = RFP nói thẳng · Suy luận = rút ra từ RFP · Giả định = RFP không nói, team chốt (mã Q / P / GĐ, xem [PREMISE](../../PREMISE.md)).

## 1. Thông tin màn

| Mục | Nội dung |
|---|---|
| Mã · tên | SC-TRD-03 · せり結果登録 (Kết quả đấu giá) |
| URL | `/trades/auction/new` · `?lot={id}` chọn sẵn lô khi mở từ SC-LOT-03 |
| Role mở được | **003** Giao dịch. Role khác: theo _common §1 |
| Thiết bị | PC ở bàn điều hành (cỡ PC, không phải màn hiện trường) |
| Mục đích | 003 ghi **kết quả cuối** của một phiên đấu giá (người thắng, số lượng, đơn giá, thời điểm) và xác nhận, để kết quả có người chịu trách nhiệm và vào đối soát ngày. Luồng phụ, khoảng 10% số giao dịch |
| Không làm | Điều hành phiên, nhận giá, chọn lô đi đấu giá (ngoài hệ thống, Giả định P-10) · OCR, đọc ảnh, nhận dạng ký hiệu ra giá viết tay (Trích FR-SERI-01 p.40, SCOPE-OUT-02 p.25) |
| Nguồn | FR-SERI-01, -02 p.40 · SCOPE-OUT-02 p.25 · FIG-009 p.22 · FIG-012 p.39 · BR-PERM-01, BR-LOT-02 p.36 · NFR-USE-01 p.50 · Story E-TRD-03 · FT-TRD-03-01, -02 |
| Vào từ | Menu 「せり結果登録」 · nút 「せり結果を登録」 ở SC-TRD-01 · nút cùng tên ở SC-LOT-03 |
| Đi tới | SC-TRD-04 (sau khi lưu / xác nhận) · SC-TRD-01 (nút 一覧へ戻る) |

## 2. Hình màn hình

Hình trên: màn hình (người mua ACT-03 đã chọn). Hình dưới: hộp thoại xác nhận sau khi bấm item 12.

Số trong chấm đen = **No** ở §3. Khung nét đứt = chỉ hiện khi có điều kiện (điều kiện ghi ở cột "Hiển thị / quyền" §3). Dữ liệu trên hình là dữ liệu mẫu hư cấu.

![SC-TRD-03 wireframe — màn hình và hộp thoại xác nhận](assets/wireframe.png)

> Sửa hình: sửa `assets/wireframe.html` rồi chạy `python 04_prompts/artifact-generators/render-wireframes-png.py SC-TRD-03`.

## 3. Danh sách item

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 1 | ロット（公開中・残数量あり） | Select (tìm được bằng gõ) | ○ | 「選択してください」. Có `?lot=` và lô còn bán được → lô đó | = SC-TRD-02 item 1 | — | Luôn hiện | Trích FR-SERI-02 p.40; chỉ lô 公開: Giả định P-11 |
| 2 | 落札者 | Select | ○ | 「選択してください」 | = SC-TRD-02 item 2 (cùng nguồn, cùng luật; lưu vào `trades.buyer_party_id`). Ở màn này là **người thắng đấu giá**, nên nhãn là 落札者 thay cho 買い手 | — | Luôn hiện | Trích FR-SERI-02 p.40 (落札者 = người thắng); nhãn: Suy luận — người dùng duyệt 2026-11-28 (#16); ACT-01 không mua: Giả định Q09 (3) |
| 3 | Cảnh báo hiệu lực người thắng | Text (đỏ) | — | — | `MSG-TRD03-04`; điều kiện = SC-TRD-02 item 3 | — | Chỉ khi item 2 là bên không hiệu lực hôm nay | Trích BR-PERM-01; P-18 |
| 4 | 取引上限額 · 本日取引額 | Text + ⓘ | — | — | = SC-TRD-02 item 4 | — | Chỉ khi item 2 là ACT-03 có hạn mức | Trích p.13; Giả định Q10 |
| 5 | 数量（{đơn vị}・残 {SL}） | Number (bàn phím số thập phân) | ○ | Trống | Nhãn: đơn vị và số còn lại của lô ở item 1 | > 0 và < 10,000,000,000; tối đa 2 số lẻ → `MSG-TRD02-01` / `MSG-C-105` / `MSG-TRD02-02`. Lớn hơn số còn lại → báo khi rời ô `MSG-TRD02-03` (server kiểm lại lúc xác nhận). Kiểm: màn + DB (`app_clean_qty`, `confirm_trade`) | Luôn hiện | Trích FR-SERI-02 p.40; đơn vị: Giả định Q07 |
| 6 | 単価（円／{đơn vị}） | Number (bàn phím số) | ○ | Trống | Nhãn: đơn vị của lô ở item 1 | Số nguyên 0…2,147,483,647 → `MSG-TRD02-04` / `MSG-TRD02-05`. Kiểm: màn + API (`tradeFields`) | Luôn hiện | Trích FR-SERI-02 p.40 |
| 7 | 金額 | Text (chữ đậm) | — | `¥0` | = item 5 × item 6, làm tròn xuống tới yên; tính lại mỗi lần gõ | < 10^15 → `MSG-TRD02-18` (màn + DB `app_amount_too_large`) | Luôn hiện | Suy luận (giống cách tính ở DB) |
| 8 | せり時刻（JST） | Ngày + giờ (tới phút) | ○ | **Giờ hiện tại theo JST** lúc mở màn, bất kể múi giờ của máy | Giá trị nhập hiểu là JST, gửi đi dạng ISO 8601 (`{nhập}:00+09:00`) → `trades.auction_at` | (a) Sau giờ hiện tại → `MSG-TRD03-01` (màn; DB cho lệch đồng hồ 5 phút rồi trả `MSG-TRD03-02`, câu này DB cũng trả khi trống). (b) Trước 00:00 JST của ngày nghiệp vụ hôm nay → `MSG-TRD03-03` (màn + DB). (c) Không đọc được thành ngày giờ → API 400 `MSG-C-305`. Kiểm: màn + API (`tradeFields`) + DB (`app_auction_time_ok`) | Luôn hiện | Trích FR-SERI-02 p.40 (thời điểm), múi giờ JST p.2; không ở tương lai: GĐ5 (migration 0022); (b): Suy luận p.18 (giao dịch 02:30–05:00 JST), P-30 — người dùng duyệt 2026-11-28 (#15) |
| 9 | 業務日 + dòng nhắc | Text (nhỏ) | — | Ngày JST hôm nay | `MSG-TRD03-05` | — | Luôn hiện; **không sửa được** | Giả định P-30, GĐ5-(6) |
| 10 | 一覧へ戻る | Button (phụ) | — | — | — | — | Luôn hiện | — |
| 11 | 下書き保存 | Button (phụ) | — | — | — | Kiểm item 1, 2, 5, 6, 8 | Luôn hiện | Trích FIG-012 p.39 (下書き) |
| 12 | 確定 | Button (chính, ngoài cùng phải) | — | — | — | Kiểm item 1, 2, 5, 6, 8 | Luôn hiện | Trích FR-SERI-02 p.40 (người xác nhận); 003 tự xác nhận: Giả định Q11 (1) |
| 13 | Hộp thoại xác nhận | Dialog | — | — | Tiêu đề 「取引を確定しますか」 / 「下書きとして保存しますか」. Tóm tắt (từ item 1–9): **せり** · 業務日 · ロット · 落札者 (#16) · 数量 · 単価 · 金額 · 「せり時刻：{YYYY-MM-DD HH:mm}（JST）」. Khi xác nhận thêm `MSG-TRD02-11` | — | Mở từ item 11 / 12 | _common §5 |
| 13a | 確定する / 保存する | Button (focus sẵn) | — | — | — | — | Trong item 13 | — |
| 13b | キャンセル | Button | — | — | — | — | Trong item 13 | — |

## 4. Event

Event giống SC-TRD-02 ghi "= SC-TRD-02 event …" (số item trong ngoặc là số của màn này).

| No | Event | Xử lý | Kết quả / thông báo | API |
|---|---|---|---|---|
| 0 | Mở màn | = SC-TRD-02 event 0; thêm: điền item 8 = giờ hiện tại JST | = SC-TRD-02 event 0 | API-1 |
| 1, 2, 5, 6 | Change / Input / Rời ô | = SC-TRD-02 event 1, 2, 5, 6 | — | — |
| 8 | Rời ô | Kiểm item 8: bỏ trống (_common §4), (a), (b) | Lỗi A dưới ô (_common §6.1) | — |
| 10 | Click | Về SC-TRD-01, không lưu, không hỏi | — | — |
| 11 | Click | Kiểm item 1, 2, 5, 6, 8. Đủ → mở item 13 (lưu nháp) | Thiếu / sai: lỗi dưới từng ô, focus ô lỗi đầu tiên, không mở item 13 | — |
| 12 | Click / Enter trong form | Như event 11, mở item 13 (xác nhận) | Như trên | — |
| 13a | Click / Enter (khi lưu nháp) | Tạo giao dịch せり trạng thái 下書き, gửi せり時刻 đổi từ JST sang ISO 8601 | = SC-TRD-02 event 12a (lưu nháp) | API-2 |
| 13a | Click / Enter (khi xác nhận) | Tạo nháp rồi xác nhận trong cùng một request | = SC-TRD-02 event 12a (xác nhận): OK → toast `MSG-TRD02-12` → SC-TRD-04; vượt hạn mức ACT-03 → khung vàng ở SC-TRD-04; bị từ chối lúc xác nhận → nháp giữ lại, khung đỏ ở SC-TRD-04 (_common §6.2). Lỗi khi tạo nháp, gồm lỗi せり時刻 của DB → khung đỏ **trong item 13** (_common §6.2) | API-2 |
| 13b | Click / Esc | Đóng item 13, giữ dữ liệu đã nhập | — | — |

Danh sách mã lỗi và câu báo: [detail-design §1](detail-design.md#1-api-màn-này-gọi) (phần riêng của đấu giá) và [SC-TRD-02 detail-design §1](../SC-TRD-02-negotiated-trade/detail-design.md#1-api-màn-này-gọi) (phần chung).

## 5. Trạng thái màn

= [SC-TRD-02 §5](../SC-TRD-02-negotiated-trade/screen-spec.md#5-trạng-thái-màn) (đang tải, lỗi tải, rỗng, không có quyền, mất mạng, đang gửi), với số item của màn này: mất mạng khóa item 11, 12; đang gửi khóa nút trong item 13.
