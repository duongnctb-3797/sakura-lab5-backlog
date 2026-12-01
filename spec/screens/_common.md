# Quy ước chung cho mọi màn hình

Áp cho mọi màn trong `screens/`. Screen spec từng màn chỉ ghi "theo _common §n", không chép lại. Nguồn: quy ước người dùng duyệt khi review prototype LAB-2 (R1–R20, 2026-11-21 / 22), `03_spec/ui/README.md` (LAB-2, đã xóa 2026-11-28 — xem git history), ADR-0002.

## 1. Kiểm quyền 3 lớp

| Lớp | Kiểm gì | Màn hình thấy gì khi bị chặn |
|---|---|---|
| 1. Đăng nhập (`proxy.ts`) | Chưa đăng nhập | Về `/login`; API trả 401 |
| 2. Role (trang + API) | Role không được mở màn / gọi API | Khung đỏ 「この画面を表示する権限がありません。」 thay cho màn; API trả 403 |
| 3. Hàm DB | Role lần nữa + luật nghiệp vụ | Lỗi tiếng Nhật trả từ hàm, ghi audit `blocked` |

Giao diện ẩn nút chỉ để dễ dùng, không phải lớp bảo vệ. Chi tiết: [ADR-0002](../decisions/ADR-0002-business-rules-in-postgres-functions.md).

## 2. Bố cục

- Khung app: thanh trên (người dùng, chuông thông báo, đăng xuất) + side menu theo role. Menu xếp theo luồng nghiệp vụ, lô luôn trên giao dịch (R4, R20). Đăng nhập xong vào **mục đầu trong `MENU` của role** (`src/lib/auth/screens.ts`, `homePathFor`), **không** phải mục hiển thị đầu tiên của side menu (side menu nhóm lại theo `menu-groups.ts`, R20). Vd. 003 vào 取引一覧 (SC-TRD-01) dù nhóm ロット hiện trên cùng; 005 vào 日次照合 (SC-STL-01); 001 vào ロット一覧 (SC-LOT-01).
- Tiêu đề màn chỉ có tên màn, **không hiện mã màn** (R10). Không hiện mã tài liệu (P-, Q, FR-…) trên màn (R16).
- **Màn hiện trường** (SC-LOT-01/02/03, SC-DLV-01/02, SC-EXT-01): cỡ chạm cho tablet — ô và nút ≥ 44px, chữ ô nhập 16px, ô số mở bàn phím số; màn < 1024px thì menu tự thu, mở bằng ☰ (R9, NFR-COMP-01 p.50). Màn khác giữ cỡ PC.

## 3. Danh sách

- Cột **No** đầu bảng, tổng 「全 N 件」 ở chỗ dễ thấy (R1). Ô lọc có nhãn (R2). Link luôn gạch chân (R5).
- Bấm mã (lô, giao dịch…) mở trang chi tiết riêng (R8). Quay lại danh sách thì **giữ bộ lọc**.
- Bảng lịch sử xếp **cũ → mới**, No 1, 2… (R18).

## 4. Form

- Ô bắt buộc có **`*`** và dòng 「* は必須項目です。」 đầu form (R11).
- Kiểm ô **khi rời ô** (chỉ ô đã chạm) và kiểm toàn bộ khi bấm nút gửi; sửa đúng thì lỗi mất (R17). Lỗi hiện dưới ô, viền đỏ, `role="alert"`.
- Hàng nút cuối form **canh phải**; nút chính ngoài cùng bên phải, nút phụ (戻る / キャンセル) bên trái (R15).
- Form tạo / sửa **luôn bắt đầu từ dữ liệu mới** khi vào lại (R19).
- Làm được chỉ bằng bàn phím ở màn nhập lô, giao dịch, bàn giao (NFR-USE-01 p.50).
- Bảng item của mọi screen spec có 2 cột riêng: **Giá trị mặc định** (giá trị khi mở màn: trống, 「選択してください」, ngày hôm nay, giá trị truyền qua URL…) và **Nguồn dữ liệu / công thức** (danh sách lựa chọn lấy từ đâu, lọc / xếp thế nào; trường dữ liệu gốc hoặc công thức; câu cố định). Không có thì ghi `—`.
- **Bắt buộc:** cột "Bắt buộc" có ○ là đủ, cột Validation **không** ghi lại. Câu lỗi khi bỏ trống dùng mẫu chung: ô chọn 「{tên item}を選択してください。」, ô nhập / file 「{tên item}を入力してください。」 (vd. 「ロットを選択してください。」). Chỉ ghi ở Validation khi câu khác mẫu.
- **Giới hạn của mọi ô nhập phải ghi rõ** trong cột Validation: ô chữ có độ dài tối đa; ô số có min / max và số chữ số lẻ; ô file có số file và độ dài tên. Ghi kèm câu lỗi và nơi kiểm (màn / API / DB). Giới hạn nào server kiểm thì màn hình cũng kiểm, để báo lỗi ngay khi rời ô. Mặc định trong hệ thống: lý do / ghi chú ≤ 500 ký tự (`app_text_too_long`), tên file ≤ 200 ký tự, số lượng 2 số lẻ và < 10,000,000,000 (`app_clean_qty`), đơn giá số nguyên 0…2,147,483,647, thành tiền < 10^15 (`app_amount_too_large`).

