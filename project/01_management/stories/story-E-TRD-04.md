# E-TRD-04 · Tra cứu, lịch sử giao dịch

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-TRD Giao dịch |
| Function | F-TRD-04 |
| Feature | FT-TRD-04-01, FT-TRD-04-02 |
| Task LAB-1 tương ứng | E-TRD-04.1 |
| Màn hình | SC-TRD-04 |
| Role | 003 Giao dịch, 005 Đối soát (xem) |

**User story:** Là nhân viên đối soát, tôi muốn mở một giao dịch và thấy nội dung, trạng thái, ai làm gì lúc nào kèm giá trị trước / sau và lý do, để truy được mọi thay đổi khi đối soát.

**Phạm vi:** Trang SC-TRD-04: vùng A (đầu trang), B (thông báo), C (nội dung), E (lịch sử); bảng trade_events và API đọc chi tiết.

**Ngoài phạm vi:** Sửa nháp / xác nhận (E-TRD-01), hủy (E-TRD-02), gửi đính chính (E-COR-01).

## Tiêu chí chấp nhận (AC)

- AC-1 003 / 005 mở giao dịch → thấy nội dung gốc và giá trị hiệu lực khi có đính chính đã duyệt
- AC-2 Lịch sử hiện mọi thao tác (tạo, sửa nháp, xác nhận, hủy, 5 bước đính chính) với người, giờ, trước → sau, lý do; dòng đính chính link tới yêu cầu
- AC-3 Ngày đã khóa → dòng thông báo theo trạng thái, ẩn nút sửa / xác nhận / hủy
- AC-4 Mã không có hoặc sai dạng → 「取引が見つかりません」

**Ràng buộc kỹ thuật:** Lịch sử chỉ ghi thêm (ADR-0008); 003 / 005 không đọc audit_logs nên dùng bảng riêng trade_events (D8).

**Điểm chờ KH:** —

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-TRD-04-01 | Bảng trade_events và ghi ở 7 hàm | SC-TRD-04 | T-TRD-01-01 |
| BE | T-TRD-04-02 | API GET /api/trades/{id} | SC-TRD-04 | T-TRD-04-01, T-USR-01-02 |
| FE | T-TRD-04-03 | SC-TRD-04 khung trang, vùng A, B, C | SC-TRD-04 | T-TRD-04-02, T-P3.1-03, T-P3.1-04 |
| FE | T-TRD-04-04 | SC-TRD-04 vùng E lịch sử (item 28–30) | SC-TRD-04 | T-TRD-04-02 |
| QA | T-TRD-04-05 | Kiểm thử E-TRD-04 | SC-TRD-04 | T-TRD-04-04, T-TRD-01-13, T-TRD-02-02, T-COR-01-02 |
