# ADR-0002 — Kiểm luật nghiệp vụ 3 lớp, luật chính chạy trong hàm Postgres

**Trạng thái:** Chấp nhận — prototype LAB-2 đã làm; riêng phần `super_admin` thì thiết kế khác prototype (xem Hệ quả)
**Ngày:** 2026-11-28 (quyết định gốc: LAB-2 L3 + nguyên tắc xuyên suốt, 2026-11-18)
**Liên quan:** FR-IAM-01, BR-PERM-01, BR-LOT-02, BR-CLOSE-01, P-01, GOV-RULE-01 · [architecture.md](../system/architecture.md) §3.1 · [permissions-matrix.md](../system/permissions-matrix.md)

## Bối cảnh

- Nhiều luật phải đúng **tuyệt đối**, kể cả khi hai người thao tác cùng lúc: số lượng khả dụng không âm (BR-LOT-02), không ghi vào ngày đã khóa (BR-CLOSE-01), người mua còn hiệu lực lúc giao dịch (BR-PERM-01), không tự duyệt (P-01, GOV-RULE-01). Trích p.36.
- Người dùng không hợp lệ phải bị từ chối và có log (FR-IAM-01 p.38, Trích); mọi thao tác nhạy cảm phải lưu người, thời điểm, lý do, trước / sau (B.7 p.70, Trích).
- Giao diện ẩn nút là chưa đủ: người dùng có thể gõ thẳng URL hoặc gọi API.

## Quyết định

Kiểm **3 lớp**, lớp sau không tin lớp trước:

1. `proxy.ts`: chưa đăng nhập thì chặn.
2. Trang (`ScreenGuard`) và API route (`requireApiUser`): kiểm role.
3. **Hàm Postgres** (SECURITY DEFINER) chứa mọi luật nghiệp vụ, chạy trong một transaction, khóa dòng (`FOR UPDATE`) khi trừ số lượng. API route chỉ gọi `rpc`, không tự ghi bảng. Bị chặn thì `app_reject` ghi audit `result = blocked` kèm lý do.

Quyền DB: `authenticated` chỉ được SELECT qua RLS, **không** được INSERT / UPDATE / DELETE thẳng; hàm phải được cấp quyền từng cái (migration 0006, 0012).

## Phương án đã bỏ

| Phương án | Vì sao bỏ |
|---|---|
| Luật nằm ở service TypeScript trong API route, DB chỉ lưu | Hai request cùng lúc có thể cùng đọc số khả dụng cũ rồi cùng trừ → âm; phải tự lo khóa. Ai có key DB là bỏ qua được luật |
| Chỉ dùng RLS, không có hàm | RLS chặn được "ai thấy dòng nào", không diễn đạt được luật nhiều bước (kiểm lô 公開 + hiệu lực người mua + trừ số lượng + ghi sổ + audit) |
| Chỉ kiểm ở giao diện | Gõ URL / gọi API là qua; không có log khi bị chặn |

## Hệ quả

**Được**
- Luật đúng cả khi gọi đồng thời: test 2 kết nối thật cùng xác nhận một lô, người sau chờ khóa rồi bị `QTY_EXCEEDS`, không âm (`scripts/test-trade-concurrency.mjs`).
- Mọi lần bị chặn đều có audit — đáp ứng FR-IAM-01 và dùng làm bằng chứng nghiệm thu.
- Thông báo lỗi tiếng Nhật trả từ một chỗ (hàm DB), màn hình chỉ hiện lại.

**Mất / phải lo**
- Logic nằm trong SQL (plpgsql): đội phải viết và test SQL; test bằng script gọi hàm thật (`npm run db:test`).
- Đổi chữ ký hàm phải drop + tạo lại, và cấp quyền lại (đã gặp ở 0022, 0011).
- **`super_admin` (L8, ngoài RFP):** prototype cho role này qua mọi kiểm tra và miễn luật tách người, nên đã bỏ 2 CHECK ở DB (0015). **Thiết kế:** production không có `super_admin`; khôi phục CHECK `decided_by <> requested_by` và `checker_id <> maker_id` ở DB để hàm mới quên kiểm vẫn bị chặn (data-model G7, G11).

## Khi nào xem lại

- Luật nghiệp vụ đổi thường xuyên đến mức sửa SQL thành nút thắt — cân nhắc tách tham số ra bảng cấu hình (như ADR-0007).

## Nguồn

RFP BR-* p.36, FR-IAM-01 p.38, B.7 p.70 (Trích) · migration 0001 (`app_has_role`), 0005 (`app_reject`, `app_write_audit`), 0006 / 0012 (quyền), 0007 (`confirm_trade`), 0015 (`super_admin`) · `src/proxy.ts`, `src/lib/api/require-api-user.ts`.
