# P6.4 · Môi trường và CI

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-BASE Nền tảng |
| Function | — |
| Feature | — |
| Task LAB-1 tương ứng | P6.3, P6.4 |
| Màn hình | — (không có màn riêng) |
| Role | Team phát triển |

**User story:** Là thành viên team, tôi muốn môi trường dev / staging và CI dựng sẵn từ đầu, để mỗi thay đổi được kiểm tự động trước khi merge.

**Phạm vi:** Phần môi trường cần cho 7 màn: Next.js + Supabase + Vercel, đường chạy migration, CI. Mã LAB-1 P6.3 (database, lưu trữ file) và P6.4 (CI / CD), chỉ phần dev / staging.

**Ngoài phạm vi:** Production hardening (DNS / WAF, giám sát, backup, runbook — P6.1, P6.2, P6.5→P6.7) — chưa thành issue.

## Tiêu chí chấp nhận (AC)

- AC-1 Môi trường dev và staging chạy được app + DB + kho file; migration chạy tự động theo thứ tự
- AC-2 Mỗi pull request chạy lint, typecheck, unit test, test hàm DB, kiểm migration; đỏ thì không merge

**Ràng buộc kỹ thuật:** Nền tảng theo ADR-0001.

**Điểm chờ KH:** —

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| Infra | T-P6.4-01 | Dựng Next.js + Supabase (dev, staging) + Vercel, đường chạy migration | — | — |
| Infra | T-P6.4-02 | CI: lint, typecheck, unit test, test hàm DB, kiểm migration | — | T-P6.4-01 |
