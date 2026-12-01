# SC-TRD-02 相対取引登録 · Giao dịch thỏa thuận — Screen spec

Quy ước chung (kiểm quyền, form, hộp thoại, lỗi server): [../_common.md](../_common.md). Mã message `MSG-…`: [../_messages.md](../_messages.md). Xử lý phía server, API: [detail-design.md](detail-design.md). Hình màn hình ở §2 (chụp từ [assets/wireframe.html](assets/wireframe.html)); số trên hình = cột **No** của §3.

**Loại · nguồn:** Trích = RFP nói thẳng · Suy luận = rút ra từ RFP · Giả định = RFP không nói, team chốt (mã Q / P / GĐ, xem [PREMISE](../../PREMISE.md)).

## 1. Thông tin màn

| Mục | Nội dung |
|---|---|
| Mã · tên | SC-TRD-02 · 相対取引登録 (Giao dịch thỏa thuận) |
| URL | `/trades/negotiated/new` · `?lot={id}` chọn sẵn lô khi mở từ SC-LOT-03 |
| Role mở được | **003** Giao dịch. Role khác: theo _common §1 |
| Thiết bị | PC ở bàn điều hành (cỡ PC, không phải màn hiện trường) |
| Mục đích | 003 ghi một giao dịch thỏa thuận trực tiếp và xác nhận ngay, để kết quả được ghi một lần, có người chịu trách nhiệm. Luồng chính của chợ, khoảng 90% số giao dịch |
| Nguồn | FR-AITAI-01, -02 p.40 · FIG-009 p.22 · FIG-012 p.39 · BR-PERM-01, BR-LOT-02 p.36 · NFR-USE-01 p.50 · Story E-TRD-01 · FT-TRD-01-01→04 |
| Vào từ | Menu 「相対取引登録」 · nút 「相対取引を登録」 ở SC-TRD-01 · nút cùng tên ở SC-LOT-03 |
| Đi tới | SC-TRD-04 (sau khi lưu / xác nhận) · SC-TRD-01 (nút 一覧へ戻る) |

## 2. Hình màn hình

Hình trên: màn hình (người mua ACT-03 đã chọn). Hình dưới: hộp thoại xác nhận sau khi bấm item 11.

Số trong chấm đen = **No** ở §3. Khung nét đứt = chỉ hiện khi có điều kiện (điều kiện ghi ở cột "Hiển thị / quyền" §3). Dữ liệu trên hình là dữ liệu mẫu hư cấu.

![SC-TRD-02 wireframe — màn hình và hộp thoại xác nhận](assets/wireframe.png)

> Sửa hình: sửa `assets/wireframe.html` rồi chạy `python 04_prompts/artifact-generators/render-wireframes-png.py SC-TRD-02`.

## 3. Danh sách item

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 1 | ロット（公開中・残数量あり） | Select (tìm được bằng gõ) | ○ | 「選択してください」. Mở từ SC-LOT-03 (`?lot=`) và lô còn bán được → lô đó | Lô trạng thái **公開** còn số khả dụng > 0, mới nhất trước. Gõ mã lô / tên hàng → tìm ở server (API-1 `q`, tối đa 50 lô mỗi lần; nhiều hơn thì dòng nhỏ dưới ô `MSG-TRD02-31`). Mỗi dòng: `{mã lô} {mặt hàng}　残 {SL}{đơn vị}（{業務日}）` | — | Luôn hiện | Trích FR-AITAI-01; chỉ lô 公開: Giả định P-11; tìm ở server: Suy luận (FIG-LOAD-01 p.52 — 600 lô / ngày; detail-design P2) |
| 2 | 買い手 | Select | ○ | 「選択してください」 | Bên tham gia **ACT-02 仲卸 / ACT-03 売買参加者 / ACT-04 買出人**, xếp theo mã; không có ACT-01 卸売業者. Mỗi dòng: `{mã} {tên}（{loại}）`, loại = 仲卸（許可） / 売買参加者（承認） / 買出人（登録）; bên không hiệu lực hôm nay thêm 「※期限外」 (ngoài kỳ hiệu lực) hoặc 「※一時停止 / ※失効 / ※再審査」 | — | Luôn hiện | Trích p.13, B.2 p.70; ACT-01 không mua: Giả định Q09 (3) |
| 3 | Cảnh báo hiệu lực người mua | Text (đỏ) | — | — | Câu cố định `MSG-TRD02-06`; điều kiện: `status ≠ 有効` hoặc hôm nay ngoài `valid_from…valid_to` | — | Chỉ khi item 2 là bên không hiệu lực hôm nay | Trích BR-PERM-01; không vượt chặn: P-18 |
| 4 | 取引上限額 · 本日取引額 | Text + ⓘ | — | — | `MSG-TRD02-07`. A = tổng thành tiền hiệu lực các giao dịch 確定 / 更正 của người mua trong ngày nghiệp vụ hôm nay; B = hạn mức ngày. A + item 7 > B → thêm dòng vàng `MSG-TRD02-08` | — | Chỉ khi item 2 là **ACT-03 có hạn mức** | Trích p.13 (hạn mức ACT-03); cách tính và chỉ cảnh báo: Giả định Q10; hiện số đã mua: người dùng duyệt 2026-11-28 |
| 5 | 数量（{đơn vị}・残 {SL}） | Number (bàn phím số thập phân) | ○ | Trống | Nhãn: đơn vị và số còn lại của lô ở item 1 | > 0 và < 10,000,000,000; tối đa 2 số lẻ → `MSG-TRD02-01` / `MSG-C-105` / `MSG-TRD02-02`. Lớn hơn số còn lại của lô → báo khi rời ô `MSG-TRD02-03` (server vẫn kiểm lại lúc xác nhận). Kiểm: màn + DB (`app_clean_qty`, `confirm_trade`) | Luôn hiện | Trích FR-AITAI-01; đơn vị: Giả định Q07 |
| 6 | 単価（円／{đơn vị}） | Number (bàn phím số) | ○ | Trống | Nhãn: đơn vị của lô ở item 1 | Số nguyên 0…2,147,483,647 → `MSG-TRD02-04` / `MSG-TRD02-05`. Kiểm: màn + API (`tradeFields`) | Luôn hiện | Trích FR-AITAI-01 |
| 7 | 金額 | Text (chữ đậm) | — | `¥0` | = item 5 × item 6, làm tròn xuống tới yên; tính lại mỗi lần gõ | < 10^15 → `MSG-TRD02-18` (màn + DB `app_amount_too_large`) | Luôn hiện | Suy luận (giống cách tính ở DB) |
| 8 | 業務日 + dòng nhắc | Text (nhỏ) | — | Ngày JST hôm nay | `MSG-TRD02-09` | — | Luôn hiện; **không sửa được** | Giả định P-30, GĐ5-(6); Trích FR-AITAI-02 |
| 9 | 一覧へ戻る | Button (phụ) | — | — | — | — | Luôn hiện | — |
| 10 | 下書き保存 | Button (phụ) | — | — | — | Kiểm item 1, 2, 5, 6 | Luôn hiện | Trích FIG-012 (下書き) |
| 11 | 確定 | Button (chính, ngoài cùng phải) | — | — | — | Kiểm item 1, 2, 5, 6 | Luôn hiện | Trích FR-AITAI-01; 003 tự xác nhận: Giả định Q11 (1) |
| 12 | Hộp thoại xác nhận | Dialog | — | — | Tiêu đề 「取引を確定しますか」 hoặc 「下書きとして保存しますか」. Tóm tắt: 「相対　業務日 {日付}」 · ロット · 買い手 · 数量 · 単価 · 金額 (lấy từ item 1–8). Khi xác nhận thêm `MSG-TRD02-11` | — | Mở từ item 10 / 11 | _common §5 |
| 12a | 確定する / 保存する | Button (focus sẵn) | — | — | — | — | Trong item 12 | — |
| 12b | キャンセル | Button | — | — | — | — | Trong item 12 | — |

