# P3.1 · UI và hàm DB dùng chung

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-BASE Nền tảng |
| Function | — |
| Feature | — |
| Task LAB-1 tương ứng | P3.1 |
| Màn hình | SC-LOT-01, SC-LOT-02, SC-LOT-03, SC-TRD-01, SC-TRD-02, SC-TRD-03, SC-TRD-04 |
| Role | Mọi role dùng 7 màn |

**User story:** Là người dùng hiện trường và văn phòng, tôi muốn mọi màn có cùng cách bố trí, cùng cách báo lỗi và thao tác được bằng bàn phím, để học một lần là dùng được mọi màn.

**Phạm vi:** Layout, header, bảng + bộ lọc + phân trang, form + kiểm lỗi, hộp thoại xác nhận, thông báo 5 loại, banner mất mạng; hàm DB dùng chung (ngày nghiệp vụ, khóa ngày, sinh mã, kiểm số).

**Ngoài phạm vi:** Màn khóa / mở khóa ngày (E-STL-02, ngoài 7 màn) — chỉ làm bảng day_locks và hàm kiểm.

## Tiêu chí chấp nhận (AC)

- AC-1 Mọi thao tác ghi qua hộp thoại xác nhận; Enter xác nhận, Esc đóng; lỗi server hiện trong hộp thoại
- AC-2 Lỗi và cảnh báo không dùng toast; lỗi tải có nút 再読み込み; bấm gửi còn lỗi → focus ô lỗi đầu
- AC-3 Mất mạng → banner + khóa nút ghi ở màn không làm offline
- AC-4 Ngày nghiệp vụ = ngày JST hiện tại; ngày đã khóa thì mọi hàm ghi của ngày đó bị chặn

**Ràng buộc kỹ thuật:** WCAG 2.1 AA (P-17); tablet hiện trường chữ lỗi 16px.

**Điểm chờ KH:** Q12, Q15

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-P3.1-01 | Hàm DB dùng chung: ngày nghiệp vụ, day_locks + app_day_guard, sinh mã, kiểm số | — | T-P6.4-01 |
| FE | T-P3.1-02 | Layout, header, bảng + bộ lọc trên URL + phân trang | SC-LOT-01, SC-TRD-01 | T-P6.4-01 |
| FE | T-P3.1-03 | Form, hộp thoại xác nhận, 5 loại thông báo | SC-LOT-02, SC-TRD-02, SC-TRD-04 | T-P3.1-02 |
| FE | T-P3.1-04 | Banner mất mạng và khóa nút ghi | SC-LOT-03, SC-TRD-02, SC-TRD-04 | T-P3.1-02 |
| QA | T-P3.1-05 | Kiểm thử UI chung: bàn phím, a11y, tablet | SC-LOT-02, SC-TRD-02 | T-P3.1-03, T-P3.1-04, T-LOT-01-06, T-LOT-01-07, T-LOT-03-03, T-TRD-01-09, T-TRD-01-11, T-TRD-03-02, T-TRD-04-03 |
