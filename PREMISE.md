# PREMISE — Tiền đề của backlog LAB-5

Product A: hệ thống hỗ trợ nghiệp vụ chợ bán buôn thủy sản Sakura. Tài liệu đào tạo AIDD, mọi tổ chức và số liệu đều hư cấu. Tiền đề của bộ thiết kế (LAB-1 → LAB-4): [spec/PREMISE.md](spec/PREMISE.md). File này chỉ ghi những gì LAB-5 đặt thêm.

Loại: **Giả định** = đề / RFP không nói, team chốt · **Quyết định** = người dùng (vai Leader) chọn khi lập backlog.

## 1. Đầu vào

| Mục | Giá trị |
|---|---|
| Bộ thiết kế | LAB-4 bản cuối, chép nguyên vào `spec/` (7 màn Lô + Giao dịch: screen spec, detail design, wireframe; data-model, ma trận quyền, 8 ADR) |
| Estimate để so | Estimate LAB-1 (task E-LOT, E-TRD, E-PTY-02, E-AUD-01, E-USR-01, E-OPS-01, P3.1, P6.x) |
| Nguồn RFP | Chỉ dẫn bằng mã (FR-, BR-, NFR-, FIG-…, `p.N`), không trích nguyên văn |

## 2. Backlog là gì

| # | Tiền đề | Loại |
|---|---|---|
| B1 | Backlog = việc **làm 7 màn đúng thiết kế cho sản phẩm thật**, cùng giả định với estimate LAB-1, nên so được với LAB-1 | Quyết định |
| B2 | Prototype LAB-2 là điểm xuất phát có thể dùng lại; **estimate chưa trừ phần đã có ở prototype**. AC của task mô tả **trạng thái đích** (vd. "Bảng lots…"): task xong khi đạt đủ AC, dù làm mới hay sửa từ code prototype — dùng lại prototype là cách làm, không thu hẹp phạm vi task | Giả định |
| B3 | 68 dòng "Việc LAB-5" (§4 "Prototype khác thiết kế" của detail design) không thành issue riêng; mỗi dòng nằm trong AC của một task | Quyết định |
| B4 | Phạm vi = 7 màn LAB-4 + phần nền tảng chúng gọi (phương án B). Nhóm khác, gồm 完納奨励金, ghi ở bảng "chưa thành issue" | Quyết định (rủi ro đã báo: đề có đoạn yêu cầu tách riêng 完納奨励金) |
| B5 | Phần dùng chung (bên tham gia, danh mục mặt hàng, hạng thẩm định) dùng **dữ liệu mẫu**, không làm màn quản lý | Giả định |

## 3. Cách chia

| # | Tiền đề | Loại |
|---|---|---|
| C1 | 3 epic: E-LOT Lô hàng · E-TRD Giao dịch · E-BASE Nền tảng | Quyết định |
| C2 | Story = cấp chức năng, giữ mã LAB-1; một màn có thể chia cho nhiều story | Quyết định |
| C3 | Khối gửi đính chính trên SC-TRD-04: story E-COR-01 (mã LAB-1) đặt dưới epic Giao dịch | Quyết định |
| C4 | Đính kèm file dùng chung: story E-OPS-01 trong epic Nền tảng | Quyết định |
| C5 | Dưới story là nhóm BE / FE / QA / Infra, dưới nhóm là task; task 1–3 ngày, 1 người; 1 task kiểm thử / story | Quyết định |
| C6 | Mã task `T-{nhóm}-{số story}-{nn}`; task và issue viết tiếng Việt | Quyết định |
| C7 | Đội giả định 6 người: BE-1, BE-2, FE-1, FE-2, QA-1, QA-2 (Infra do BE-1 kiêm) | Giả định |

## 4. Chấm điểm và quy giờ

| # | Tiền đề | Loại |
|---|---|---|
| S1 | SWP = Scope × Complexity, thang 1–3 mỗi trục, theo [skills/work-point-scoring](skills/work-point-scoring/SKILL.md). Thang do team đặt, Leader calibrate ở bước review mẫu | Giả định |
| S2 | Giờ = SWP × k; k = trung vị (giờ LAB-1 / SWP) của 3–5 task mốc khớp 1:1 với LAB-1, chọn mốc trước khi xem tổng | Quyết định |
| S3 | Giờ gồm code + unit test + tự review; không gồm review chéo, họp, PM, dự phòng | Giả định |

Kết quả chấm và k: ghi ở `estimate.md` (bước 3, 4).

## 5. Sprint giả lập

Chỉ giả lập **Sprint 1 = 2027-02-15 → 02-26** (đề yêu cầu ≥ 1 sprint; Quyết định). Sprint dời ra sau Tết Nguyên đán 2027 (mùng 1 = 02-06), nên phát triển bắt đầu muộn 2 tuần so với lịch LAB-1 (Quyết định; ngày nghỉ chính thức là thông tin ngoài RFP). Task chưa xong ghi "chuyển sang sprint sau". Sức chứa = 10 ngày × 6 giờ × tỷ lệ tham gia. Kịch bản lệch và kết quả: `progress-report.md` (bước 5).

| # | Nội dung | Loại |
|---|---|---|
| S1 | Đội 6 người (BE-1, BE-2, FE-1, FE-2, QA-1, QA-2) tham gia 100 %; 6 giờ làm task / ngày (đã trừ họp, review chéo) | Giả định |
| S2 | Planning: chạy thử theo giờ ước lượng; task xong trong sprint thì cam kết; thứ tự Nền tảng → Lô → Giao dịch (`progress/sprint-1-plan.json`) | Giả định |
| S3 | **FE làm theo hợp đồng API**: màn dựng theo mô tả API trong detail design với dữ liệu giả, không chờ task BE xong; ghép thật kiểm ở task QA của story | Quyết định |
| S4 | Task kiểm thử của story chờ mọi task BE + FE của story; QA viết ca kiểm từ spec trước (tối đa 50 % giờ task), chạy kiểm khi story xong | Quyết định |
| S5 | Chỉ 1 task lệch giờ (T-LOT-01-13, 4 → 10 giờ); Q09 không chặn trong sprint, ghi thành rủi ro (làm theo giả định ở `spec/PREMISE.md` dòng 8) | Quyết định |

## 6. Chỗ hở

Việc chưa thành issue và lý do: [task-breakdown §4](task-breakdown.md#4-chưa-thành-issue-vì-sao). Câu hỏi KH còn mở ảnh hưởng backlog: Q07, Q09, Q10, Q11, Q12, Q13, Q16, Q19, Q21, Q22, Q23 (ghi ở "Điểm chờ KH" của từng story).
