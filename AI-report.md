# AI-report — LAB-5 (backlog, SWP, giờ, sprint giả lập)

Công cụ chính: **Claude Code** (trong VS Code) làm việc trên repo này và repo phân tích riêng (private, chứa RFP). Người dùng đóng vai Leader: duyệt plan, chốt từng quyết định, review mẫu. Thời gian: 2026-11-28 (lập plan) → 2026-12-02.

## 1. Skill, prompt và công cụ cho từng việc

**Cách điều khiển AI chung cho mọi việc**
- **Luật dự án** đặt sẵn trong file hướng dẫn của Claude Code: không bịa, chỉ dựa vào RFP / spec; dẫn bằng mã (FR-, ADR-, SC-…); chỗ tài liệu im lặng thì ghi giả định có mã hoặc câu hỏi KH; ghi lỗi AI ngay khi phát hiện.
- **Plan trước, làm sau:** AI lập plan 7 bước (0 → 6), người dùng duyệt; mọi quyết định ghi vào bảng "Quyết định" của plan (18 dòng, nguồn của PREMISE §3). Mỗi bước dừng chờ người dùng duyệt rồi mới commit / push.
- **Quyết định có lựa chọn:** AI đưa hộp câu hỏi 2–4 phương án, mỗi phương án kèm hệ quả, đánh dấu phương án khuyên dùng; người dùng chọn hoặc gõ ý khác.

| Việc | Skill / công cụ | Prompt / cách làm | Kết quả |
| --- | --- | --- | --- |
| Break task | Skill `tkm:pm-create-tasks` (mượn luật chia: 1–3 ngày, 1 task = 1 issue = 1 người; ghi đè mã task và ngôn ngữ) · agent `reviewer` · script tự viết `check-backlog-coverage.py`, `render-backlog.py` | AI làm **mẫu 1 epic** (Giao dịch) trước, người dùng chốt cấu trúc (story cấp chức năng, nhóm BE / FE / QA, mã `T-TRD-01-02`, nhãn màn) rồi mới áp cho 2 epic còn lại. Yêu cầu AC trỏ mã spec, **đọc spec trước khi viết enum / cột**. Backlog ghi vào JSON (một nguồn), Markdown sinh từ JSON. Script kiểm không sót 4 chiều: item màn hình, feature, task LAB-1, 68 dòng "Việc LAB-5". Agent `reviewer` nhận prompt: so từng mã trong AC với `spec/`, chỉ báo cáo, không sửa file | 3 epic · 16 story · 44 nhóm · 74 task |
| Đẩy lên GitHub | `gh` CLI + script `push-backlog-to-github.py` | AI viết script đọc JSON, tạo issue, nối sub-issue, gắn nhãn, ghi số issue ngược vào JSON; chạy lại được nhiều lần (chỉ sửa chỗ khác) | 137 issue lồng nhau, xem được không cần đăng nhập |
| Chấm SWP | **Skill tự viết** [`skills/work-point-scoring`](skills/work-point-scoring/SKILL.md) | Hợp đồng chấm trong skill: mỗi trục Scope / Complexity một dòng lý do trỏ spec; so chéo task cùng kiểu; so với LAB-1 theo story; chọn mẫu theo luật cố định (mọi task ★, task bị cờ, cao nhất / thấp nhất, mỗi epic ≥ 2); sinh báo cáo HTML để Leader review | 258 SWP, 25 mẫu, [báo cáo HTML](swp-report/index.html) |
| Quy giờ | Skill trên (bước "Quy giờ") · script `swp_hours.py` | AI đưa danh sách story khớp 1:1 với task LAB-1 **không kèm giờ**, để người dùng chọn mốc mà không bị số dẫn; sau khi chốt mốc mới tính k | k = 2.0, 516 giờ |
| Agent ghi SWP / giờ lên Project | Claude Code chạy `push-backlog-to-github.py` (`gh project item-edit`, GraphQL) | AI ghi field số **SWP** và **Giờ ước lượng** cho từng item: task = điểm của task, nhóm / story / epic = tổng task con; ghi lại giá trị đã đặt vào JSON để lần chạy sau chỉ sửa chỗ khác; thử lại khi GitHub giới hạn tốc độ. Sau khi ghi, AI đọc lại toàn bộ item từ Project để đối chiếu | 137 / 137 item có SWP và giờ; chạy lại = 0 thay đổi |
| Báo cáo tiến độ | Skill `tkm:pm-report-project` (chỉ mượn khung: tin xấu trước, có số, người làm, việc tiếp theo; không dùng phần viết `progress.md` tiếng Nhật) · script tự viết `simulate-sprint.py`, `sprint_report_render.py`, `push-sprint-to-github.py` | Giả lập theo giờ: planning = chạy thử bằng giờ ước lượng, task xong trong sprint thì cam kết; chạy thật với 1 task lệch giờ. Field Iteration tạo bằng GraphQL. Burndown vẽ SVG (máy không có thư viện vẽ đồ thị), soát hình bằng trình duyệt headless | [progress-report.md](progress-report.md), 50 task gắn Sprint 1 |