## 4. Event

| No | Event | Xử lý | Kết quả / thông báo | API |
|---|---|---|---|---|
| 0 | Mở màn | Tải danh sách lô và người mua. Form trống (_common §4); **sinh UUID làm `id` của giao dịch sẽ tạo** (_common §5, chống tạo trùng). Có `?lot=` và lô đó còn trong danh sách thì chọn sẵn item 1. Focus item 1 | Đang tải: `MSG-C-001`. Lỗi: thông báo đỏ + nút `MSG-C-308`. Không có lô nào: item 1 hiện `MSG-TRD02-10` | API-1 |
| 1 | Change | Cập nhật nhãn item 5, 6 theo đơn vị và số còn lại của lô | — | — |
| 1, 2, 5, 6 | Rời ô | Kiểm ô đó (_common §4) | Lỗi dưới ô / lỗi mất khi đã đúng | — |
| 2 | Change | Bên không hiệu lực hôm nay → hiện item 3. ACT-03 có hạn mức → hiện item 4 (số đã mua hôm nay lấy từ API-1) | — | — |
| 5, 6 | Input | Tính lại item 7; ACT-03 thì tính lại dòng vàng ở item 4 | — | — |
| 9 | Click | Về SC-TRD-01, không lưu, không hỏi | — | — |
| 10 | Click | Kiểm item 1, 2, 5, 6. Đủ → mở item 12 (lưu nháp) | Thiếu: lỗi dưới từng ô, không mở item 12 | — |
| 11 | Click / Enter trong form | Kiểm item 1, 2, 5, 6. Đủ → mở item 12 (xác nhận) | Như trên | — |
| 12a | Click / Enter (khi lưu nháp) | Tạo giao dịch trạng thái 下書き | OK: toast `MSG-TRD02-13` → SC-TRD-04. Lỗi: hiện trong item 12 | API-2 |
| 12a | Click / Enter (khi xác nhận) | Tạo nháp rồi xác nhận trong cùng một request | **OK:** toast `MSG-TRD02-12` → SC-TRD-04 (確定). **Vượt hạn mức ACT-03:** vẫn 確定; SC-TRD-04 khung vàng `MSG-TRD02-30`. **Bị từ chối lúc xác nhận** (người mua không hiệu lực, vượt số khả dụng, lô hết 公開, ngày đã khóa): nháp **giữ lại**; SC-TRD-04 của nháp, khung đỏ `MSG-TRD02-14` + `MSG-TRD02-15`. **Lỗi khi tạo nháp:** không tạo gì, lỗi hiện trong item 12 | API-2 |
| 12b | Click / Esc | Đóng item 12, giữ dữ liệu đã nhập | — | — |

Danh sách mã lỗi và câu báo: [detail-design §1](detail-design.md#1-api-màn-này-gọi).

## 5. Trạng thái màn

| Trạng thái | Khi nào | Màn hình |
|---|---|---|
| Đang tải | Mở màn, chờ API-1 | `MSG-C-001` thay cho form |
| Lỗi tải | API-1 lỗi / mất mạng | Thông báo đỏ + `MSG-C-308` |
| Rỗng | Không có lô 公開 còn số lượng | Form vẫn hiện; item 1 có chữ giải thích (event 0) |
| Không có quyền | Role khác 003 | _common §1 |
| Mất mạng | Trình duyệt báo offline | Banner _common §7; khóa item 10, 11 (xác nhận giao dịch không làm offline, ADR-0006) |
| Đang gửi | Sau 12a | Khóa nút trong item 12, không đóng được |
