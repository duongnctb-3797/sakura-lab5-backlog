# E-PTY-02 · Kiểm tra hiệu lực bên tham gia

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-BASE Nền tảng |
| Function | F-PTY-02 |
| Feature | FT-PTY-02-01, FT-PTY-02-03 |
| Task LAB-1 tương ứng | E-PTY-02.1 |
| Màn hình | SC-TRD-02, SC-TRD-03, SC-LOT-02 |
| Role | 003 Giao dịch, 001 Tiếp nhận (người bị ảnh hưởng; hệ thống tự kiểm) |

**User story:** Là nhân viên giao dịch, tôi muốn hệ thống tự kiểm tra tư cách của bên tham gia lúc xác nhận, để không giao dịch với bên đã hết quyền.

**Phạm vi:** Bảng parties một bảng theo loại ACT (ADR-0003), hàm app_party_is_valid, dữ liệu mẫu bên tham gia.

**Ngoài phạm vi:** Màn hồ sơ bên tham gia E-PTY-01 (chưa thành issue, dùng dữ liệu mẫu); kiểm lúc bàn giao FT-PTY-02-02 (ngoài 7 màn). Cảnh báo hạn mức ACT-03 làm ở T-TRD-01-04.

## Tiêu chí chấp nhận (AC)

- AC-1 Bên tham gia hết hiệu lực / tạm đình chỉ lúc xác nhận → từ chối, hiện lý do, không có nút vượt chặn
- AC-2 Kiểm theo trạng thái và kỳ hiệu lực tại thời điểm xác nhận (không phải lúc tạo nháp)
- AC-3 ACT-02 theo quy tắc giấy phép, ACT-03 theo quy tắc chấp thuận, ACT-04 theo đăng ký — ba loại không gộp

*AC không nằm trong backlog này:* AC-4 (bàn giao) ngoài 7 màn; AC-5 (hạn mức ACT-03) ở E-TRD-01.

**Ràng buộc kỹ thuật:** ACT-02 仲卸 (許可), ACT-03 売買参加者 (承認), ACT-04 買出人 (登録) là ba nhóm khác nhau (RFP p.18, p.62).

**Điểm chờ KH:** Q09, Q10

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-PTY-02-01 | ★ Bảng parties theo loại ACT, app_party_is_valid, dữ liệu mẫu | SC-TRD-02, SC-TRD-03, SC-LOT-02 | T-P6.4-01 |
| QA | T-PTY-02-02 | ★ Kiểm thử hiệu lực ba loại người mua | SC-TRD-02, SC-TRD-03 | T-TRD-01-03, T-TRD-01-09 |