## 5. Thao tác ghi dữ liệu

- **Mọi** thao tác ghi DB qua **hộp thoại xác nhận** có tóm tắt (R7). Nút xác nhận focus sẵn, Enter là xong; Esc / キャンセル đóng.
- Thao tác cần lý do (sửa sau xác nhận, hủy, mở khóa…): hộp thoại có ô lý do bắt buộc, tối đa 500 ký tự.
- Đang gửi: khóa nút, không đóng được hộp thoại. Lỗi từ server hiện **trong hộp thoại**, hộp thoại vẫn mở để sửa (§6.2).
- Thành công: toast xanh, rồi chuyển màn theo spec từng màn.
- **Chống tạo trùng (mọi thao tác tạo bản ghi mới):** form sinh một UUID **khi mở form** và gửi làm `id` của bản ghi trong request tạo (vd. `POST /api/lots`, `POST /api/trades` — lưu nháp hoặc lưu + xác nhận). Hàm DB ghi bản ghi với đúng `id` đó; nếu đã có bản ghi cùng `id` **do chính người gọi tạo** thì trả lại kết quả của bản ghi đó (200, `already: true`, không tạo dòng mới); cùng `id` mà **người khác** tạo → 409 `DUPLICATE` `MSG-C-501`. Nhờ vậy mất phản hồi / bấm đúp / thử lại (§6.3) không tạo bản ghi thứ hai. Cùng cơ chế với đồng bộ lúc mất mạng (ADR-0006: `lots.id = clientId`). UUID đổi khi form được mở lại (R19) hoặc sau khi tạo thành công. Suy luận — người dùng duyệt 2026-11-28 (quyết định B); prototype chưa có (API không nhận `id`, data-model G13).

## 6. Hiển thị lỗi và thông báo

### 6.1 Năm loại thông báo

| Loại | Khi nào | Hiện ở đâu | Hình thức | Tự mất? | Ví dụ |
|---|---|---|---|---|---|
| **A. Lỗi nhập (FE)** | Ô sai định dạng / thiếu / vượt giới hạn, kiểm ở màn hình trước khi gọi API | Ngay dưới ô | Chữ đỏ + viền đỏ ô, `aria-invalid`, `role="alert"` | Mất khi sửa đúng và rời ô | 「買い手を選択してください。」 |
| **B. Lỗi nghiệp vụ (API 4xx có `code`)** | Server từ chối theo luật: ngày khóa, hết hiệu lực, vượt số lượng, sai trạng thái, trùng… | Theo §6.2 | Khung đỏ có câu báo của server **nguyên văn** | Không — mất khi người dùng thao tác lại | 「買い手の許可・承認が有効ではありません（失効または一時停止）。」 |
| **C. Lỗi chung** | 401, 403, 404, 500, mất mạng, hết thời gian chờ | Theo §6.3 | Theo §6.3 | Không | 「システムエラーが発生しました。…」 |
| **D. Cảnh báo** | Thao tác **vẫn thành công** nhưng có điều cần biết (`warnings[]`) | Khung vàng trên màn kết quả | Khung vàng, giữ tới khi người dùng đóng / rời màn | Không | 「買い手の1日の参加限度額（…円）を超えます。」 |
| **E. Thành công** | Ghi xong | Toast xanh góc màn | Toast | Có, sau vài giây | 「取引 T… を確定しました。」 |

Không dùng `alert()` của trình duyệt. **Không dùng toast cho lỗi (B, C) và cảnh báo (D)**: toast tự mất, người dùng hiện trường dễ bỏ lỡ.

