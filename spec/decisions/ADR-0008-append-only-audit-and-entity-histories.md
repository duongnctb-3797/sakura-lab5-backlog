# ADR-0008 — Truy vết: một audit log chỉ ghi thêm + bảng lịch sử riêng cho đối tượng cần xem lại

**Trạng thái:** Chấp nhận — prototype LAB-2 đã làm; phân vùng và thời hạn lưu là thiết kế
**Ngày:** 2026-11-28 (quyết định gốc: LAB-2 nguyên tắc xuyên suốt + phase 6, 2026-11-18 / 22)
**Liên quan:** B.7 p.70, FR-IAM-01, FR-AUDIT-02/03, FR-SERI-03, 08-05 p.48, TBL-ROLE-01 p.14, P-27 · màn SC-AUD-01 · [data-model.md](../system/data-model.md) D-AUDIT, D7

## Bối cảnh

- Mọi thay đổi nhạy cảm phải lưu người thực hiện, thời điểm, lý do, giá trị trước / sau (B.7 p.70, Trích). TBL-ROLE-01 (p.14) liệt kê thao tác nhạy cảm từng role: sửa lô sau xác nhận, sửa thẩm định sau khi lô vào giao dịch, hủy / sửa giao dịch, xác nhận bàn giao thiếu, mở khóa kỳ, ban hành / rollback quy tắc, cấp quyền.
- Người dùng không hợp lệ bị từ chối **và có log** (FR-IAM-01, Trích); tra cứu lại được trước / sau và lý do sửa (FR-SERI-03, Trích).
- Dữ liệu giao dịch tra cứu được 7 năm (B.7); audit log nghiệp vụ lưu 7 năm, tra online (P-27).
- Một số màn cần **xem lịch sử ngay trên màn** (lịch sử trạng thái tư cách, lịch sử đính chính, lịch sử tranh chấp, sổ số lượng lô) — đọc từ audit chung (jsonb, mọi loại thao tác lẫn nhau) thì chậm và khó hiển thị.

## Quyết định

- **`audit_logs` chung, chỉ ghi thêm:** trigger chặn UPDATE / DELETE; không có API sửa / xóa. Mỗi dòng: thời điểm, người, role lúc đó, hành động, đối tượng, mã đối tượng, ngày nghiệp vụ, bên tham gia, kết quả `ok` / `blocked`, lý do, trước / sau (jsonb).
- Ghi audit **trong cùng hàm nghiệp vụ** (cùng transaction) — thao tác thành công mà audit lỗi thì cả hai cùng hủy. Lần bị chặn cũng ghi (`app_reject`).
- **Bảng lịch sử riêng** cho đối tượng có màn xem lịch sử: `party_status_history`, `correction_events`, `dispute_events`, `lot_qty_ledger` (ADR-0004), `appraisals` (mỗi lần ghi một dòng). **Thiết kế thêm:** `trade_events` cho lịch sử giao dịch (tạo, sửa nháp, xác nhận, hủy, đính chính — trước / sau + lý do), vì FR-SERI-03 yêu cầu tra lại trước / sau và lý do mà 003 / 005 không đọc được audit chung (data-model D8, người dùng duyệt 2026-11-28). Các bảng này phục vụ màn hình; audit chung phục vụ kiểm toán.
- Xem audit (SC-AUD-01) chỉ cho 011, 009; xem không ghi audit (GĐ7-12).
- **Thiết kế thêm:** phân vùng `audit_logs` theo tháng để giữ 7 năm mà tìm vẫn nhanh (data-model D7).

## Phương án đã bỏ

| Phương án | Vì sao bỏ |
|---|---|
| Chỉ dựa vào log ứng dụng / log hạ tầng | RFP đòi audit ở mức nghiệp vụ, không chỉ log hạ tầng (p.35); log ứng dụng không có trước / sau, dễ mất khi đổi hosting |
| Trigger audit tự động trên mọi bảng | Ghi được trước / sau nhưng không biết **lý do** và **hành động nghiệp vụ** (hủy hay đính chính?); không ghi được lần bị chặn |
| Chỉ audit chung, không có bảng lịch sử riêng | Màn lịch sử phải lọc jsonb trong bảng lớn nhất hệ thống; luật "gửi lại cùng yêu cầu đính chính" (E-COR-01 AC-4) khó hiển thị |

## Hệ quả

**Được**
- Mọi thao tác nhạy cảm và mọi lần bị chặn đều có dấu vết không sửa được — dùng làm bằng chứng nghiệm thu FR-IAM-01, B.7.
- Màn chi tiết (SC-LOT-03, SC-TRD-04, SC-COR-02, SC-STL-03, SC-PTY-02) hiện lịch sử nhanh.

**Mất / phải lo**
- Ghi hai nơi (audit + lịch sử riêng): hàm nghiệp vụ phải nhớ ghi cả hai; review code phải kiểm.
- `audit_logs` lớn nhanh (700 giao dịch / ngày thường, 1,200 ngày cao điểm — FIG-LOAD-01 p.52; mỗi giao dịch nhiều dòng audit) → cần phân vùng, chính sách lưu trữ sau 7 năm theo KH (TBL-ATTACH-01 "theo policy của bên đặt hàng").
- Super_admin vẫn ghi audit với `actor_roles = {super_admin}` — nhưng production không có role này (ADR-0002).

## Khi nào xem lại

KH đưa chính sách lưu trữ chi tiết; KH trả lời Q09 (5) về bộ phận kiểm toán (role 011).

## Nguồn

RFP TBL-ROLE-01 p.14, p.35, FR-IAM-01 p.38, FR-SERI-03 p.40, 08-05 p.48, B.7 p.70 (Trích) · P-27 · migration 0005 (`audit_logs`, trigger, `app_write_audit`, `app_reject`), 0001, 0025, 0027 (bảng lịch sử), 0039 (`audit_search`).
