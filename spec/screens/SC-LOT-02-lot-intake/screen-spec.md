# SC-LOT-02 ロット受付登録 · Nhập lô — Screen spec

Quy ước chung (kiểm quyền, form, hộp thoại, lỗi, mất mạng): [../_common.md](../_common.md). Mã message `MSG-…`: [../_messages.md](../_messages.md). Xử lý phía server, API, đồng bộ: [detail-design.md](detail-design.md). Hình màn hình ở §2 (chụp từ [assets/wireframe.html](assets/wireframe.html)); số trên hình = cột **No** của §3.

**Loại · nguồn:** Trích = RFP nói thẳng · Suy luận = rút ra từ RFP · Giả định = RFP không nói, team chốt (mã Q / P / GĐ, xem [PREMISE](../../PREMISE.md)).

## 1. Thông tin màn

| Mục | Nội dung |
|---|---|
| Mã · tên | SC-LOT-02 · ロット受付登録 (Nhập lô) |
| URL | `/lots/new` · `?temp={仮番号}` mở lại một lô nhập lúc mất mạng bị lỗi đồng bộ, để sửa và gửi lại (từ SC-LOT-01) |
| Role mở được | **001** Tiếp nhận. Role khác: theo _common §1 |
| Thiết bị | Tablet ở khu tiếp nhận — **màn hiện trường** (_common §2: ô / nút ≥ 44px, chữ 16px, ô số mở bàn phím số) |
| Mục đích | 001 nhập lô vừa đến và nhận **mã lô ngay**, để lô được truy vết từ điểm đầu, không chép lại từ phiếu giấy. Mất mạng ngắn vẫn nhập được: máy cấp **số tạm**, có mạng lại thì tự gửi và nhận mã chính thức |
| Nguồn | FR-LOT-01 p.38 · TBL-ROLE-01 ROLE-INTAKE p.14 (仮番号作成) · ASIS-01 p.27 · p.16 (hiện trường ẩm, đeo găng, mạng chập chờn) · 08-04 TBL-ATTACH-01, 08-05 p.48 · NFR-USE-01, NFR-COMP-01, NFR-AVL-02 p.50 · 09-04 p.53 · Story E-LOT-01 · FT-LOT-01-02→05, FT-OPS-01-01, FT-OPS-02-02 · ADR-0006 |
| Vào từ | Menu 「ロット受付登録」 · nút 「受付登録」 ở SC-LOT-01 · nút 「修正」 của lô lỗi đồng bộ ở SC-LOT-01 (`?temp=`) |
| Đi tới | SC-LOT-03 của lô mới (có mạng) · SC-LOT-01 (lưu bằng số tạm, hoặc nút 一覧へ戻る) |

## 2. Hình màn hình

Hình 1: màn hình khi có mạng, mặt hàng chọn từ danh mục, đã chọn 2 file. Hình 2: hộp thoại xác nhận sau khi bấm item 12. Hình 3: màn hình khi mất mạng, chọn 「その他」 (item 4, 5 thay cho item 3). Hình 4: phần đầu màn khi mở lại một lô lỗi đồng bộ từ SC-LOT-01.

Số trong chấm đen = **No** ở §3. Khung nét đứt = chỉ hiện khi có điều kiện (điều kiện ghi ở cột "Hiển thị / quyền" §3). Dữ liệu trên hình là dữ liệu mẫu hư cấu.

![SC-LOT-02 wireframe — có mạng, hộp thoại xác nhận, mất mạng, sửa lô lỗi đồng bộ](assets/wireframe.png)

> Sửa hình: sửa `assets/wireframe.html` rồi chạy `python 04_prompts/artifact-generators/render-wireframes-png.py SC-LOT-02`.

## 3. Danh sách item

Không có ô ngày: ngày nghiệp vụ do hệ thống gán (có mạng: hôm nay JST; mất mạng: ngày JST lúc ghi trên máy — P-30). Chữ trên màn tiếng Nhật; câu ghi "(Suy luận)" là câu mới của thiết kế, cần người đọc tiếng Nhật soát.

