# Sakura LAB-5 Backlog

**Dự án:** Hệ thống hỗ trợ nghiệp vụ chợ bán buôn thủy sản Sakura · **Mã học viên:** Duongntcb · **Đề:** Product A

Bài tập đào tạo AIDD: mọi tổ chức và số liệu đều hư cấu. Repo chỉ chứa nội dung tự viết; RFP chỉ dẫn bằng mã (FR-, BR-, NFR-, FIG-…), không trích nguyên văn.

## Tổng quan

- **Bản LAB-4 làm đầu vào:** bộ thiết kế LAB-4 nộp ngày **2026-11-28** (7 màn Lô hàng + Giao dịch), chép nguyên vào [`spec/`](spec/).
- **PREMISE.md:** spec LAB-4 **không thay đổi**. Có 7 giả định bổ sung (A1–A7) cho chỗ spec để ngỏ và 12 hướng đã chốt khi break (H1–H12), trong đó phạm vi = 7 màn LAB-4 + phần nền tảng chúng gọi (H1; 完納奨励金 nằm ngoài, xem [task-breakdown §3](task-breakdown.md#3-hạng-mục-chịu-ràng-buộc-đặc-thù-của-đề)).
- **Backlog:** **3 epic** · 16 story · 44 nhóm BE / FE / QA / Infra · 74 task; tổng 137 issue lồng nhau (3 + 16 + 44 + 74, sub-issue). **258 SWP · 516 giờ** (k = 2.0 giờ / SWP).
- **Sprint giả lập:** **Sprint 1, 2027-02-15 → 2027-02-26** (dời ra sau Tết Nguyên đán). Cam kết 32 task / 194 giờ, xong 31 task; 1 task lệch giờ. Báo cáo: [progress-report.md](progress-report.md).

## Link

| Mục | Link |
| --- | --- |
| Repo | https://github.com/duongnctb-3797/sakura-lab5-backlog |
| GitHub Project | https://github.com/users/duongnctb-3797/projects/1 |
| Báo cáo HTML của skill chấm SWP (trong repo) | [`swp-report/index.html`](swp-report/index.html) · xem trên trình duyệt: [htmlpreview](https://htmlpreview.github.io/?https://github.com/duongnctb-3797/sakura-lab5-backlog/blob/main/swp-report/index.html) |

Đã mở thử cả ba link bằng cửa sổ ẩn danh (Edge InPrivate, không đăng nhập GitHub) ngày 2026-12-02: đều xem được.

## Cấu trúc repo

| File / thư mục | Nội dung |
| --- | --- |
| `README.md` | File này |
| [`PREMISE.md`](PREMISE.md) | Tiền đề: spec thêm / bỏ / sửa so với LAB-4, giả định bổ sung, hướng đã chốt |
| [`task-breakdown.md`](task-breakdown.md) | Nguyên tắc chia task, Spec → issue, hạng mục ràng buộc đặc thù, chỗ hở của spec LAB-4; phụ lục: danh sách task, kiểm không sót, việc chưa thành issue |
| [`estimate.md`](estimate.md) | Issue mẫu Leader review, cách quy ra giờ, tổng theo epic, so với estimate LAB-1 |
| [`progress-report.md`](progress-report.md) | Báo cáo tiến độ Sprint 1 (giả lập): trạng thái, burndown, rủi ro trễ |
| [`AI-report.md`](AI-report.md) | Cách dùng AI: skill, prompt, review, lỗi AI và cách xử lý |
| [`swp-report/`](swp-report/) | Báo cáo HTML của skill chấm SWP (`index.html`), điểm từng task (`scores.json`), số liệu LAB-1 để so (`lab1-reference.json`) |
| [`skills/`](skills/) | Skill tự viết `work-point-scoring`: thang chấm SWP, cách chọn mẫu, quy giờ, script sinh báo cáo |
| [`backlog/`](backlog/) | Nguồn duy nhất của backlog (JSON): epic → story → nhóm → task, AC, phụ thuộc, mã spec, số issue |
| [`scripts/`](scripts/) | Script Python: kiểm không sót, sinh Markdown, đẩy issue / field lên GitHub, giả lập sprint, vẽ burndown |
| [`progress/`](progress/) | Đầu vào và kết quả giả lập Sprint 1: kế hoạch, log từng task, hình burndown |
| [`project/`](project/) | Tài liệu quản lý: tổng quan Project, lịch sprint và mốc, danh sách task, 16 file story |
| [`spec/`](spec/) | Bộ thiết kế LAB-4 (screen spec, detail design, wireframe, data-model, ma trận quyền, 8 ADR), giữ nguyên bản nộp |
| `.gitignore` | Bỏ qua file cache của Python |

## Spec → epic

| Spec (mã / file LAB-4, hoặc dòng PREMISE) | Epic trên Project | Ghi chú (ràng buộc đặc thù) |
| --- | --- | --- |
| SC-LOT-01 Danh sách lô | [#2 — E-LOT Lô hàng](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/2) | Khối lô ghi lúc mất mạng (ADR-0006) |
| SC-LOT-02 Tiếp nhận lô | [#2 — E-LOT Lô hàng](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/2) | Mất mạng: đồng bộ idempotent, bản ghi ≤ 24 giờ (ADR-0006); chống tạo trùng |
| SC-LOT-03 Chi tiết lô | [#2 — E-LOT Lô hàng](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/2) | Sổ số lượng, chặn âm khi đồng thời (ADR-0004) |
| SC-TRD-01 Danh sách giao dịch | [#3 — E-TRD Giao dịch](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/3) | Tải giờ cao điểm (NFR-PERF) |
| SC-TRD-02 Giao dịch thỏa thuận | [#3 — E-TRD Giao dịch](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/3) | ACT-02 / 03 / 04 không gộp (ADR-0003); hạn mức ACT-03 chỉ cảnh báo; chống tạo trùng |
| SC-TRD-03 Kết quả đấu giá | [#3 — E-TRD Giao dịch](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/3) | Giờ đấu giá trong ngày nghiệp vụ (ADR-0005) |
| SC-TRD-04 Chi tiết giao dịch (gồm khối gửi đính chính, PREMISE H4) | [#3 — E-TRD Giao dịch](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/3) | Nhãn trạng thái theo FIG-012; hai người xác nhận cùng lô |
| `_common`, data-model, permissions-matrix, architecture, ADR-0001 / 0002 / 0003 / 0008 (phần 7 màn cùng dùng) | [#1 — E-BASE Nền tảng](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/1) | Audit chỉ ghi thêm (ADR-0008); kiểm hiệu lực 3 loại người mua (ADR-0003) |
| PREMISE A3 (môi trường dev + staging, CI) | [#1 — E-BASE Nền tảng](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/1) | — |
| ADR-0007 (quy tắc có phiên bản, gồm 完納奨励金) | Không có epic | Ràng buộc đặc thù của đề cho Product A; ngoài phạm vi 7 màn (PREMISE H1). Lý do: [task-breakdown §3](task-breakdown.md#3-hạng-mục-chịu-ràng-buộc-đặc-thù-của-đề) |

Chi tiết từng file spec → story / issue: [task-breakdown §2](task-breakdown.md#2-spec--issue).
