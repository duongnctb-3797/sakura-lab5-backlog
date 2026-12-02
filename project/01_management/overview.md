# Overview — LAB-5 backlog

## 1. Dự án

Product A — hệ thống hỗ trợ nghiệp vụ chợ bán buôn thủy sản Sakura. Bài tập đào tạo AIDD; mọi tổ chức, số liệu đều hư cấu. Backlog này chia việc để **làm 7 màn Lô + Giao dịch đúng bộ thiết kế LAB-4** (`spec/`) và phần nền tảng 7 màn gọi.

## 2. Phạm vi

- Trong backlog: SC-LOT-01 / 02 / 03, SC-TRD-01 / 02 / 03 / 04; đăng nhập và quyền, kiểm hiệu lực bên tham gia, audit, đính kèm file, UI và hàm DB dùng chung, môi trường và CI.
- Ngoài backlog: xem [task-breakdown Phụ lục C](../../task-breakdown.md#phụ-lục-c-chưa-thành-issue-vì-sao).

## 3. Công cụ quản lý ticket

| Mục | Giá trị |
|---|---|
| Repo | https://github.com/duongnctb-3797/sakura-lab5-backlog |
| Project | https://github.com/users/duongnctb-3797/projects/1 (public) |
| Cấu trúc issue | Epic → Story → nhóm BE / FE / QA / Infra → task (sub-issue) |
| Field | Status (Todo / In Progress / In Review / Done) · Sprint (Iteration) · SWP · Giờ ước lượng · Phụ trách giả định |
| Nhãn | `epic` · `story` · `nhom` · `task` · `be` / `fe` / `qa` / `infra` · `rang-buoc-dac-thu` · `blocked` · nhãn màn hình `SC-…` |

## 4. Vai trò và phân công (giả định)

| Phase | Ai làm | Ghi chú |
|---|---|---|
| Thiết kế chi tiết | Xong ở LAB-4 | `spec/` |
| Phát triển | BE-1, BE-2, FE-1, FE-2 | Infra do BE-1 kiêm |
| Kiểm thử | QA-1, QA-2 | Mỗi story một task kiểm thử + task QA đặc thù |
| Review / nghiệm thu | Leader (người dùng) | Review mẫu SWP (bước 3), kịch bản sprint (bước 5) |

Tên người là giả định (đề không cho đội thật); dùng để giả lập sprint và chia sức chứa.
