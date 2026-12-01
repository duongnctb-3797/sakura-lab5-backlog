# E-LOT-05 · Công khai lô

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-LOT Lô hàng |
| Function | F-LOT-05 |
| Feature | FT-LOT-05-01, FT-LOT-05-03, FT-LOT-05-04 |
| Task LAB-1 tương ứng | E-LOT-05.1 |
| Màn hình | SC-LOT-03 |
| Role | 003 Giao dịch; hệ thống tự chuyển các bước còn lại |

**User story:** Là nhân viên giao dịch, tôi muốn đánh dấu lô nào đã sẵn sàng bán và thấy trạng thái lô đi đến đâu, để chỉ bán những lô đã qua tiếp nhận và xem hàng trước.

**Phạm vi:** Nút 公開する (item 26, 27), hàm lot_publish; tự chuyển 公開 ↔ 確定 theo số khả dụng (ở T-LOT-03-01).

**Ngoài phạm vi:** Bước 確定 → 引渡完了 (thuộc bàn giao E-DLV, ngoài 7 màn).

## Tiêu chí chấp nhận (AC)

- AC-1 Lô 下見済 → 003 bấm 公開 → lô 公開
- AC-2 Lô chưa 公開 → không bán được (chặn ở create_trade_draft / confirm_trade)
- AC-3 Lô 公開 hết số khả dụng → 確定; còn hàng ở lại 公開

*AC không nằm trong backlog này:* AC-4 (引渡完了) thuộc bàn giao; AC-5 (đính chính duyệt cộng lại số) thuộc E-COR-02.

**Ràng buộc kỹ thuật:** Ai công khai, lúc nào: Giả định Q13.

**Điểm chờ KH:** Q07, Q13

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-LOT-05-01 | Hàm lot_publish + API POST /api/lots/{id}/publish | SC-LOT-03 | T-LOT-03-01, T-P3.1-01, T-AUD-01-01, T-USR-01-02 |
| FE | T-LOT-05-02 | Nút công khai + hộp thoại (item 26, 27) | SC-LOT-03 | T-LOT-05-01, T-LOT-03-03 |
| QA | T-LOT-05-03 | Kiểm thử E-LOT-05 | SC-LOT-03 | T-LOT-05-02, T-TRD-01-03, T-TRD-02-01 |
