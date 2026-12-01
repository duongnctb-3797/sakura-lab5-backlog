# E-LOT-02 · Ghi kết quả thẩm định

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-LOT Lô hàng |
| Function | F-LOT-02 |
| Feature | FT-LOT-02-01, FT-LOT-02-02, FT-LOT-05-02 |
| Task LAB-1 tương ứng | E-LOT-02.1 |
| Màn hình | SC-LOT-03 |
| Role | 002 Thẩm định (tablet) |

**User story:** Là người thẩm định, tôi muốn ghi kết quả đánh giá bằng mắt ngay cạnh lô hàng, để phán đoán của con người được lưu lại, truy được ai đánh giá và lúc nào.

**Phạm vi:** Vùng B của SC-LOT-03 (item 19–25); bảng hạng do chợ cấu hình; lô 受付 → 下見済 khi ghi lần đầu.

**Ngoài phạm vi:** Màn cấu hình hạng (chưa thành issue, dùng dữ liệu mẫu); chấm điểm / gợi ý tự động (không làm).

## Tiêu chí chấp nhận (AC)

- AC-1 002 ghi hạng (chọn từ danh sách) + ghi chú → lưu người, giờ; lô 受付 chuyển 下見済
- AC-2 Kết quả chỉ để truy vết, không vào tính toán
- AC-3 Lô đã có giao dịch 確定 / 更正 → sửa bắt buộc lý do, audit trước / sau; mỗi lần ghi là một dòng mới
- AC-4 Mất mạng → không ghi được, hiện báo mất kết nối

**Ràng buộc kỹ thuật:** Danh sách hạng do chợ cấu hình (Giả định Q19, D4).

**Điểm chờ KH:** Q13, Q19

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-LOT-02-01 | Bảng appraisal_grades + hàm lot_record_appraisal + API POST /api/lots/{id}/appraisal | SC-LOT-03 | T-LOT-01-01, T-LOT-04-01, T-P3.1-01, T-AUD-01-01, T-USR-01-02 |
| FE | T-LOT-02-02 | Vùng thẩm định SC-LOT-03 (item 19–25) | SC-LOT-03 | T-LOT-02-01, T-LOT-03-03 |
| QA | T-LOT-02-03 | Kiểm thử E-LOT-02 | SC-LOT-03 | T-LOT-02-02 |
