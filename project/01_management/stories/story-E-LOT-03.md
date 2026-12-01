# E-LOT-03 · Số lượng khả dụng và trang chi tiết lô

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-LOT Lô hàng |
| Function | F-LOT-03 |
| Feature | FT-LOT-03-01, FT-LOT-03-02, FT-LOT-03-03, FT-LOT-03-04 |
| Task LAB-1 tương ứng | E-LOT-03.1, E-LOT-03.2 |
| Màn hình | SC-LOT-03 |
| Role | 003 Giao dịch, 004 Bàn giao; 001, 002, 005 xem |

**User story:** Là nhân viên giao dịch, tôi muốn hệ thống giữ đúng số lượng còn bán được của từng lô, để không bán vượt số hàng thực có.

**Phạm vi:** Sổ số lượng (trừ, hoàn, điều chỉnh, chặn âm); API đọc chi tiết lô; khung trang SC-LOT-03, vùng A (phần xem), C (nút mở form bán), D, E, F.

**Ngoài phạm vi:** Hủy giao dịch (E-TRD-02), duyệt đính chính (E-COR-02) — story này chỉ lo phần số lượng.

## Tiêu chí chấp nhận (AC)

- AC-1 Giao dịch / đấu giá được xác nhận → trừ đúng số đã bán
- AC-2 Thao tác làm số khả dụng âm → chặn, hiện lý do
- AC-3 Hủy giao dịch → hoàn đúng số lượng hiệu lực
- AC-5 Mở chi tiết lô → thấy số khả dụng và sổ; mỗi dòng truy về giao dịch hoặc yêu cầu đính chính
- AC-6 Ngày của lô đã khóa → hiện dòng thông báo, ẩn sửa / thẩm định / công khai

*AC không nằm trong backlog này:* AC-4 (điều chỉnh khi đính chính được duyệt) thuộc E-COR-02, ngoài backlog; sổ vẫn có reason cho đính chính để E-COR-02 dùng.

**Ràng buộc kỹ thuật:** Sổ chỉ ghi thêm, không ghi đè (ADR-0004); số khả dụng không bao giờ âm.

**Điểm chờ KH:** Q07

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-LOT-03-01 | ★ Sổ lot_qty_ledger, chặn âm, app_recompute_lot_status | SC-LOT-03 | T-LOT-01-01, T-TRD-01-01 |
| BE | T-LOT-03-02 | API GET /api/lots/{id} (dayLocked, unitLocked, 404) | SC-LOT-03 | T-LOT-03-01, T-USR-01-02, T-OPS-01-01 |
| FE | T-LOT-03-03 | SC-LOT-03 khung trang: thông tin, số lượng, sổ, chứng từ, giao dịch của lô | SC-LOT-03 | T-LOT-03-02, T-OPS-01-02, T-P3.1-03, T-P3.1-04 |
| QA | T-LOT-03-04 | Kiểm thử E-LOT-03 | SC-LOT-03 | T-LOT-03-03, T-TRD-01-03, T-TRD-02-01 |
