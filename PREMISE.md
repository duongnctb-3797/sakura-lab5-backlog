# PREMISE — Tiền đề của backlog LAB-5

Product A: hệ thống hỗ trợ nghiệp vụ chợ bán buôn thủy sản Sakura. Tài liệu đào tạo AIDD, mọi tổ chức và số liệu đều hư cấu.

Backlog break từ **bộ thiết kế LAB-4 nộp ngày 2026-11-28**, chép nguyên vào [`spec/`](spec/) (7 màn Lô + Giao dịch: screen spec, detail design, wireframe; data-model, ma trận quyền, 8 ADR). Tiền đề của bộ thiết kế (LAB-1 → LAB-4): [spec/PREMISE.md](spec/PREMISE.md). File này chỉ ghi chỗ backlog khác hoặc thêm so với bản đó. RFP chỉ dẫn bằng mã (FR-, BR-, NFR-, FIG-…, `p.N`), không trích nguyên văn.

Mã dòng: **A** = giả định (đề / spec / RFP không nói, team chốt) · **H** = hướng đã chốt (người dùng, vai Leader, chọn khi lập backlog).

## 1. Spec thêm / bỏ / sửa so với LAB-4

| Spec (mã / file) | Thêm / Bỏ / Sửa | Trước → sau | Vì sao | Issue bị ảnh hưởng |
|---|---|---|---|---|
| Toàn bộ `spec/` | Không thay đổi | Giữ nguyên bản 2026-11-28 | Chỗ hở phát hiện khi break đều lấp bằng giả định (§2) hoặc để mở ([task-breakdown §4](task-breakdown.md#4-chỗ-hở-hoặc-mâu-thuẫn-của-spec-lab-4)); không chỗ nào sai đến mức phải sửa thiết kế. Thiếu sót reviewer tìm ra khi soát backlog với spec (2026-12-01: bảng thiếu task sở hữu, AC sót bước kiểm, phụ thuộc thiếu) nằm ở backlog và đã sửa trong backlog | — |

## 2. Giả định bổ sung

| # | Giả định | Chỗ spec / RFP để ngỏ | Ảnh hưởng tới issue / estimate |
|---|---|---|---|
| A1 | Prototype LAB-2 là điểm xuất phát có thể dùng lại; **estimate chưa trừ phần đã có ở prototype**. AC của task mô tả trạng thái đích (vd. "Bảng lots…"): task xong khi đạt đủ AC, dù làm mới hay sửa từ code prototype | Spec LAB-4 ghi prototype khác thiết kế ở đâu (§4 detail design) nhưng không nói phần nào dùng lại được, cũng không nói estimate có trừ phần đó không | Mọi task migration / hàm / màn. Giờ có thể cao hơn thực tế nếu dùng lại được nhiều; giữ vậy để so được với LAB-1 (H1) |
| A2 | Phần dùng chung (bên tham gia, danh mục mặt hàng, hạng thẩm định) dùng **dữ liệu mẫu**, không làm màn quản lý | 7 màn cần các dữ liệu này nhưng màn quản lý chúng nằm ngoài 7 màn | Dữ liệu mẫu nạp ở T-LOT-01-01, T-LOT-02-01, T-PTY-02-01; màn quản lý vào bảng "chưa thành issue" (NI-01, NI-02, NI-04) |
| A3 | Hai môi trường dev + staging; CI chạy lint, typecheck, unit test, test hàm DB, kiểm migration trên mỗi pull request | ADR-0001 chỉ chốt vùng (Vercel hnd1, Supabase Tokyo), ADR-0002 chốt cách test; không nói số môi trường và các bước CI | T-P6.4-01, T-P6.4-02 (14 giờ). Hạ tầng production không vào backlog (NI-12) |
| A4 | Đội 6 người: BE-1, BE-2, FE-1, FE-2, QA-1, QA-2 (Infra do BE-1 kiêm) | Đề và RFP không nói cơ cấu đội phát triển | Field "Phụ trách giả định" của mọi issue; sức chứa sprint |
| A5 | SWP = Scope × Complexity, thang 1–3 mỗi trục, theo [skills/work-point-scoring](skills/work-point-scoring/SKILL.md). Thang do team đặt, Leader hiệu chỉnh khi review mẫu | Tài liệu Work Point của khóa học chưa có thang chuẩn | SWP của 74 task (258 SWP); 2 task sửa + 1 task tách mới sau review mẫu ([estimate.md](estimate.md) §1) |
| A6 | Giờ ước lượng gồm code + unit test + tự review; không gồm review chéo, họp, PM, dự phòng | Đề không định nghĩa giờ ước lượng gồm những gì | 516 giờ là giờ làm task; review chéo, planning, demo ghi ở NI-13 và trừ vào sức chứa sprint (A7) |
| A7 | Sprint: đội tham gia 100 %, **6 giờ làm task / ngày** (đã trừ họp, review chéo); planning = chạy thử theo giờ ước lượng, task xong trong sprint thì cam kết; thứ tự Nền tảng → Lô → Giao dịch (`progress/sprint-1-plan.json`) | Đề không nói sức chứa và cách planning | Sức chứa Sprint 1 = 360 giờ; cam kết 32 task / 194 giờ ([progress-report.md](progress-report.md)) |

## 3. Hướng đã chốt

| # | Vấn đề | Các phương án ở LAB-4 | Phương án chốt | Vì sao |
|---|---|---|---|---|
| H1 | Phạm vi backlog | LAB-4 chỉ thiết kế 7 màn. Khi break có hai hướng: (A) cả hệ thống theo function list LAB-1; (B) 7 màn LAB-4 + phần nền tảng chúng gọi | **(B)**. Backlog = việc làm 7 màn đúng thiết kế cho sản phẩm thật, cùng giả định với estimate LAB-1. Nhóm khác, gồm 完納奨励金, ghi ở bảng "chưa thành issue" | Chỉ 7 màn có detail design đủ để chia tới task và chấm SWP có căn cứ; phần khác chia sẽ phải đoán. Biết đề yêu cầu tách riêng 完納奨励金; chấp nhận rủi ro này ([task-breakdown §3](task-breakdown.md#3-hạng-mục-chịu-ràng-buộc-đặc-thù-của-đề)) |
| H2 | 68 dòng "Việc LAB-5" (§4 "Prototype khác thiết kế" của detail design) | LAB-4 liệt kê, không nói thành việc ra sao. Khi break: (a) mỗi dòng 1 issue; (b) mỗi dòng nằm trong AC của một task | **(b)** | Phần lớn dòng nhỏ, cùng chỗ code với task; 68 issue vụn khó theo dõi. Script kiểm không sót bắt mỗi dòng phải có task |
| H3 | Story cấp màn hay cấp chức năng | LAB-4 tổ chức theo màn. Khi break: (a) story = màn; (b) story = chức năng, giữ mã LAB-1 | **(b)**, 3 epic E-LOT · E-TRD · E-BASE; một màn có thể chia cho nhiều story, lọc theo màn bằng nhãn `SC-…` | Giữ mã story LAB-1 thì so được với estimate LAB-1 và dùng được cách quy giờ H7 |
| H4 | Khối gửi đính chính trên SC-TRD-04 | Thiết kế ở SC-TRD-04, chức năng thuộc nhóm đính chính (SC-COR, ngoài 7 màn). Khi break: (a) bỏ; (b) story E-COR-01 dưới epic Giao dịch | **(b)**, chỉ phần trên SC-TRD-04 | Khối nằm trong màn của phạm vi; danh sách / gửi lại ở SC-COR-01/02 thì ngoài (NI-06) |
| H5 | Đính kèm file dùng chung | Nhiều màn dùng chung. Khi break: (a) gộp vào story nhập lô; (b) story riêng E-OPS-01 trong epic Nền tảng | **(b)** | Dùng ở cả lô và giao dịch; giữ mã LAB-1 E-OPS-01.1 để so |
| H6 | Độ mịn và mã task | LAB-4 không bàn. Khi break: (a) story → task; (b) story → nhóm BE / FE / QA / Infra → task | **(b)**, task 1–3 ngày, 1 người; 1 task kiểm thử / story, task QA đặc thù tách riêng; mã `T-{nhóm}-{số story}-{nn}`, task và issue viết tiếng Việt | Mỗi người lọc được việc của mình; mã cho biết task thuộc story nào, không lẫn với mã task LAB-1 (`E-TRD-01.1`) |
| H7 | Quy ra giờ | LAB-4 không estimate. Khi break: (a) ước giờ trực tiếp từng task; (b) giờ = SWP × k, k = tổng LAB-1 / tổng SWP; (c) giờ = SWP × k, k = trung vị giờ LAB-1 / SWP của các story mốc khớp 1:1 LAB-1 | **(c)**, 3 mốc (E-OPS-01, E-LOT-02, E-TRD-02), k = 2.0. Bỏ 2 mốc E-AUD-01, E-TRD-03 vì không thật khớp 1:1 | (a) không nhất quán giữa task; (b) vòng lặp: tổng LAB-5 luôn bằng LAB-1. Mốc chọn trước khi xem giờ ([estimate.md](estimate.md) §2) |
| H8 | Mức Complexity 3 | Khi review mẫu: (a) C3 cho mọi transaction ghi nhiều bảng; (b) C3 chỉ cho khóa dòng / đồng thời / sổ số lượng / mất mạng | **(b)**; transaction nhiều bảng thông thường là C2, hàm có chuyển trạng thái tối thiểu C2 | C3 dành cho chỗ thật sự dễ lỗi khi chạy đồng thời; (a) làm phần lớn task BE thành C3, mất khả năng phân biệt |
| H9 | Lịch Sprint 1 | Lịch LAB-1: phát triển bắt đầu 2027-02-01. Khi giả lập: (a) Sprint 1 = 02-01 → 02-12; (b) dời ra sau Tết | **(b)**, chỉ giả lập **Sprint 1 = 2027-02-15 → 02-26** | (a) trùng Tết Nguyên đán 2027 (mùng 1 = 02-06; ngày nghỉ là thông tin ngoài RFP), lịch LAB-1 chưa trừ. Đề chỉ bắt ≥ 1 sprint |
| H10 | FE có chờ BE không | Detail design có mô tả API cho từng màn. Khi giả lập: (a) FE chờ task BE xong; (b) FE làm theo hợp đồng API với dữ liệu giả, ghép thật kiểm ở task QA của story | **(b)** | (a) chỉ cam kết được 41 % sức chứa vì FE / QA ngồi chờ BE |
| H11 | Task QA bắt đầu khi nào | Khi giả lập: (a) theo phụ thuộc khai trong task; (b) chờ mọi task BE + FE của story, được viết ca kiểm từ spec trước (tối đa 50 % giờ task) | **(b)** | (a) cho task QA xong khi server của story chưa xong (lỗi AI số 109, người dùng phát hiện) |
| H12 | Kịch bản lệch trong Sprint 1 | Khi giả lập: (a) Q09 (tư cách người mua) chặn thật task kiểm tư cách; (b) 1 task mất mạng vượt giờ, Q09 ghi thành rủi ro | **(b)**: T-LOT-01-13 4 → 10 giờ; Q09 làm theo giả định ở `spec/PREMISE.md` dòng 8 | (a) kéo trễ 7 task, nhiều hơn mức 1–2 task lệch người dùng muốn; vẫn giữ Q09 trong bảng rủi ro |
