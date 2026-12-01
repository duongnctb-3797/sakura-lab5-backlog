# E-COR-01 · Gửi đính chính (phần trên SC-TRD-04)

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-TRD Giao dịch |
| Function | F-COR-01 |
| Feature | FT-COR-01-01 |
| Task LAB-1 tương ứng | E-COR-01.1 |
| Màn hình | SC-TRD-04 |
| Role | 003 Giao dịch, 005 Đối soát |

**User story:** Là nhân viên giao dịch hoặc đối soát, tôi muốn gửi yêu cầu sửa giao dịch đã xác nhận kèm lý do và bằng chứng, để sai sót được sửa công khai, có người duyệt, không sửa âm thầm.

**Phạm vi:** Khối F (item 31–39) và hộp thoại 43 trên SC-TRD-04; hàm request_correction. Đặt dưới epic Giao dịch theo quyết định #11.

**Ngoài phạm vi:** Danh sách, gửi lại, duyệt yêu cầu (SC-COR-01, SC-COR-02, E-COR-02) — chưa thành issue.

## Tiêu chí chấp nhận (AC)

- AC-1 Giao dịch 確定 → 003 / 005 gửi số lượng, đơn giá mới, lý do, bằng chứng → tạo yêu cầu riêng, giao dịch → 更正, số liệu gốc không đổi
- AC-2 Thiếu bằng chứng → không gửi được
- AC-3 Ngày đã khóa → vẫn gửi được (đường duy nhất sau khóa)
- AC-4 Giá trị mới giống hiện tại, nhỏ hơn số đã giao, hoặc đang có yêu cầu mở → từ chối, hiện lý do

**Ràng buộc kỹ thuật:** Bằng chứng: 1 file, ≤ 10MB, JPEG / PNG / HEIC / PDF, lưu 7 năm (Giả định Q23).

**Điểm chờ KH:** — (dựa trên P-01)

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-COR-01-01 | Hàm request_correction + API POST /api/corrections nhận file thật | SC-TRD-04 | T-TRD-04-01, T-OPS-01-01, T-P3.1-01, T-AUD-01-01 |
| FE | T-COR-01-02 | Khối đính chính (item 31–39) + hộp thoại 43 | SC-TRD-04 | T-COR-01-01, T-OPS-01-03, T-TRD-04-03 |
| QA | T-COR-01-03 | Kiểm thử E-COR-01 (phần SC-TRD-04) | SC-TRD-04 | T-COR-01-02 |
