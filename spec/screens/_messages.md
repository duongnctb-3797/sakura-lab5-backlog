# Danh sách message

Mọi câu chữ hiện cho người dùng (lỗi, cảnh báo, thông báo, câu hỏi xác nhận) ghi **một lần** ở đây. Screen spec và detail design chỉ ghi **mã** (`MSG-C-…`, `MSG-{màn}-…`). Cách hiện từng loại: [_common.md §6](_common.md).

**Quy tắc**
- Mã: `MSG-C-nnn` = dùng chung mọi màn · `MSG-{màn}-nn` = riêng một màn (vd. `MSG-TRD02-03`). Message do một hàm DB dùng chung trả về thì ghi ở màn đầu tiên dùng nó; màn khác trỏ lại mã đó.
- `{…}` = tham số, điền lúc chạy.
- Loại (theo _common §6.1): **A** lỗi nhập (FE) · **B** lỗi nghiệp vụ (API) · **C** lỗi chung · **D** cảnh báo · **E** thành công · **I** thông tin · **Q** câu hỏi xác nhận.
- Cột "Phát sinh": `FE` = màn hình tự hiện · `API` = API route trả · `DB` = hàm Postgres trả (nguồn gốc của câu, sửa câu thì sửa hàm và sửa dòng ở đây).
- Cột "Trạng thái": **Code** = prototype đang dùng đúng câu này · **Thiết kế** = câu mới của LAB-4, prototype chưa có (do AI soạn, **cần người đọc tiếng Nhật soát**).
- Câu ngắn, lịch sự (です・ます), kết thúc bằng 「。」; thông tin đang chạy kết thúc bằng 「…」.
- Mã `MSG-C-…` chưa có màn nào trong 7 màn chi tiết tham chiếu (vd. `MSG-C-006`, `-104`, `-106`, `-201`, `-203`, `-301`, `-302`, `-304`, `-401`, `-402`) là **mẫu chung giữ sẵn** cho các màn chưa viết spec chi tiết (hoặc do khung app dùng). Giữ, không xóa.

## 1. Common

### 1.1 Thông tin, trạng thái

| Mã | Loại | Câu (JA) | Nghĩa | Tham số | Phát sinh | Trạng thái |
|---|---|---|---|---|---|---|
| MSG-C-001 | I | 読み込み中… | Đang tải | — | FE | Code |
| MSG-C-002 | I | 処理中… | Đang xử lý (nút khi đang gửi) | — | FE | Code |
| MSG-C-003 | I | 該当する{対象}はありません。 | Không có dữ liệu phù hợp | 対象: ロット, 取引… | FE | Code (lot-list, trade-list) |
| MSG-C-004 | I | 全 {N} 件 | Tổng số bản ghi | N | FE | Code |
| MSG-C-005 | I | * は必須項目です。 | Chú thích ô bắt buộc | — | FE | Code |
| MSG-C-006 | I | 通信が切れています。この操作には接続が必要です。 | Mất mạng | — | FE | Thiết kế (_common §7) |

### 1.2 Lỗi nhập (A)

