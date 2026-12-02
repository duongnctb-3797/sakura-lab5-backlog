# E-LOT-01 · Tiếp nhận lô

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-LOT Lô hàng |
| Function | F-LOT-01 |
| Feature | FT-LOT-01-01, FT-LOT-01-02, FT-LOT-01-03, FT-LOT-01-04, FT-LOT-01-05, FT-OPS-02-01, FT-OPS-02-02, FT-OPS-02-03 |
| Task LAB-1 tương ứng | E-LOT-01.1, E-LOT-01.2, E-OPS-02.1, E-OPS-02.2 |
| Màn hình | SC-LOT-01, SC-LOT-02 |
| Role | 001 Tiếp nhận (tablet hiện trường); 002, 003, 005 xem danh sách |

**User story:** Là nhân viên tiếp nhận, tôi muốn nhập lô ngay tại khu tiếp nhận và nhận mã lô duy nhất, để lô được truy vết từ điểm đầu và không phải chép lại từ phiếu giấy.

**Phạm vi:** Nhập lô có mạng (SC-LOT-02), danh sách lô (SC-LOT-01), nhập khi mất mạng: số tạm, lưu trên máy, đồng bộ, xử lý lỗi đồng bộ (ADR-0006).

**Ngoài phạm vi:** Danh mục mặt hàng SC-LOT-04→07 (chưa thành issue, dùng dữ liệu mẫu); sửa lô (E-LOT-04); thẩm định (E-LOT-02).

## Tiêu chí chấp nhận (AC)

- AC-1 Có mạng: 001 nhập đơn vị bán buôn, mặt hàng, chủ hàng, số lượng, chứng từ rồi lưu → cấp ngay mã lô L{yymmdd}-{nnnn}, lô 受付
- AC-2 Không có chứng từ → không lưu, báo thiếu
- AC-3 Thiếu trường / sai giới hạn / ACT-01 hết hiệu lực → báo lỗi chỉ rõ ô
- AC-4 Mặt hàng chưa có → chọn その他, bắt buộc tên + đơn vị; lọc được lô その他
- AC-5 Mất mạng ngắn: máy cấp số tạm TMP-…, lưu trên máy, không mất khi đổi ca; có mạng tự đồng bộ, cấp mã chính thức; bản ghi > 24 giờ bị từ chối và xử lý bằng nhập lại + 破棄
- AC-6 Cả luồng nhập lô làm được bằng bàn phím
- AC-7 Chủ hàng là thông tin tự do, không kiểm hiệu lực (P-19)
- AC-8 Mất phản hồi / bấm đúp / đồng bộ lại không tạo lô thứ hai

**Ràng buộc kỹ thuật:** Ngày cao điểm 600 lô (FIG-LOAD-01); tablet dùng chung theo ca; offline chỉ cho nhập lô và bàn giao (ADR-0006).

**Điểm chờ KH:** Q07, Q12, Q16, Q21, Q22

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-LOT-01-01 | Migration lots, items, item_categories (+ dữ liệu mẫu), temp_code, client_recorded_at, index | SC-LOT-01, SC-LOT-02 | T-P6.4-01 |
| BE | T-LOT-01-02 | ★ Hàm lot_create: chống tạo trùng, kiểm ACT-01, câu lỗi riêng, file theo path | SC-LOT-02 | T-LOT-01-01, T-LOT-03-01, T-OPS-01-01, T-PTY-02-01, T-P3.1-01, T-AUD-01-01 |
| BE | T-LOT-01-03 | API GET /api/lots/options + POST /api/lots | SC-LOT-02, SC-LOT-01, SC-LOT-03 | T-LOT-01-02, T-USR-01-02 |
| BE | T-LOT-01-04 | API GET /api/lots (phân trang, hạng mới nhất) | SC-LOT-01 | T-LOT-01-01, T-USR-01-02 |
| BE | T-LOT-01-05 | ★ Hàm lot_create_offline + API POST /api/lots/sync | SC-LOT-01, SC-LOT-02 | T-LOT-01-02, T-P3.1-01, T-AUD-01-01 |
| BE | T-LOT-01-13 | ★ Hàm lot_offline_discard + API POST /api/lots/sync/discard | SC-LOT-01 | T-LOT-01-01, T-P3.1-01, T-AUD-01-01 |
| FE | T-LOT-01-06 | Form nhập lô SC-LOT-02 | SC-LOT-02 | T-LOT-01-03, T-OPS-01-03, T-P3.1-03 |
| FE | T-LOT-01-07 | Màn SC-LOT-01 danh sách lô | SC-LOT-01 | T-LOT-01-04, T-P3.1-02, T-LOT-01-03 |
| FE | T-LOT-01-08 | ★ Lưu lô trên máy khi mất mạng (IndexedDB, số tạm, cache lựa chọn) | SC-LOT-02 | T-LOT-01-06, T-P3.1-04 |
| FE | T-LOT-01-09 | ★ Bộ đồng bộ ở khung app (gửi lần lượt, thử lại, cảnh báo đăng xuất) | SC-LOT-01, SC-LOT-02 | T-LOT-01-05, T-LOT-01-08 |
| FE | T-LOT-01-10 | Khối lô trên máy ở SC-LOT-01 (再送信, 修正, 破棄) | SC-LOT-01 | T-LOT-01-09, T-LOT-01-07, T-LOT-01-13 |
| QA | T-LOT-01-11 | ★ Thử mất mạng trên tablet thật (PoC) | SC-LOT-01, SC-LOT-02 | T-LOT-01-10 |
| QA | T-LOT-01-12 | Kiểm thử E-LOT-01 | SC-LOT-01, SC-LOT-02 | T-LOT-01-07 |
