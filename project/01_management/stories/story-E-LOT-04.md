# E-LOT-04 · Sửa lô có lý do

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-LOT Lô hàng |
| Function | F-LOT-04 |
| Feature | FT-LOT-04-01 |
| Task LAB-1 tương ứng | E-LOT-04.1 |
| Màn hình | SC-LOT-03 |
| Role | 001 Tiếp nhận, 005 Đối soát |

**User story:** Là nhân viên tiếp nhận hoặc đối soát, tôi muốn sửa thông tin lô nhập sai kèm lý do, để dữ liệu đúng mà vẫn truy được ai sửa gì.

**Phạm vi:** Khối sửa vùng A (item 10–18) và hàm lot_update.

**Ngoài phạm vi:** Màn lịch sử sửa lô trên SC-LOT-03 (NI-03, chưa thành issue; lịch sử nằm trong audit).

## Tiêu chí chấp nhận (AC)

- AC-1 001 / 005 sửa mặt hàng, chủ hàng, đơn vị (その他), số lượng ban đầu kèm lý do → lưu, audit trước / sau
- AC-2 Lô có giao dịch 確定 / 更正 → không đổi số lượng (dùng đính chính); lô chỉ có nháp → đổi được số lượng
- AC-3 Lô có giao dịch chưa hủy kể cả nháp → không đổi đơn vị
- AC-4 Ngày của lô đã khóa → không sửa được

**Ràng buộc kỹ thuật:** Hai vị từ khác nhau cho số lượng và đơn vị (người dùng duyệt 2026-11-28 #9).

**Điểm chờ KH:** Q07, Q16, Q22

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-LOT-04-01 | Hàm lot_update hai vị từ + API PATCH /api/lots/{id} | SC-LOT-03 | T-LOT-03-01, T-TRD-01-01, T-P3.1-01, T-AUD-01-01, T-USR-01-02 |
| FE | T-LOT-04-02 | Khối sửa lô SC-LOT-03 (item 10–18) | SC-LOT-03 | T-LOT-04-01, T-LOT-03-03 |
| QA | T-LOT-04-03 | Kiểm thử E-LOT-04 | SC-LOT-03 | T-LOT-04-02, T-TRD-01-02, T-TRD-01-03 |