| Mã | Loại | Câu (JA) | Nghĩa | Tham số | Phát sinh | Trạng thái |
|---|---|---|---|---|---|---|
| MSG-C-101 | A | {項目}を入力してください。 | Ô nhập bỏ trống | 項目 = nhãn ô | FE | Code |
| MSG-C-102 | A | {項目}を選択してください。 | Ô chọn bỏ trống | 項目 | FE | Code |
| MSG-C-103 | A | {項目}は{N}文字以内で入力してください。 | Quá độ dài | 項目, N | FE; DB `lot_create`, `lot_update` (荷主, quyết định #7) | Thiết kế (prototype ghi độ dài trong câu riêng từng ô) |
| MSG-C-104 | A | {項目}は{MIN}以上{MAX}以下で入力してください。 | Ngoài khoảng số | 項目, MIN, MAX | FE | Thiết kế |
| MSG-C-105 | A | {項目}は小数点以下{N}桁までです。 | Quá số chữ số lẻ | 項目, N | FE | Thiết kế |
| MSG-C-106 | A | {項目}は半角数字で入力してください。 | Không phải số | 項目 | FE | Thiết kế |
| MSG-C-107 | A | 理由を入力してください。 | Thiếu lý do (hộp thoại có ô lý do) | — | FE | Code (`reason-confirm-dialog.tsx`) |
| MSG-C-108 | A | 文字・数字・ハイフンのみ入力できます。 | Ô tìm mã (lô, giao dịch) có ký tự khác chữ / số / `-` | — | FE | Thiết kế (prototype: API bỏ ngầm ký tự lạ) |

### 1.3 Thành công (E)

| Mã | Loại | Câu (JA) | Nghĩa | Tham số | Phát sinh | Trạng thái |
|---|---|---|---|---|---|---|
| MSG-C-201 | E | {対象}を登録しました。 | Tạo mới xong | 対象 | FE | Code (vd. 参加者を登録しました。) |
| MSG-C-202 | E | {対象}を保存しました。 | Lưu / cập nhật xong | 対象 | FE | Code (vd. 品目を保存しました。) |
| MSG-C-203 | E | {対象}を削除しました。 | Xóa xong | 対象 | FE | Thiết kế — hệ thống hiện **không xóa** dữ liệu nghiệp vụ (ngừng dùng / hủy có lý do); giữ mã cho trường hợp sau này |
| MSG-C-204 | E | {対象}を取り消しました。 | Hủy xong | 対象 | FE | Code (取引を取り消しました。) |

### 1.4 Lỗi chung (C)

| Mã | Loại | Câu (JA) | Nghĩa | Tham số | Phát sinh | Trạng thái |
|---|---|---|---|---|---|---|
| MSG-C-301 | C | ログインの有効期限が切れました。再度ログインしてください。 | 401 hết phiên | — | FE | Code |
| MSG-C-302 | C | この画面を表示する権限がありません。 | 403 khi mở màn | — | FE | Code |
| MSG-C-303 | C | この操作を行う権限がありません。 | 403 khi thao tác | — | FE | Code |
| MSG-C-304 | C | ページが見つかりません。 | 404 URL không có | — | FE | Thiết kế (E3) |
| MSG-C-305 | C | 入力内容が不正です。 | 400 request sai dạng | — | API | Code |
| MSG-C-306 | C | システムエラーが発生しました。時間をおいて再度お試しください。 | 500 | — | API | Code |
| MSG-C-307 | C | 通信エラーが発生しました。再度お試しください。 | Không nhận được phản hồi | — | FE | Code |
| MSG-C-308 | C | 再読み込み | Nút tải lại khi lỗi tải | — | FE | Thiết kế (E4) |

### 1.5 Câu hỏi xác nhận (Q)

| Mã | Loại | Câu (JA) | Nghĩa | Tham số | Phát sinh | Trạng thái |
|---|---|---|---|---|---|---|
| MSG-C-401 | Q | キャンセル | Nút đóng hộp thoại | — | FE | Code |
| MSG-C-402 | Q | {操作}しますか | Tiêu đề hộp thoại xác nhận | 操作 (vd. 取引を確定) | FE | Code |

### 1.6 Lỗi nghiệp vụ dùng chung (B)

| Mã | Loại | Câu (JA) | Nghĩa | Tham số | Phát sinh | Trạng thái |
|---|---|---|---|---|---|---|
| MSG-C-501 | B | この登録は別の利用者によって処理済みです。画面を開き直してください。 | DUPLICATE: `id` do form sinh đã có bản ghi của **người khác** (_common §5, chống tạo trùng) | — | DB `lot_create`, `create_trade_draft` | Thiết kế (người dùng duyệt 2026-11-28, quyết định B) |

## 2. Theo màn

### SC-TRD-02 相対取引登録

| Mã | Loại | Câu (JA) | Nghĩa | Tham số | Phát sinh | Trạng thái |
|---|---|---|---|---|---|---|
| MSG-TRD02-01 | A | 数量は0より大きい数を入力してください。 | Số lượng trống / ≤ 0 | — | FE | Code |
| MSG-TRD02-02 | A | 数量が大きすぎます。 | Số lượng ≥ 10,000,000,000 | — | FE | Thiết kế |
| MSG-TRD02-03 | A | 残数量（{SL}）を超えています。 | Vượt số còn lại của lô (báo sớm) | SL | FE | Thiết kế |
| MSG-TRD02-04 | A | 単価は0以上の整数（円）で入力してください。 | Đơn giá trống / âm / lẻ | — | FE | Code |
| MSG-TRD02-05 | A | 単価が大きすぎます。 | Đơn giá > 2,147,483,647 | — | FE | Thiết kế |
| MSG-TRD02-06 | I | この買い手は本日有効ではありません。確定時に拒否されます。 | Báo trước người mua không hiệu lực | — | FE | Code |
| MSG-TRD02-07 | I | 本日の取引額 ¥{A} ／ 上限 ¥{B}（超えても確定でき、警告を表示） | Số đã mua hôm nay / hạn mức ACT-03 | A, B | FE | Thiết kế (prototype chỉ hiện hạn mức) |
| MSG-TRD02-08 | D | この取引で上限額を超えます（確定は可能）。 | Sắp vượt hạn mức | — | FE | Thiết kế |
| MSG-TRD02-09 | I | 業務日：{日付}（本日）。買い手の資格・残数量・公開状態は確定時に確認します。 | Ngày nghiệp vụ + nhắc | 日付 | FE | Code |
| MSG-TRD02-10 | I | 販売できるロットがありません（公開中・残数量ありのロットのみ表示） | Không có lô bán được | — | FE | Thiết kế |
| MSG-TRD02-11 | Q | 確定するとロットの利用可能数量から差し引きます。 | Dòng nhắc trong hộp thoại xác nhận | — | FE | Code |
| MSG-TRD02-12 | E | 取引 {取引コード} を確定しました。 | Xác nhận xong | 取引コード | FE | Code |
| MSG-TRD02-13 | E | 下書き {取引コード} を保存しました。 | Lưu nháp xong | 取引コード | FE | Code |
| MSG-TRD02-14 | B | 確定できませんでした：{理由} | Khung đỏ trên SC-TRD-04 khi xác nhận bị từ chối | 理由 = message B | FE | Code |
| MSG-TRD02-15 | B | 下書き {取引コード} として保存しています。修正して確定するか、取り消してください。 | Dòng 2 của khung đỏ | 取引コード | FE | Code |
| MSG-TRD02-16 | B | 取引を登録する権限がありません。 | FORBIDDEN (tạo nháp) — thực tế API chặn trước bằng `MSG-C-303`; câu này chỉ khi gọi thẳng hàm | — | DB `create_trade_draft` | Code |
| MSG-TRD02-17 | B | 取引種別・数量（0より大きい）・単価（0以上）を正しく入力してください。 | INVALID_INPUT (tạo nháp) | — | DB `create_trade_draft` | Code |
| MSG-TRD02-18 | B | 数量×単価が大きすぎます。入力を確認してください。 | INVALID_INPUT thành tiền tràn (cũng dùng ở màn, item 7) | — | DB `create_trade_draft`, `update_trade_draft`, `request_correction` (`app_correction_input_error`) / FE | Code |
| MSG-TRD02-19 | B | 本日の業務日は締め済みのため登録できません。 | DAY_LOCKED (tạo nháp) | — | DB `create_trade_draft` | Code |
| MSG-TRD02-20 | B | ロットが見つかりません。 | NOT_FOUND lô | — | DB `create_trade_draft`, `lot_update`, `lot_record_appraisal`, `lot_publish` · API `GET /api/lots/{id}` | Code |
| MSG-TRD02-21 | B | 買い手が見つかりません。 | NOT_FOUND người mua | — | DB `create_trade_draft`, `update_trade_draft` | Code |
| MSG-TRD02-22 | B | このロットはまだ公開されていないため販売できません。 | LOT_NOT_PUBLIC (tạo nháp) | — | DB `create_trade_draft` | Code |
| MSG-TRD02-23 | B | 卸売業者は買い手として登録できません。 | BUYER_NOT_ALLOWED | — | DB `create_trade_draft`, `update_trade_draft` | Code |
| MSG-TRD02-24 | B | 取引を確定する権限がありません。 | FORBIDDEN (xác nhận) — như MSG-TRD02-16 | — | DB `confirm_trade` | Code |
| MSG-TRD02-25 | B | この業務日は締め済みのため確定できません。 | DAY_LOCKED (xác nhận) | — | DB `confirm_trade` | Code |
| MSG-TRD02-26 | B | ロットが公開状態ではないため確定できません。 | LOT_NOT_PUBLIC (xác nhận) | — | DB `confirm_trade` | Code |
| MSG-TRD02-27 | B | 買い手の許可・承認が有効ではありません（失効または一時停止）。 | PARTY_INVALID | — | DB `confirm_trade` | Code |
| MSG-TRD02-28 | B | 数量が利用可能数量（{SL}）を超えています。 | QTY_EXCEEDS | SL | DB `confirm_trade` | Code |
| MSG-TRD02-29 | B | 確定処理でエラーが発生しました。下書きから再度確定してください。 | Lỗi hệ thống ở bước xác nhận (nháp đã lưu) | — | API `POST /api/trades` | Code |
| MSG-TRD02-30 | D | 買い手の1日の参加限度額（{B}円）を超えます。 | LIMIT_EXCEEDED (vẫn xác nhận) | B | DB `confirm_trade` | Code |
| MSG-TRD02-31 | I | 該当するロットが多いため{N}件まで表示しています。ロットコードや品目名で絞り込んでください。 | Ô chọn lô (item 1): số lô khớp > `limit` của API-1 | N = `limit` (50) | FE | Thiết kế (review #16) |

### SC-LOT-01 ロット一覧

| Mã | Loại | Câu (JA) | Nghĩa | Tham số | Phát sinh | Trạng thái |
|---|---|---|---|---|---|---|
| MSG-LOT01-01 | I | 通信が切れています。一覧は最新ではありません。ロットの受付は端末に保存できます。 | Banner mất mạng của màn này (khác MSG-C-006 vì vẫn nhập lô được) | — | FE | Thiết kế |
| MSG-LOT01-02 | I | ロットコードを押すと詳細を開きます。 | Dòng chú thích dưới bảng | — | FE | Code |
| MSG-LOT01-03 | E | 仮番号 {仮番号} をロット {ロットコード} として登録しました。 | Đồng bộ lô nhập lúc mất mạng xong | 仮番号, ロットコード | FE | Thiết kế |
| MSG-LOT01-04 | Q | 破棄すると端末から削除され、ロットは登録されません。 | Dòng nhắc trong hộp thoại 破棄 | — | FE | Thiết kế |
| MSG-LOT01-05 | E | 仮番号 {仮番号} を破棄しました。 | Bỏ lô lỗi đồng bộ xong | 仮番号 | FE | Thiết kế |
| MSG-LOT01-06 | B | 破棄理由を入力してください（500文字以内）。 | REASON_REQUIRED (破棄) | — | DB `lot_offline_discard` (API-5 của SC-LOT-02) | Thiết kế |
| MSG-LOT01-07 | B | このロットは登録済みのため破棄できません。 | INVALID_STATUS: bản ghi trên máy đã thành lô | — | DB `lot_offline_discard` | Thiết kế |

### SC-LOT-02 ロット受付登録

| Mã | Loại | Câu (JA) | Nghĩa | Tham số | Phát sinh | Trạng thái |
|---|---|---|---|---|---|---|
| MSG-LOT02-01 | B | 卸売業者を選択してください。 | INVALID_INPUT: `wholesalerId` không phải bên ACT-01 (cùng chữ với MSG-C-102 nhưng do hàm DB trả) | — | DB `lot_create` | Code |
| MSG-LOT02-02 | B | 選択した品目は使用停止中か、存在しません。 | ITEM_INACTIVE | — | DB `lot_create`, `lot_update` | Code |
| MSG-LOT02-03 | B | 「その他」の場合は品目名（50文字以内）と単位を入力してください。 | INVALID_INPUT: その他 thiếu tên / tên > 50 / đơn vị lạ | — | DB `lot_create`, `lot_update` | Code |
| MSG-LOT02-04 | I | 一覧にない品目は「その他」を選び、品目名と単位を入力します。後で正式な品目に修正してください。 | ⓘ 品目名（その他） | — | FE | Code |
| MSG-LOT02-05 | I | 荷主はロットの情報として記録するだけで、資格の確認は行いません。不明な場合は空欄で登録できます。 | ⓘ 荷主 | — | FE | Code |
| MSG-LOT02-06 | B | 数量は0より大きい数を入力してください（荷主は100文字以内）。 | INVALID_INPUT: số lượng hoặc chủ hàng (một câu cho cả hai). Thiết kế thay bằng `MSG-LOT02-26` (số lượng) và `MSG-C-103` (chủ hàng) — người dùng duyệt 2026-11-28 (#7) | — | DB `lot_create`, `lot_update` | Code (prototype; bỏ khi làm #7) |
| MSG-LOT02-07 | I | 納品書など、ロットに添付する証憑です。1件以上必要です。必須とする証憑の種類は確認中です。 | ⓘ 受入証憑 | — | FE | Code |
| MSG-LOT02-08 | B | 受入証憑を1件以上添付してください。 | DOCUMENT_REQUIRED (màn cũng kiểm) | — | DB `lot_create` / FE | Code |
| MSG-LOT02-09 | B | 受入証憑は10件まで、ファイル名は200文字以内です。 | INVALID_INPUT: > 10 file / tên > 200 | — | DB `lot_create` / API `POST /api/attachments/upload-url` / FE | Code (DB; màn và API-3: thiết kế) |
| MSG-LOT02-10 | B | 10MB以下の画像またはPDFを選択してください。 | File > 10MB hoặc không phải JPEG / PNG / HEIC / PDF (giới hạn chung _common §7; dùng cả ở SC-TRD-04 item 37) | — | API `POST /api/attachments/upload-url` / FE | Thiết kế |
| MSG-LOT02-11 | I | 登録すると本日の業務日でロットコードを発行します。 | Dòng nhắc cuối form (có mạng) | — | FE | Code |
| MSG-LOT02-12 | I | 登録すると仮番号を発行して端末に保存し、接続が戻ると正式なロットコードを発行します。 | Dòng nhắc cuối form (mất mạng) | — | FE | Thiết kế |
| MSG-LOT02-13 | Q | 登録するとロットコードを発行し、状態は「受付」になります。 | Dòng cuối hộp thoại xác nhận | — | FE | Code |
| MSG-LOT02-14 | Q | 通信が切れているため、仮番号で端末に保存します。接続が戻ると正式なロットコードを発行します。 | Dòng cuối hộp thoại khi mất mạng | — | FE | Thiết kế |
| MSG-LOT02-15 | I | 通信が切れています。受け付けたロットは仮番号で端末に保存し、接続が戻ると自動で送信します。 | Banner mất mạng của màn này (khác MSG-C-006 vì vẫn nhập được) | — | FE | Thiết kế |
| MSG-LOT02-16 | B | 仮番号 {仮番号} を送信できませんでした：{理由} | Khung đỏ lỗi đồng bộ, dòng 1 | 仮番号, 理由 = câu báo server | FE | Thiết kế |
| MSG-LOT02-17 | B | 内容を修正して「受付登録」を押すと、同じ仮番号で再送信します。 | Khung đỏ lỗi đồng bộ, dòng 2 | — | FE | Thiết kế |
| MSG-LOT02-18 | C | 選択肢を読み込めません。接続中に一度この画面を開いてください。 | Mất mạng mà máy chưa có bản sao lựa chọn | — | FE | Thiết kế |
| MSG-LOT02-19 | E | ロット {ロットコード} を受け付けました。 | Nhập lô xong | ロットコード | FE | Code |
| MSG-LOT02-20 | E | 仮番号 {仮番号} で端末に保存しました。 | Lưu lô trên máy xong (mất mạng) | 仮番号 | FE | Thiết kế |
| MSG-LOT02-21 | C | 端末に保存できませんでした。 | Bộ nhớ máy đầy / lỗi lưu | — | FE | Thiết kế |
| MSG-LOT02-22 | B | ロットを受け付ける権限がありません。 | FORBIDDEN — thực tế API chặn trước bằng `MSG-C-303`; câu này chỉ khi gọi thẳng hàm | — | DB `lot_create` | Code |
| MSG-LOT02-23 | B | 本日の業務日は締め済みのため受け付けできません。 | DAY_LOCKED | — | DB `lot_create` | Code |
| MSG-LOT02-24 | B | ロットコードが重複しました。もう一度登録してください。 | DUPLICATE (hai người lấy cùng số chạy) | — | DB `lot_create` | Code |
| MSG-LOT02-25 | B | 卸売業者の登録が有効ではありません（期限外または停止）。 | WHOLESALER_INVALID | — | DB `lot_create` | Thiết kế |
| MSG-LOT02-26 | B | 数量は0より大きく、10,000,000,000未満で入力してください。 | INVALID_INPUT số lượng (tách khỏi MSG-LOT02-06; chủ hàng dùng MSG-C-103) — #7 | — | DB `lot_create`, `lot_create_offline`, `lot_update` (SC-LOT-03) | Thiết kế |
| MSG-LOT02-27 | B | 受入証憑のアップロードが完了していません。もう一度お試しください。 | DOCUMENT_NOT_UPLOADED | — | DB `lot_create` | Thiết kế |
| MSG-LOT02-28 | B | 端末の記録時刻が不正です。 | INVALID_INPUT `recordedAt` muộn hơn giờ server quá 5 phút (đồng hồ máy sai) | — | DB `lot_create_offline` | Thiết kế |
| MSG-LOT02-29 | B | この業務日（{日付}）は締め済みのため受け付けできません。 | DAY_LOCKED ngày nghiệp vụ của lô nhập lúc mất mạng | 日付 | DB `lot_create_offline` | Thiết kế |
| MSG-LOT02-30 | B | この仮番号は別の内容で登録済みです。 | DUPLICATE `clientId`: đã có lô cùng id do **người khác** ghi | — | DB `lot_create_offline` | Thiết kế |
| MSG-LOT02-31 | B | 記録から24時間を過ぎたため送信できません。照合担当に連絡してください。 | RECORD_TOO_OLD: `recordedAt` cũ hơn giờ server quá 24 giờ; bản ghi ở lại khối 同期エラー của SC-LOT-01 | — | DB `lot_create_offline` | Thiết kế (người dùng duyệt 2026-11-28, quyết định C; cần người đọc tiếng Nhật soát) |

### SC-LOT-03 ロット詳細

| Mã | Loại | Câu (JA) | Nghĩa | Tham số | Phát sinh | Trạng thái |
|---|---|---|---|---|---|---|
| MSG-LOT03-01 | A | 取引（下書きを含む）があるロットは単位（{単位}）を変更できません。 | Chữ đỏ dưới ô 品目 khi đổi đơn vị lô có giao dịch chưa hủy, **kể cả 下書き** (người dùng duyệt 2026-11-28) | 単位 = đơn vị hiện tại | FE | Thiết kế (prototype: 「取引のある…」) |
| MSG-LOT03-02 | B | 取引（下書きを含む）があるロットは単位を変更できません。 | UNIT_LOCKED (màn cũng chặn mở hộp thoại bằng câu này); **tính cả 下書き** (người dùng duyệt 2026-11-28) | — | DB `lot_update` / FE | Thiết kế (prototype: 「取引のある…」) |
| MSG-LOT03-03 | I | 確定済みの取引があるロットは初期数量を変更できません（訂正申請で対応）。 | Dòng dưới ô 初期数量 khi bị khóa (không tính 下書き — #9) | — | FE | Thiết kế (prototype: 「取引のある…」) |
| MSG-LOT03-04 | B | 販売済み数量より少ない初期数量にはできません。 | QTY_EXCEEDS (sửa lô) | — | DB `lot_update` | Code |
| MSG-LOT03-05 | Q | 修正前後と理由を監査ログに記録します。 | Dòng cuối hộp thoại sửa lô | — | FE | Code |
| MSG-LOT03-06 | B | 修正理由を入力してください（500文字以内）。 | REASON_REQUIRED (sửa lô) | — | DB `lot_update` | Code |
| MSG-LOT03-07 | I | まだ記録されていません。 | Chưa có kết quả thẩm định | — | FE | Code |
| MSG-LOT03-08 | I | 等級は一覧から選択します。結果は追跡用の記録のみで、計算には使いません。確定済みの取引があるロットの修正には理由が必要です。 | ⓘ thẩm định | — | FE | Thiết kế (prototype: 「取引のある…」 — #9) |
| MSG-LOT03-09 | B | 等級を一覧から選択してください（備考・理由は500文字以内）。 | INVALID_INPUT hạng / ghi chú / lý do | — | DB `lot_record_appraisal` | Code |
| MSG-LOT03-10 | I | 確定済みの取引があるロットのため、修正には理由が必要です。 | Nhắc bắt buộc lý do khi lô có giao dịch (không tính 下書き — #9) | — | FE | Thiết kế (prototype: 「取引のある…」) |
| MSG-LOT03-11 | Q | 記録するとロットは「下見済」になります。 | Hộp thoại thẩm định, lô đang 受付 | — | FE | Code |
| MSG-LOT03-12 | Q | 確認者と日時を記録します（計算には使いません）。 | Dòng cuối hộp thoại thẩm định | — | FE | Code |
| MSG-LOT03-13 | B | 確定済みの取引があるロットの評価を修正するには理由が必要です。 | REASON_REQUIRED (thẩm định); không tính 下書き — #9 | — | DB `lot_record_appraisal` | Thiết kế (prototype: 「取引のある…」) |
| MSG-LOT03-14 | Q | 状態を「下見済」から「公開」に変更します。公開したロットは取引を登録・確定できます。 | Hộp thoại công khai | — | FE | Code |
| MSG-LOT03-15 | I | 利用可能数量の増減はすべて記録し、原因となった取引・訂正をたどれます。 | ⓘ số khả dụng | — | FE | Code |
| MSG-LOT03-16 | I | 証憑がありません。 | Lô không có chứng từ | — | FE | Code |
| MSG-LOT03-17 | I | 取引はまだありません。 | Lô chưa có giao dịch | — | FE | Code |
| MSG-LOT03-18 | I | {N}件（取引の内容は取引担当・照合担当が閲覧できます） | Số giao dịch cho role không xem được giá | N | FE | Code |
| MSG-LOT03-19 | E | ロット情報を修正しました。 | Sửa lô xong | — | FE | Code |
| MSG-LOT03-20 | E | 目視評価結果を記録しました。 | Ghi thẩm định xong | — | FE | Code |
| MSG-LOT03-21 | E | ロットを公開しました。取引を登録できます。 | Công khai xong | — | FE | Code |
| MSG-LOT03-22 | B | ロットを修正する権限がありません。 | FORBIDDEN (sửa lô) — như MSG-LOT02-22 | — | DB `lot_update` | Code |
| MSG-LOT03-23 | B | このロットの業務日は締め済みのため直接修正できません。 | DAY_LOCKED (sửa lô) | — | DB `lot_update` | Code |
| MSG-LOT03-24 | B | 確定済みの取引があるロットは初期数量を変更できません（訂正申請を利用してください）。 | QTY_LOCKED; không tính 下書き — #9 | — | DB `lot_update` | Thiết kế (prototype: 「取引のある…」) |
| MSG-LOT03-25 | B | 目視評価結果を記録する権限がありません。 | FORBIDDEN (thẩm định) — như MSG-LOT02-22 | — | DB `lot_record_appraisal` | Code |
| MSG-LOT03-26 | B | このロットの業務日は締め済みのため記録できません。 | DAY_LOCKED (thẩm định) | — | DB `lot_record_appraisal` | Code |
| MSG-LOT03-27 | B | ロットを公開する権限がありません。 | FORBIDDEN (công khai) — như MSG-LOT02-22 | — | DB `lot_publish` | Code |
| MSG-LOT03-28 | B | 下見済のロットのみ公開できます。 | INVALID_STATUS (công khai) | — | DB `lot_publish` | Code |
| MSG-LOT03-29 | B | このロットの業務日は締め済みのため公開できません。 | DAY_LOCKED (công khai) | — | DB `lot_publish` | Code |
| MSG-LOT03-30 | B | ファイルが見つかりません。 | 404 chứng từ | — | API `GET /api/attachments/{id}` | Thiết kế |
| MSG-LOT03-31 | I | このロットの業務日は締め済みです。修正・評価の記録・公開はできません。 | Dòng xám khi ngày nghiệp vụ của lô đã khóa (`dayLocked`, item 35) | — | FE | Thiết kế (review #23) |

### SC-TRD-01 取引一覧

| Mã | Loại | Câu (JA) | Nghĩa | Tham số | Phát sinh | Trạng thái |
|---|---|---|---|---|---|---|
| MSG-TRD01-01 | I | 取引コードを押すと詳細を開きます。金額は数量×単価（円未満切り捨て）。 | Dòng chú thích dưới bảng | — | FE | Code |

### SC-TRD-03 せり結果登録

Lỗi tạo nháp / xác nhận và câu chung với SC-TRD-02: dùng mã `MSG-TRD02-…`.

| Mã | Loại | Câu (JA) | Nghĩa | Tham số | Phát sinh | Trạng thái |
|---|---|---|---|---|---|---|
| MSG-TRD03-01 | A | せり時刻に未来の時刻は入力できません。 | Giờ đấu giá sau hiện tại (báo khi rời ô) | — | FE | Thiết kế |
| MSG-TRD03-02 | B | せり結果の時刻を入力してください（未来の時刻は不可）。 | INVALID_INPUT: giờ đấu giá trống / muộn hơn hiện tại + 5 phút | — | DB `create_trade_draft`, `update_trade_draft` (`app_auction_time_ok`) | Code |
| MSG-TRD03-03 | B | せり時刻は業務日（{業務日}）の時刻を入力してください。 | Giờ đấu giá trước 00:00 JST của ngày nghiệp vụ (SC-TRD-03: hôm nay; sửa nháp SC-TRD-04: ngày của nháp); màn cũng kiểm — #15 | 業務日 | DB `create_trade_draft`, `update_trade_draft` (`app_auction_time_ok`) / FE | Thiết kế |
| MSG-TRD03-04 | I | この落札者は本日有効ではありません。確定時に拒否されます。 | Báo trước người thắng đấu giá không hiệu lực (= MSG-TRD02-06, đổi 買い手 → 落札者) | — | FE | Thiết kế |
| MSG-TRD03-05 | I | 業務日：{日付}（本日）。落札者の資格・残数量・公開状態は確定時に確認します。 | Ngày nghiệp vụ + nhắc (= MSG-TRD02-09, đổi 買い手 → 落札者) | 日付 | FE | Thiết kế |

### SC-TRD-04 取引詳細

Lỗi xác nhận (`confirm_trade`), khung đỏ / vàng mang từ SC-TRD-02 / 03 và lỗi nhập số lượng / đơn giá: dùng mã `MSG-TRD02-…`.

| Mã | Loại | Câu (JA) | Nghĩa | Tham số | Phát sinh | Trạng thái |
|---|---|---|---|---|---|---|
| MSG-TRD04-01 | I | この業務日は締め済みです。変更は訂正申請で行います。 | Dòng ngày đã khóa | — | FE | Code |
| MSG-TRD04-02 | I | 業務日：{日付}。買い手の資格・残数量・公開状態は確定時に確認します。 | Ngày nghiệp vụ của nháp + nhắc (form sửa nháp) | 日付 = ngày nghiệp vụ của nháp | FE | Thiết kế (prototype dùng MSG-TRD02-09: ngày hôm nay + 「（本日）」) |
| MSG-TRD04-03 | I | 確定後の内容変更は訂正申請で行います。 | Dòng nhắc khi 確定 | — | FE | Code |
| MSG-TRD04-04 | I | 訂正できるのは数量と単価です。 | Dòng phạm vi khối 訂正申請 | — | FE | Code |
| MSG-TRD04-05 | I | 訂正できるのは数量と単価だけです。確定済みの取引が対象で、締め済みの業務日でも申請できます。承認されるまで取引の内容は変わりません。 | ⓘ 訂正申請 | — | FE | Code |
| MSG-TRD04-06 | B | 訂正後の数量が引渡し済み数量を下回ります。 | BELOW_DELIVERED (màn cũng kiểm) | — | DB `request_correction` (`app_correction_input_error`) / FE | Code (DB; màn: thiết kế) |
| MSG-TRD04-07 | A | 現在の数量・単価と同じです。数量か単価を変更してください。 | Số lượng và đơn giá đính chính bằng hiện tại | — | FE | Code |
| MSG-TRD04-08 | I | 訂正の理由は申請の履歴に残り、承認者が確認します。 | ⓘ 訂正理由 | — | FE | Code |
| MSG-TRD04-09 | B | 訂正理由を入力してください（500文字以内）。 | REASON_REQUIRED (đính chính) | — | DB `request_correction` (`app_correction_input_error`) | Code |
| MSG-TRD04-10 | I | 数量・単価の訂正は精算や引渡しに影響するため、証憑のファイル名が必ず必要です。 | ⓘ 証憑 | — | FE | Code |
| MSG-TRD04-11 | B | 証憑（ファイル名）を添付してください。 | EVIDENCE_REQUIRED | — | DB `request_correction` (`app_correction_input_error`) | Code |
| MSG-TRD04-12 | I | この取引には処理中の訂正申請があります。 | Giao dịch có yêu cầu đính chính đang mở | — | FE | Code |
| MSG-TRD04-13 | Q | 買い手の資格・残数量・ロットの公開状態をいま確認し、問題なければロットの利用可能数量から差し引きます。 | Dòng nhắc hộp thoại xác nhận nháp | — | FE | Code |
| MSG-TRD04-14 | Q | {取引コード} を取り消します。 | Hộp thoại hủy | 取引コード | FE | Code |
| MSG-TRD04-15 | Q | 確定済みの数量 {数量} をロットに戻します。 | Hộp thoại hủy, giao dịch 確定 | 数量 = số lượng hiệu lực + đơn vị | FE | Code (prototype điền số gốc — detail-design P4) |
| MSG-TRD04-16 | Q | 理由は履歴に残ります。 | Dòng cuối hộp thoại hủy | — | FE | Code |
| MSG-TRD04-17 | B | 取消理由を入力してください（500文字以内）。 | REASON_REQUIRED (hủy) | — | DB `cancel_trade` | Code |
| MSG-TRD04-18 | Q | 承認されるまで取引の内容は変わりません。申請すると取引は「更正」になります。 | Dòng cuối hộp thoại gửi đính chính | — | FE | Thiết kế (prototype: 「訂正中」; nhãn theo FIG-012 p.39 — người dùng duyệt 2026-11-28, quyết định A) |
| MSG-TRD04-19 | B | 取引が見つかりません。 | NOT_FOUND giao dịch (cũng là trạng thái "không tìm thấy" của màn) | — | API `GET /api/trades/{id}` · DB `update_trade_draft`, `confirm_trade`, `cancel_trade`, `request_correction` | Code |
| MSG-TRD04-20 | E | 取引を確定しました。 | Xác nhận nháp xong ở màn này | — | FE | Code |
| MSG-TRD04-21 | E | 訂正を申請しました。 | Gửi đính chính xong | — | FE | Code |
| MSG-TRD04-22 | B | 数量（0より大きい）・単価（0以上）を正しく入力してください。 | INVALID_INPUT (sửa nháp) | — | DB `update_trade_draft` | Code |
| MSG-TRD04-23 | B | 下書きの取引のみ修正できます。 | INVALID_STATUS (sửa nháp) | — | DB `update_trade_draft` | Code |
| MSG-TRD04-24 | B | この業務日は締め済みのため修正できません。 | DAY_LOCKED (sửa nháp) | — | DB `update_trade_draft` | Code |
| MSG-TRD04-25 | B | この取引は確定できる状態ではありません。 | INVALID_STATUS (xác nhận) | — | DB `confirm_trade` | Code |
| MSG-TRD04-26 | B | この取引は取り消せる状態ではありません。 | INVALID_STATUS (hủy) | — | DB `cancel_trade` | Code |
| MSG-TRD04-27 | B | この業務日は締め済みのため取り消せません。訂正申請を利用してください。 | DAY_LOCKED (hủy) | — | DB `cancel_trade` | Code |
| MSG-TRD04-28 | B | 引渡し済みの数量があるため取り消せません。 | ALREADY_DELIVERED | — | DB `cancel_trade` | Code |
| MSG-TRD04-29 | B | 訂正後の数量・単価を正しく入力してください。 | INVALID_INPUT (đính chính) | — | DB `request_correction` (`app_correction_input_error`) | Code |
| MSG-TRD04-30 | B | 処理中の訂正申請があります。差戻しの場合は申請詳細から修正して再申請してください。 | INVALID_STATUS: giao dịch đang 更正 | — | DB `request_correction` | Code |
| MSG-TRD04-31 | B | 確定済みの取引のみ訂正申請できます。 | INVALID_STATUS: trạng thái khác 確定 | — | DB `request_correction` | Code |
| MSG-TRD04-32 | B | 訂正内容が現在の値と同じです。 | NO_CHANGE | — | DB `request_correction` | Code |
| MSG-TRD04-33 | B | 取引を修正する権限がありません。 | FORBIDDEN (sửa nháp) — thực tế API chặn trước bằng `MSG-C-303`; câu này chỉ khi gọi thẳng hàm | — | DB `update_trade_draft` | Code |
| MSG-TRD04-34 | B | 取引を取り消す権限がありません。 | FORBIDDEN (hủy) — như MSG-TRD04-33 | — | DB `cancel_trade` | Code |
| MSG-TRD04-35 | B | 訂正を申請する権限がありません。 | FORBIDDEN (đính chính) — như MSG-TRD04-33 | — | DB `request_correction` | Code |
| MSG-TRD04-36 | I | この業務日は締め済みです。下書きは確定・取消できません。 | Dòng ngày đã khóa khi giao dịch là 下書き (thay MSG-TRD04-01); nháp còn sót xử lý ở SC-STL — #18 | — | FE | Thiết kế |
