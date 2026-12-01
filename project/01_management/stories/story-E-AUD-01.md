# E-AUD-01 · Ghi audit log

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-BASE Nền tảng |
| Function | F-AUD-01 |
| Feature | FT-AUD-01-01 |
| Task LAB-1 tương ứng | E-AUD-01.1 |
| Màn hình | — (không có màn riêng) |
| Role | Hệ thống; 011, 009 đọc |

**User story:** Là người kiểm toán, tôi muốn mọi thao tác ghi và mọi lần bị từ chối được ghi lại không sửa / xóa được, để truy được ai làm gì, lúc nào, trước / sau ra sao.

**Phạm vi:** Bảng audit_logs chỉ ghi thêm, app_reject, quyền đọc, phân vùng theo tháng.

**Ngoài phạm vi:** Màn tra cứu audit E-AUD-02 (chưa thành issue).

## Tiêu chí chấp nhận (AC)

- AC-1 Mọi hàm ghi của 7 màn ghi audit ok kèm trước / sau
- AC-2 Mọi lần hàm DB từ chối ghi audit blocked + lý do
- AC-3 Không ai (kể cả hàm) UPDATE / DELETE được audit_logs; chỉ 011, 009 đọc

**Ràng buộc kỹ thuật:** Chỉ ghi thêm (ADR-0008); lưu và tra 7 năm (P-27).

**Điểm chờ KH:** —

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-AUD-01-01 | ★ audit_logs chỉ ghi thêm, app_reject, phân vùng theo tháng | — | T-P6.4-01 |
| QA | T-AUD-01-02 | Kiểm thử E-AUD-01 | — | T-AUD-01-01, T-LOT-01-02, T-TRD-01-03, T-TRD-02-01, T-LOT-04-01 |
