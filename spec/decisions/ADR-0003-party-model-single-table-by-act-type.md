# ADR-0003 — Mô hình bên tham gia: một bảng, phân loại theo ACT, kiểm hiệu lực lúc giao dịch

**Trạng thái:** Chấp nhận — prototype LAB-2 đã làm
**Ngày:** 2026-11-28 (quyết định gốc: LAB-2 phase 2 và phase 4, 2026-11-18 / 21)
**Liên quan:** TBL-ACTOR-01 p.13, FIG-010 p.37, B.2 p.70, BR-PERM-01, FR-PARTY-01, Q09, Q10, P-18, P-19 · [data-model.md](../system/data-model.md) D-PARTY · [permissions-matrix.md](../system/permissions-matrix.md) PERM010, PERM011

## Bối cảnh

RFP chia bên tham gia bên ngoài thành 4 nhóm với **căn cứ tham gia khác nhau** (TBL-ACTOR-01 p.13, Trích):

| Nhóm | Căn cứ tham gia | Giao dịch được phép |
|---|---|---|
| ACT-01 卸売業者 | Đăng ký với chợ, quy định nội bộ | Tạo lô, bán (thỏa thuận, đấu giá) |
| ACT-02 仲卸 | **Giấy phép** tham gia còn hiệu lực | Mua, nhận hàng, đối soát, thanh toán |
| ACT-03 売買参加者 | **Chấp thuận** tham gia còn hiệu lực | Mua theo quy định; có **hạn mức** |
| ACT-04 買出人 | **Đăng ký** tại điểm giao dịch | Mua thường xuyên theo quy định |

- Ba nhóm ACT-02 / 03 / 04 không được gộp (p.18, p.62, Trích).
- Lúc giao dịch phải kiểm giấy phép / chấp thuận còn hiệu lực (BR-PERM-01 p.36, Trích); hệ thống hiện ngày hiệu lực, ngày hết hiệu lực, trạng thái tạm đình chỉ (B.2 p.70, Trích).
- Trạng thái tư cách: 有効 → 一時停止 → 失効 → 再審査 → 有効 (FIG-010 p.37, Trích).
- RFP mâu thuẫn về việc ACT-04 có mua trực tiếp không (FIG-003 p.15 so với FR-AITAI-01 p.40) → Q09 (3). RFP không nói ACT-04 có hạn đăng ký (Q09 (2)).

## Quyết định

- **Một bảng `parties`**, cột `party_type` (wholesaler · intermediary · approved_trader · market_buyer = ACT-01…04) giữ ranh giới giữa các nhóm. Mọi nhóm có `valid_from`, `valid_to`, `status` (FIG-010). Lịch sử đổi trạng thái ở `party_status_history`.
- **Hạn mức** `daily_limit_jpy` chỉ cho ACT-03 (CHECK ở DB). Vượt hạn mức: **cảnh báo, không chặn** (Giả định Q10).
- **Ai làm người mua:** ACT-02, ACT-03, ACT-04 còn hiệu lực; **ACT-01 không** (chặn ở `create_trade_draft`; Giả định Q09 (3)). Không ghi bán lại từ ACT-02 sang ACT-04 (P-04).
- **Kiểm hiệu lực lúc xác nhận** giao dịch bằng một hàm `app_party_is_valid` (status = 有効 và ngày trong kỳ). Không hợp lệ thì từ chối, giữ nháp, hiện lý do (P-18).
- Chủ hàng / tàu **không** là bên tham gia: chỉ là chữ trên lô, không có hồ sơ tư cách (P-19, Q22).
- Chuyển trạng thái theo FIG-010, thêm 有効 → 失効 trực tiếp (FIG-010 không vẽ; Giả định ghi ở migration 0017).

## Phương án đã bỏ

| Phương án | Vì sao bỏ |
|---|---|
| 4 bảng riêng cho ACT-01…04 | Kiểm hiệu lực, danh sách sắp hết hạn, khóa ngoại từ giao dịch phải viết 3–4 lần; giao dịch phải trỏ tới 3 bảng người mua khác nhau |
| 1 bảng chung, không có loại | Mất ranh giới giấy phép / chấp thuận / đăng ký mà RFP bắt giữ; không gắn được hạn mức riêng ACT-03 |
| Bảng `licenses` / `approvals` riêng (một bên tham gia nhiều giấy tờ, mỗi giấy tờ một kỳ hiệu lực) | RFP chỉ yêu cầu ngày hiệu lực, ngày hết hạn, trạng thái của tư cách, không nói một bên có nhiều giấy tờ; quản lý thủ tục cấp / gia hạn chưa chắc trong phạm vi (Q09 (1)) → YAGNI |

## Hệ quả

**Được**
- Một hàm kiểm hiệu lực dùng chung cho thỏa thuận, đấu giá, bàn giao (báo hết hiệu lực FT-PTY-02-02), danh sách sắp hết hạn (RPT-03).
- Giao dịch có một khóa ngoại `buyer_party_id` duy nhất.

**Mất / phải lo**
- Luật riêng của từng nhóm nằm ở hàm và CHECK, không nằm ở cấu trúc bảng → phải có test cho từng nhóm. Hiện có (`scripts/test-trade-functions.mjs`, `test-trade-draft-functions.mjs`): ACT-01 làm người mua bị chặn, người mua tạm đình chỉ / quá hạn bị từ chối, ACT-02 hợp lệ được xác nhận. **Chưa có:** ACT-03 và ACT-04 làm người mua, cảnh báo vượt hạn mức ACT-03 → việc cho LAB-5.
- Nếu KH trả lời:
  - Q09 (3) "ACT-04 không mua trực tiếp" → thêm ACT-04 vào danh sách bị chặn ở `create_trade_draft`, không đổi bảng.
  - Q09 (1) "phải quản lý cả thủ tục cấp / gia hạn" → thêm bảng hồ sơ xin cấp, quy trình duyệt (phương án thứ 3 ở trên quay lại).
  - Q10 "hạn mức phải chặn" → đổi cảnh báo thành từ chối trong `confirm_trade`.

## Khi nào xem lại

Khi KH trả lời Q09, Q10.

## Nguồn

RFP p.13, p.15, p.18, p.36, p.37, p.40, p.62, p.70 (Trích) · `01_user_voice/open-questions.md` Q09, Q10, P-04, P-18, P-19 · migration 0001 (`parties`, `app_party_is_valid`), 0017 (`app_party_transition_allowed`), 0022 (chặn ACT-01), 0007 (`confirm_trade`).