## 2. Review output của AI

**Người dùng review ở các bước:** duyệt plan và 18 quyết định · chốt cấu trúc trên mẫu epic Giao dịch · review 25 mẫu SWP (sửa 2, tách 1, đặt quy ước C3) · chọn story mốc quy giờ trước khi thấy giờ, rồi bỏ 2 mốc · chọn lịch sprint (dời sau Tết), cách FE làm việc, kịch bản lệch · hỏi lại các chỗ nghi ngờ (QA chạy khi nào, task foundation ra sao) · duyệt trước mỗi lần commit / push.

**Máy kiểm thay người ở các bước:** script kiểm không sót (chạy trước mỗi lần sinh Markdown, dừng nếu thiếu) · agent `reviewer` so backlog với spec · đọc lại Project sau khi ghi để đối chiếu số · chạy lại script đẩy GitHub phải ra 0 thay đổi · chụp HTML / Project bằng trình duyệt ẩn danh để chắc xem được không cần đăng nhập · dò token, email trước khi push.

**Agent `reviewer` (2026-12-01)** không thấy mã nào bị bịa, nhưng thấy backlog sót: 3 bảng không có task nào tạo (appraisals, corrections, correction_events), thiếu cột, phụ thuộc thiếu hoặc sai thứ tự, AC bỏ sót bước kiểm của spec (W1–W10). Đã sửa hết trước khi tạo issue.

**Lỗi AI phát hiện và cách xử lý**

| # | AI sai ở đâu | Ai / cái gì phát hiện | Xử lý |
| --- | --- | --- | --- |
| 101 | Đề xuất k = tổng giờ LAB-1 / tổng SWP: tổng LAB-5 luôn bằng LAB-1, so sánh vô nghĩa | AI, khi giải thích lại cho người dùng | Đổi sang k = trung vị của các story mốc (PREMISE H7) |
| 102 | Khi chép plan, tự đổi "đề xuất, chờ duyệt" thành "người dùng duyệt" — ghi mạnh hơn sự việc | Bộ kiểm quyền của Claude Code chặn lệnh | Viết lại đúng: hai điểm đó thêm sau và duyệt cùng plan |
| 103 | Ghi giá trị enum loại bên tham gia theo trí nhớ, không theo data-model | AI tự soát trước khi dùng file | Sửa theo data-model; thêm luật "đọc spec trước khi viết enum / cột" |
| 104 | Liệt kê cột bảng audit theo suy đoán | AI soát lại sau lỗi 103 | Sửa theo data-model |
| 105 | Gọi sai tiền tố dòng "Việc LAB-5" của SC-LOT-01 (P thay vì L) | Script kiểm không sót | Đổi tiền tố, chạy lại: không sót |
| 106 | Chấm `lot_publish` C1, trái thang chính AI đặt (chuyển trạng thái = C2) | AI tự soát khi trình mẫu; người dùng xác nhận | C2 (SWP 2 → 4); rà mọi task C1 còn lại |
| 107 | Chọn 2 story mốc "khớp 1:1" chỉ vì phần ngoài phạm vi trùng, không kiểm việc đã dời sang task khác | AI, khi thấy tỷ lệ của 2 mốc lệch xa 3 mốc còn lại | Người dùng bỏ 2 mốc; k từ 3 mốc |
| 108 | Viết rằng LAB-1 cộng "dự phòng 30 %" trong giờ task; thật ra là dòng dự phòng riêng | AI tìm lại trong estimate LAB-1 trước khi trình | Sửa câu giải thích |
| 109 | Giả lập cho task kiểm thử một story xong khi server của story chưa xong | **Người dùng** hỏi "QA đã có spec chạy chưa" | Task QA chờ mọi task BE + FE của story (PREMISE H11); cam kết giảm 34 → 32 task |
| 110 | Dựng 4 file nộp theo khung tự đặt, không đối chiếu khung bắt buộc của đề (thứ tự phần, cột tối thiểu) | AI, khi lấy lại yêu cầu README sau câu hỏi của người dùng | Sắp lại PREMISE, task-breakdown, estimate, progress-report theo đề; bảng nào lấy được từ JSON thì cho script sinh |

