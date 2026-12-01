# E-TRD-02 · Hủy giao dịch

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-TRD Giao dịch |
| Function | F-TRD-02 |
| Feature | FT-TRD-02-01 |
| Task LAB-1 tương ứng | E-TRD-02.1 |
| Màn hình | SC-TRD-04 |
| Role | 003 Giao dịch |

**User story:** Là nhân viên giao dịch, tôi muốn hủy giao dịch nhập sai khi ngày chưa khóa, kèm lý do, để số lượng lô được trả lại đúng và lịch sử vẫn còn.

**Phạm vi:** Nút 取り消す (item 5), hộp thoại 41, hàm cancel_trade.

**Ngoài phạm vi:** Sửa sau khi khóa ngày (đi đường đính chính, E-COR-01).

## Tiêu chí chấp nhận (AC)

- AC-1 Nháp hoặc 確定, ngày chưa khóa, chưa giao → 003 hủy có lý do → 取消, lưu người / giờ / lý do
- AC-2 Hủy giao dịch 確定 → trả về lô đúng số lượng hiệu lực (gốc + đính chính đã duyệt), sổ có dòng 取引取消; lô đang 確定 vì bán hết → về 公開
- AC-3 Ngày đã khóa / đã giao / đang 更正 → không hủy được, hiện lý do
- AC-4 Lý do bắt buộc, ≤ 500 ký tự

**Ràng buộc kỹ thuật:** Hủy cả 確定: Giả định Q11 (2).

**Điểm chờ KH:** Q11 (2)

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-TRD-02-01 | Hàm cancel_trade + API POST /api/trades/{id}/cancel | SC-TRD-04 | T-TRD-01-03, T-TRD-04-01, T-USR-01-02 |
| FE | T-TRD-02-02 | Nút hủy + hộp thoại 41 | SC-TRD-04 | T-TRD-02-01, T-TRD-04-03 |
| QA | T-TRD-02-03 | Kiểm thử E-TRD-02 | SC-TRD-04 | T-TRD-02-02 |