### 6.2 Lỗi nghiệp vụ (B) hiện ở đâu

| Tình huống | Chỗ hiện |
|---|---|
| Lỗi khi đang mở hộp thoại xác nhận | **Trong hộp thoại**, trên hàng nút; hộp thoại vẫn mở, dữ liệu đã nhập giữ nguyên (§5) |
| Thao tác xong rồi chuyển sang màn khác (vd. SC-TRD-02 → SC-TRD-04 khi xác nhận bị từ chối) | Khung đỏ **đầu màn đích** (flash), ghi rõ đã lưu gì (vd. 「下書き T… として保存しています。」) |
| Thao tác ngay trên màn chi tiết / danh sách, không qua hộp thoại | Khung đỏ **đầu vùng** đang thao tác |
| `code = INVALID_INPUT` mà màn đã kiểm (A) đúng ra phải bắt được | Vẫn hiện như B; là dấu hiệu FE thiếu kiểm → sửa FE |

### 6.3 Lỗi chung (C)

| HTTP / tình huống | Câu báo (FE) | Cách hiện | Sau đó |
|---|---|---|---|
| 401 — hết phiên | 「ログインの有効期限が切れました。再度ログインしてください。」 | Khung đỏ ở chỗ thao tác | **Thiết kế:** chuyển `/login`, đăng nhập lại thì quay về màn cũ (form tạo mới thì nhập lại) |
| 403 — không có role / origin lạ | Mở màn: 「この画面を表示する権限がありません。」 thay cho cả màn · Thao tác: 「この操作を行う権限がありません。」 | Khung đỏ | Không thử lại |
| 404 — URL không có / bản ghi không có | Trang 「ページが見つかりません。」 + link về màn đầu của menu · API: câu của server (vd. 「取引が見つかりません。」) | Trang riêng tiếng Nhật / khung đỏ | — |
| 400 — request sai dạng | 「入力内容が不正です。」 | Như B | Không nên xảy ra nếu FE kiểm đủ (A) |
| 500 | 「システムエラーが発生しました。時間をおいて再度お試しください。」 | Như B; ghi log server (không hiện chi tiết kỹ thuật) | Cho thử lại |
| Mất mạng / không nhận được phản hồi | 「通信エラーが発生しました。再度お試しください。」 | Như B; mất mạng kéo dài: banner §7 | Cho thử lại; màn offline được (ADR-0006) thì lưu tạm |
| Lỗi khi **tải** dữ liệu màn (GET) | Câu theo dòng tương ứng ở trên | Khung đỏ thay cho vùng dữ liệu + nút 「再読み込み」 | Bấm để tải lại; dữ liệu cũ (nếu có) vẫn hiện |

### 6.4 Quy tắc chung

- **Một nguồn câu báo:** câu báo nghiệp vụ (B) do hàm DB trả, màn hiện **nguyên văn**, không tự đổi. Câu lỗi nhập (A) do FE định nghĩa, liệt kê trong cột Validation của từng screen spec. Câu lỗi chung (C) cố định như §6.3.
- Không hiện mã lỗi kỹ thuật, stack trace, tên bảng. `code` chỉ dùng trong code và audit log.
- Khi lỗi: **giữ nguyên dữ liệu đã nhập**; bấm gửi mà còn lỗi (A) thì đưa focus về ô lỗi đầu tiên.
- Mọi lỗi B do hàm DB từ chối đều có dòng audit `blocked` (ADR-0002); lỗi A không gọi server nên không có audit.
- Giữa màn hiện trường và màn văn phòng: cùng quy tắc; màn hiện trường chữ lỗi 16px (§2).

### 6.5 Dạng trả về của API

