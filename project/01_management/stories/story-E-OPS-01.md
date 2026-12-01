# E-OPS-01 · Đính kèm file dùng chung

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-BASE Nền tảng |
| Function | F-OPS-01 |
| Feature | FT-OPS-01-01, FT-OPS-01-02 |
| Task LAB-1 tương ứng | E-OPS-01.1 |
| Màn hình | SC-LOT-02, SC-LOT-03, SC-TRD-04 |
| Role | 001 (chứng từ lô), 003 / 005 (bằng chứng đính chính); người mở được bản ghi gốc thì xem được file |

**User story:** Là nhân viên tiếp nhận / giao dịch, tôi muốn đính kèm file thật (ảnh, PDF) và mở lại được, để chứng từ đi cùng bản ghi suốt thời gian phải lưu.

**Phạm vi:** Bảng attachments (D1), kho file riêng tư, API xin link tải lên, API xem file, component chọn / tải file, job dọn file tạm. Story thêm theo quyết định #13.

**Ngoài phạm vi:** Chuyển lưu trữ lạnh FT-OPS-01-03 (ảnh bàn giao / tranh chấp, ngoài 7 màn).

## Tiêu chí chấp nhận (AC)

- AC-1 Chọn file cộng dồn, mỗi file có 削除; ≤ 10MB, JPEG / PNG / HEIC / PDF, tên ≤ 200; số file tối đa theo màn
- AC-2 File tải thẳng lên kho qua link ngắn hạn, không qua API route
- AC-3 Người mở được bản ghi gốc thì mở được file; người khác bị chặn
- AC-4 File tạm không gắn vào bản ghi nào sau 24 giờ bị dọn

**Ràng buộc kỹ thuật:** Lưu 7 năm cho chứng từ lô, bằng chứng đính chính (Giả định Q23); không xóa cứng.

**Điểm chờ KH:** Q21, Q23

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-OPS-01-01 | Bảng attachments, kho file, API POST /api/attachments/upload-url, job dọn file tạm | SC-LOT-02, SC-TRD-04 | T-P6.4-01, T-USR-01-02 |
| BE | T-OPS-01-02 | API GET /api/attachments/{id} kiểm role theo loại file | SC-LOT-03, SC-TRD-04 | T-OPS-01-01 |
| FE | T-OPS-01-03 | Component chọn và tải file | SC-LOT-02, SC-TRD-04 | T-OPS-01-01, T-P3.1-03 |
| QA | T-OPS-01-04 | Kiểm thử E-OPS-01 | SC-LOT-02, SC-LOT-03, SC-TRD-04 | T-OPS-01-03 |