| No | Item | Loại | Bắt buộc | Giá trị mặc định | Nguồn dữ liệu / công thức | Validation | Hiển thị / quyền | Loại · nguồn |
|---|---|---|---|---|---|---|---|---|
| 1 | 卸売業者 | Select | ○ | 「選択してください」. Mở bằng `?temp=` → giá trị đã lưu trên máy | Bên **ACT-01 卸売業者** đang hiệu lực hôm nay (`status = 有効`, hôm nay trong `valid_from…valid_to`), xếp theo mã. Mỗi dòng `{mã} {tên}` | Kiểm: màn + API (uuid, sai → 400) + DB (tồn tại, là 卸売業者 → không thì `MSG-LOT02-01`; còn hiệu lực ở ngày nghiệp vụ của lô → không thì `MSG-LOT02-25`) | Luôn hiện. Focus sẵn khi mở màn | Trích p.13 (ACT-01 tạo lô, bán lô); chỉ bên hiệu lực: Suy luận GĐ5-(4); DB kiểm hiệu lực: Suy luận — người dùng duyệt 2026-11-28 (#7) |
| 2 | 荷目 | Select | ○ | 「選択してください」 | Nhóm hàng **đang dùng** có ít nhất một mặt hàng đang dùng, xếp theo `sort_order`; cuối danh sách 「その他（一覧にない品目）」 | Khác mẫu: bỏ trống thì lỗi hiện **ở item 3** `MSG-C-102` (項目 = 品目) (item 3 bị khóa tới khi chọn nhóm) | Luôn hiện | Trích FR-LOT-01 p.38 (荷目); 荷目 = nhóm hàng: Giả định Q22; ẩn nhóm ngừng dùng: Giả định Q16 (AC-8) |
| 3 | 品目 | Select | ○ (trừ khi item 2 = その他) | 「選択してください」; bị khóa tới khi chọn item 2 | Mặt hàng **đang dùng** thuộc nhóm ở item 2, xếp theo mã. Mỗi dòng `{tên}（{đơn vị}）`, vd. 「マアジ（kg）」 | Kiểm: màn + API (số nguyên 1…2,147,483,647, sai → 400) + DB (mặt hàng và nhóm còn dùng → không thì `MSG-LOT02-02`) | Ẩn khi item 2 = その他 | Trích FR-LOT-01 p.38; ngừng dùng: Giả định Q16 |
| 4 | 品目名（その他） + ⓘ | Text | ○ | Trống | Gõ tự do, cắt khoảng trắng đầu cuối. ⓘ `MSG-LOT02-04` | **≤ 50 ký tự** sau khi cắt khoảng trắng (màn chặn gõ quá 50); chỉ khoảng trắng = trống. Kiểm: màn + DB (`app_lot_unit`: quá 50 → `MSG-LOT02-03`) | Chỉ khi item 2 = その他 | Giả định Q16 cách B (AC-4) |
| 5 | 単位 | Select | ○ | kg | Cố định: kg / ケース | Chỉ 2 giá trị. Kiểm: màn + DB (như item 4) | Chỉ khi item 2 = その他 | Giả định Q07, Q16 |
| 6 | 荷主 + ⓘ | Text | — | Trống | Gõ tự do, cắt khoảng trắng; trống → lưu null, màn khác hiện 「—」. ⓘ `MSG-LOT02-05` | **≤ 100 ký tự** (màn chặn gõ quá 100). Kiểm: màn + API (quá 100 → 400) + DB (`MSG-C-103`, 項目 = 荷主, N = 100) | Luôn hiện | Có ô: Suy luận ASIS-01 p.27, FIG-026 p.74 (受入票 「出荷者」); không bắt buộc: Giả định Q22, P-19 (R13); câu lỗi riêng: Suy luận — người dùng duyệt 2026-11-28 (#7) |
| 7 | 初期数量（{đơn vị}） | Number (bàn phím số thập phân) | ○ | Trống. Nhãn chưa có đơn vị tới khi chọn item 3 / 5 | Đơn vị = đơn vị của mặt hàng ở item 3, hoặc item 5 khi その他 | > 0 và < 10,000,000,000; **tối đa 2 số lẻ** → `MSG-TRD02-01` (khác mẫu: câu này cũng dùng khi bỏ trống) / `MSG-C-105` / `MSG-TRD02-02`. Kiểm: màn + API (số hữu hạn) + DB (`app_clean_qty`, cột `numeric(12,2)` → `MSG-LOT02-26`) | Luôn hiện | Trích FR-LOT-01 p.38; đơn vị theo mặt hàng: Giả định Q07; câu DB riêng cho số lượng: Suy luận — người dùng duyệt 2026-11-28 (#7) |
| 8 | 受入証憑（納品書など） + ⓘ · nút 「ファイルを選択」 | File (nhiều file; tablet cho chụp ảnh) | ○ | Chưa có file | Theo _common §7: chọn cộng dồn vào danh sách item 9; nhận JPEG / PNG / HEIC / PDF. ⓘ `MSG-LOT02-07` | Riêng màn này: **1–10 file**. Cỡ (≤ 10MB), loại, tên (≤ 200 ký tự): theo _common §7. Lỗi: 0 file → `MSG-LOT02-08` (khác mẫu); quá 10 file hoặc tên quá 200 → `MSG-LOT02-09` (file vượt không được thêm); quá 10MB / sai loại → `MSG-LOT02-10`. Kiểm: màn + API-3 (số, tên, cỡ, loại) + DB | Luôn hiện | Trích FR-LOT-01 p.38 (受入証憑, 必須証憑を保存); lưu 7 năm: Giả định Q23 (TBL-ATTACH-01 p.48 và B.7 p.70 mâu thuẫn); bắt buộc ≥ 1: Giả định Q21; loại nào bắt buộc: **tài liệu không nói** (Q21); cỡ / loại file: _common §7 (Giả định — người dùng duyệt 2026-11-28 (#2)) |
| 9 | 選択中：{n}件 + danh sách file | List | — | Ẩn | Mỗi dòng: `{tên file}（{cỡ}MB）` + link 「削除」 bỏ file đó khỏi danh sách | — | Khi có ≥ 1 file | _common §7; 削除 và cộng dồn: Suy luận — người dùng duyệt 2026-11-28 (#4) |
| 10 | Dòng nhắc cuối form | Text (nhỏ) | — | — | Có mạng: `MSG-LOT02-11`. Mất mạng: `MSG-LOT02-12` (Suy luận) | — | Luôn hiện, đổi câu theo trạng thái mạng | Giả định P-29, P-30; mất mạng: P-22 |
| 11 | 一覧へ戻る | Button (phụ) | — | — | → SC-LOT-01 | — | Luôn hiện | — |
| 12 | 受付登録 | Button (chính, ngoài cùng phải) | — | — | — | Kiểm item 1–8 | Luôn hiện | Trích FR-LOT-01 p.38 |
| 13 | Hộp thoại xác nhận | Dialog | — | — | Tiêu đề 「ロットを受け付けますか」. Tóm tắt: 卸売業者 · 品目 (その他: 「その他：{tên}」) · 荷主 (trống: 「（未入力）」) · 初期数量 + đơn vị · 受入証憑 {n}件 · `MSG-LOT02-13`. Mất mạng: dòng cuối thay bằng `MSG-LOT02-14` (Suy luận) | — | Mở từ item 12 | _common §5 |
| 13a | 受け付ける | Button (focus sẵn) | — | — | — | — | Trong item 13; đang gửi: `MSG-C-002` | — |
| 13b | キャンセル | Button | — | — | — | — | Trong item 13 | — |
| 14 | Banner mất mạng | Text (khung) | — | — | `MSG-LOT02-15` (Suy luận) | — | Chỉ khi trình duyệt báo offline; mất khi có mạng lại | ADR-0006, Giả định P-22; khác banner chung _common §7 vì màn này làm được khi mất mạng |
| 15 | Khung lỗi đồng bộ | Text (khung đỏ) | — | — | `MSG-LOT02-16` + `MSG-LOT02-17` (Suy luận). Câu báo server lấy nguyên văn từ lần đồng bộ lỗi (detail-design §1 API-4). Lỗi quá 24 giờ (`MSG-LOT02-31`): sửa rồi gửi vẫn bị từ chối vì giữ giờ ghi gốc → xử lý theo detail-design §3.2 (nhập lại bằng form thường, rồi 破棄 bản ghi cũ) | — | Chỉ khi mở bằng `?temp=` của lô **同期エラー** | ADR-0006 quyết định 4; _common §6.2 (khung đỏ đầu màn đích); quá 24 giờ: người dùng duyệt 2026-11-28 (quyết định C) |

## 4. Event

| No | Event | Xử lý | Kết quả / thông báo | API |
|---|---|---|---|---|
| 0 | Mở màn | Form trống (_common §4); **sinh UUID làm `id` của lô sẽ tạo** (_common §5, chống tạo trùng; cũng là `clientId` nếu phải lưu trên máy). Có mạng: tải lựa chọn item 1–3 và **lưu bản sao trên máy** (dùng khi mất mạng). Mất mạng: dùng bản sao đã lưu. Có `?temp=` và bản ghi đó có trên máy, của người đang đăng nhập, ở trạng thái 同期エラー → điền sẵn mọi ô từ bản ghi (dùng `clientId` của bản ghi, không sinh UUID mới), hiện item 15. Focus item 1 | Đang tải: `MSG-C-001` thay cho form. Lỗi tải: _common §6.3. Mất mạng mà chưa có bản sao: khung đỏ `MSG-LOT02-18` (Suy luận), không nhập được | API-1 |
| 2 | Change | Đổi nhóm: xóa item 3. Chọn その他: ẩn item 3, hiện item 4, 5 | — | — |
| 3, 5 | Change | Đổi đơn vị trên nhãn item 7 | — | — |
| 1, 3, 4, 7, 8 | Rời ô | Kiểm ô đó (_common §4) | Lỗi dưới ô (_common §6.1 A) / mất khi đúng | — |
| 8 | Chọn file | Kiểm từng file (cỡ, loại, tên); file hợp lệ cộng vào item 9, tối đa 10 | File không hợp lệ: lỗi dưới item 8, file đó không thêm | — |
| 9 | Click 削除 | Bỏ file khỏi danh sách, không hỏi (chưa ghi DB) | — | — |
| 11 | Click | Về SC-LOT-01, không lưu, không hỏi | — | — |
| 12 | Click / Enter trong form | Kiểm item 1–8. Đủ → mở item 13 | Thiếu / sai: lỗi dưới từng ô, focus ô lỗi đầu (_common §6.4), không mở item 13 | — |
| 13a | Click / Enter — **có mạng** | (1) Xin URL tải file, (2) tải file lên kho, (3) tạo lô. Xem sequence ở detail-design §3 | **OK** (kể cả `already` — lô đã tạo ở lần gửi trước): toast `MSG-LOT02-19` → SC-LOT-03 của lô. **Lỗi (tải file hoặc tạo lô):** khung đỏ trong item 13, hộp thoại vẫn mở, dữ liệu giữ nguyên (_common §6.2); không tạo lô. Gửi lại dùng **cùng `id`**, nên không tạo lô thứ hai | API-3, API-2 |
| 13a | Click / Enter — **mất mạng** (hoặc mất mạng giữa chừng trước khi tạo lô) | Cấp số tạm trên máy, lưu bản ghi + file vào bộ nhớ máy, trạng thái 未同期 (detail-design §3.2). Mở bằng `?temp=`: cập nhật bản ghi cũ, **giữ số tạm và giờ ghi gốc** (`recordedAt`; quyết định C), trạng thái về 未同期. Bản ghi dùng `id` sinh khi mở form làm `clientId` | Toast `MSG-LOT02-20` (Suy luận) → SC-LOT-01 (lô hiện ở khối 「この端末の未同期ロット」). Bộ nhớ máy đầy / lỗi lưu: khung đỏ trong item 13 `MSG-LOT02-21` (Suy luận) | — |
| 13b | Click / Esc | Đóng item 13, giữ dữ liệu đã nhập | — | — |
| — | Mạng đổi (online / offline) | Hiện / ẩn item 14, đổi câu item 10 | — | — |

Danh sách mã lỗi và câu báo: [detail-design §1](detail-design.md#1-api-màn-này-gọi). Đồng bộ tự động sau khi có mạng lại không chạy trên màn này: xem SC-LOT-01 và detail-design §3.2.

## 5. Trạng thái màn

| Trạng thái | Khi nào | Màn hình |
|---|---|---|
| Đang tải | Mở màn, chờ API-1 | `MSG-C-001` thay cho form |
| Lỗi tải | API-1 lỗi khi có mạng | _common §6.3 (khung đỏ + `MSG-C-308`) |
| Không có quyền | Role khác 001 | _common §1 |
| Mất mạng | Trình duyệt báo offline | Item 14; item 10, 13 đổi câu; 13a lưu trên máy (event 13a) |
| Mất mạng, chưa có bản sao lựa chọn | Chưa từng mở màn khi có mạng trên máy này | Khung đỏ (event 0), không có form |
| Sửa lô lỗi đồng bộ | Mở bằng `?temp=` | Form điền sẵn + item 15 |
| Đang gửi | Sau 13a | Nút trong item 13 bị khóa, 13a hiện `MSG-C-002`, không đóng được |