| HTTP | Khi nào | Body |
|---|---|---|
| 200 | Thành công | `{ ok: true, data, warnings? }` |
| 400 | Request sai dạng | `{ ok: false, code: "INVALID_INPUT", message: "入力内容が不正です。" }` |
| 401 / 403 | Chưa đăng nhập / không có role / origin lạ | 401 `{ ok: false, code: "UNAUTHENTICATED" }` và 403 `{ ok: false, code: "FORBIDDEN_ORIGIN" }` **không có `message`**: FE chọn câu theo HTTP status (401 → `MSG-C-301`, 403 → `MSG-C-303`). 403 `FORBIDDEN` (thiếu role) có `message` = `MSG-C-303` |
| 415 | API ghi nhận body không phải JSON (`content-type` khác `application/json`) | `{ ok: false, code: "UNSUPPORTED_MEDIA_TYPE" }`, **không có `message`**: FE không có câu riêng cho 415 nên hiện `MSG-C-307`. Không xảy ra khi màn gọi đúng qua `apiSend` |
| 404 / 409 / 422 | Hàm DB từ chối: `NOT_FOUND` 404 · `DAY_LOCKED`, `INVALID_STATUS`, `DUPLICATE`… 409 · luật nghiệp vụ khác 422 | `{ ok: false, code, message }` |
| 500 | Lỗi hệ thống | `{ ok: false, code: "SERVER_ERROR", message: "システムエラーが発生しました。時間をおいて再度お試しください。" }` |

Nguồn: `src/lib/api/rpc-response.ts`, `src/lib/api/read-json-body.ts`, `src/lib/api/same-origin-json.ts` (403 `FORBIDDEN_ORIGIN`, 415), `src/lib/api/require-api-user.ts` (401, 403 `FORBIDDEN`), câu FE theo status: `src/lib/api/client-api.ts` (`BY_STATUS`).

### 6.6 Prototype khác quy định này (việc LAB-5, áp cho mọi màn)

| # | Quy định | Prototype LAB-2 |
|---|---|---|
| E1 | 401 → chuyển `/login` | Chỉ hiện câu báo, người dùng tự tải lại |
| E2 | Lỗi / cảnh báo không dùng toast | Màn đối soát báo lỗi bằng toast đỏ (`settlement-sheet.tsx:34`); SC-TRD-04, SC-INC-02 hiện cảnh báo bằng toast vàng (`trade-detail.tsx:37`, `rule-detail.tsx:52`) |
| E3 | Trang 404 riêng tiếng Nhật | Dùng trang 404 mặc định (tiếng Anh) của Next.js |
| E4 | Lỗi tải có nút 「再読み込み」 | Chỉ hiện câu lỗi |
| E5 | Bấm gửi còn lỗi → focus ô lỗi đầu tiên | Chưa có (`use-field-validation.ts` chỉ đánh dấu lỗi) |

## 7. Khác

- ⓘ cạnh mục khó hiểu: bấm xem giải thích, **chỉ tiếng Nhật** (R3, R12).
- **File đính kèm** (chứng từ lô, ảnh bàn giao, bằng chứng đính chính, ảnh tranh chấp):
  - Mỗi file ≤ 10MB; chỉ JPEG / PNG / HEIC / PDF; tên file ≤ 200 ký tự; số file tối đa ghi ở từng màn (Giả định — RFP không nói, người dùng duyệt 2026-11-28).
  - Chọn file **cộng dồn** (chụp từng ảnh trên tablet), mỗi file có nút 削除 trước khi gửi.
  - Upload thẳng lên Storage qua API chung `POST /api/attachments/upload-url` (trả link tải lên ngắn hạn), rồi màn gửi mã file kèm thao tác ghi; tránh giới hạn kích thước request của Vercel. Xem / tải: `GET /api/attachments/{id}` (chuyển tới link ngắn hạn).
  - Lưu theo data-model D1: chứng từ lô, bằng chứng đính chính 7 năm (Giả định Q23 — TBL-ATTACH-01 p.48 và B.7 p.70 mâu thuẫn); ảnh bàn giao, ảnh tranh chấp 3 năm rồi lưu trữ lạnh (Trích TBL-ATTACH-01 p.48). Prototype chỉ lưu tên file.
- Ngày nghiệp vụ = ngày JST hiện tại (P-30); hiển thị `YYYY-MM-DD`. Tiền: `¥1,234`, làm tròn xuống. Số lượng: tối đa 2 số lẻ + đơn vị kg / ケース (Q07).
- **Wireframe** (`SC-*/assets/wireframe.html` → `.png`): trong hình chỉ có chữ thật của màn (tiếng Nhật) + chấm số item + khung nét đứt cho phần hiện có điều kiện. **Không** ghi chú thích, giải thích hay tiếng Việt trong hình — mọi giải thích nằm ở screen spec, để dev không nhầm chú thích là thiết kế màn.
- Mất mạng: chỉ nhập lô và ghi bàn giao làm tiếp được (ADR-0006). Màn khác hiện banner 「通信が切れています。この操作には接続が必要です。」 và khóa nút ghi (thiết kế; prototype chưa có).