Ngoài ra, khi chạy thử, AI đã thấy trung vị giờ LAB-1 / SWP **trước** bước chọn mốc (trái nguyên tắc chọn mốc trước khi xem số). Xử lý: bỏ dòng in con số đó, để người dùng tự chọn mốc từ danh sách không kèm giờ.

## 3. Điểm đặc biệt trong cách dùng AI

**Chỗ tin là hiệu quả**
- **Một nguồn dữ liệu, Markdown sinh ra.** Backlog, điểm, giờ, log sprint đều ở JSON; bảng trong các file `.md` nằm giữa marker và sinh bằng script. Sửa một chỗ, mọi file và GitHub Project khớp nhau; AI không chép tay số liệu nên không lệch.
- **Script kiểm thay vì tin lời AI.** Script kiểm không sót bắt được lỗi 105 mà đọc bằng mắt khó thấy; chạy lại script GitHub ra 0 thay đổi là bằng chứng Project khớp JSON.
- **Chống bị số dẫn khi quy giờ:** chọn mốc trước, tính k sau. Nhờ vậy lỗi 107 lộ ra như một điểm lệch, không bị "nắn" cho đẹp.
- **Làm mẫu rồi mới nhân rộng:** chốt cấu trúc trên 1 epic, rồi chốt thang trên 25 mẫu, trước khi áp cho cả backlog; sửa ít, không phải làm lại.
- **Giả lập có luật ghi rõ** (PREMISE A7, H9–H12) nên người dùng chất vấn được từng luật; câu hỏi của người dùng tìm ra lỗi 109.

**Chỗ chưa tốt, cần cải thiện khi làm thật**
- **Không đối chiếu đề sớm (lỗi 110).** Lần sau: ở bước 0, biến phần "Sản phẩm nộp bắt buộc" thành checklist (phần, thứ tự, cột) và cho script kiểm tiêu đề / cột trước mỗi lần commit.
- **AI vẫn viết theo trí nhớ khi chưa bị ép đọc** (lỗi 103, 104). Luật "đọc spec trước" chỉ có sau khi sai; nên đặt từ đầu.
- **Phần nhìn của Project phải làm tay:** GitHub API không cho thêm cột vào view hay tạo view Board, nên người dùng phải tự bật các field (Iteration, SWP, Giờ ước lượng, Phụ trách giả định) trên view.
- **Câu tiếng Nhật** trong thiết kế và nhãn chưa có người đọc tiếng Nhật soát.
- **Chi phí ngữ cảnh / token:** file JSON và spec dài, mỗi phiên phải nạp lại; ngữ cảnh bị nén giữa chừng nhiều lần. `handoff.md` giúp chạy tiếp, nhưng vẫn tốn token đọc lại.