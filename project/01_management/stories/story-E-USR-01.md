# E-USR-01 · Đăng nhập theo role

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-BASE Nền tảng |
| Function | F-USR-01 |
| Feature | FT-USR-01-01 |
| Task LAB-1 tương ứng | E-USR-01.1 |
| Màn hình | SC-USR-01 |
| Role | Mọi role nội bộ dùng 7 màn: 001, 002, 003, 004, 005 |

**User story:** Là người dùng nội bộ, tôi muốn đăng nhập và chỉ thấy đúng phần việc của role mình, để nghiệp vụ nhạy cảm được bảo vệ và mọi thao tác gắn với đúng người làm.

**Phạm vi:** Đăng nhập / đăng xuất, menu theo role, kiểm quyền 3 lớp (_common §1), lớp API chung, trang lỗi 401 / 403 / 404.

**Ngoài phạm vi:** MFA, timeout theo role, khóa tạm, log bất thường (E-USR-01.2 — chưa thành issue); quản lý tài khoản (E-USR-02).

## Tiêu chí chấp nhận (AC)

- AC-1 Tài khoản hợp lệ → vào mục đầu của menu role; menu chỉ có chức năng role được dùng
- AC-2 Sai thông tin / tài khoản tạm dừng → từ chối, ghi log
- AC-6 Chưa đăng nhập mở thẳng URL màn trong → về màn đăng nhập, không lộ dữ liệu; hết phiên → đăng nhập lại rồi quay về màn cũ
- AC-7 Role không được mở màn / gọi API → 403 với câu tiếng Nhật; production không có role super_admin

*AC không nằm trong backlog này:* AC-3 (MFA), AC-4 (khóa tạm), AC-5 (timeout) thuộc E-USR-01.2 — chưa thành issue.

**Ràng buộc kỹ thuật:** Kiểm quyền 3 lớp: đăng nhập · role ở trang / API · hàm DB + RLS (ADR-0002).

**Điểm chờ KH:** Q08, Q12

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-USR-01-01 | Auth, profiles + role, app_has_role, app_is_internal, RLS nền | SC-USR-01 | T-P6.4-01 |
| BE | T-USR-01-02 | Lớp API chung: requireApiUser, chặn khác origin, rpcResponse, lỗi 500 có câu | SC-LOT-01, SC-TRD-01 | T-USR-01-01 |
| FE | T-USR-01-03 | Màn đăng nhập, menu theo role, xử lý 401 / 403 / 404 | SC-USR-01 | T-USR-01-01, T-P3.1-02 |
| QA | T-USR-01-04 | Kiểm thử E-USR-01 + ma trận quyền 7 màn | SC-USR-01 | T-USR-01-03, T-LOT-01-06, T-LOT-01-07, T-LOT-03-03, T-TRD-01-09, T-TRD-01-11, T-TRD-03-02, T-TRD-04-03 |
