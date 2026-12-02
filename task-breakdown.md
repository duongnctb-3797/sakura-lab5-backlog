# Task breakdown — LAB-5 · Product A (chợ Sakura)

Backlog để **làm 7 màn Lô + Giao dịch đúng bộ thiết kế LAB-4** (`spec/`) cho sản phẩm thật, cùng giả định với estimate LAB-1. Tiền đề và giả định: [PREMISE.md](PREMISE.md).

Nguồn duy nhất của backlog là `backlog/*.json`. Các bảng trong file này (giữa các marker `gen:`), `project/01_management/stories/` và `task-list.md` sinh bằng `python -I scripts/render-backlog.py`; script chạy kiểm tra không sót trước (`scripts/check-backlog-coverage.py`) và dừng nếu thiếu.

## 1. Nguyên tắc chia task

**Epic → issue → sub-issue trên GitHub Project** (sub-issue lồng nhau, mỗi cấp là một issue):

```
Epic        3   E-LOT Lô hàng · E-TRD Giao dịch · E-BASE Nền tảng
└ Story    16   cấp chức năng (1 story = 1 function F của LAB-1), không phải cấp màn hình
  └ Nhóm   44   BE / FE / QA (Infra cho môi trường) — chỉ tạo nhóm có việc
    └ Task 74   1 người, 1–3 ngày; SWP và giờ chấm ở đây
```

- **Độ hạt — chia tới đâu thì dừng:** dừng khi task do **1 người làm trong 1–3 ngày** (≤ 16 giờ sau quy giờ) và nằm gọn trong **một lớp** của detail design (hàm DB · API · màn · test). Task SWP 9 bắt tách; SWP 6 xem lại, giữ thì ghi lý do ([estimate.md](estimate.md)).
- **Khi nào tách sub-issue:** story có việc của nhiều vai thì tách nhóm BE / FE / QA / Infra làm sub-issue để mỗi người lọc được việc của mình; task là sub-issue của nhóm. Mỗi story có 1 task kiểm thử (QA); task QA đặc thù (đồng thời, tải, tablet thật) tách thành sub-issue riêng. Việc ràng buộc đặc thù tách riêng (§3).
- **Định nghĩa xong** (quy ước team): task xong khi (1) đạt đủ AC ghi trong issue; (2) test của task (unit test, test hàm DB) xanh trên CI — CI bắt buộc xanh mới merge (T-P6.4-02); (3) đã review chéo và merge; (4) issue đóng, Status = Done. Task QA xong khi đã chạy hết ca kiểm theo AC của story và lỗi tìm được đã có issue. Nhóm / story / epic xong khi mọi task con xong (Status cấp cha tính từ task con).
- **Field trên Project:** Status (Todo / In Progress / In Review / Done) · Iteration · SWP · Giờ ước lượng · Phụ trách giả định. Task mang giá trị riêng; nhóm / story / epic = tổng task con.
- **Story giữ mã LAB-1** (`E-TRD-01`, `E-LOT-03`…) để so được với estimate LAB-1 ở bước quy giờ. Hai story nền tảng không có mã story ở LAB-1 dùng mã task phase: `P3.1` (UI và hàm DB dùng chung), `P6.4` (môi trường và CI).
- **Một màn có thể chia cho nhiều story** (SC-LOT-03 và SC-TRD-04 mỗi màn 4 story). Muốn xem theo màn: lọc nhãn màn hình (`SC-…`) trên Project.
- **Mã task** `T-{nhóm}-{số story}-{nn}`, vd. `T-TRD-01-02`; trong story đánh liền theo BE → FE → QA → Infra. Không dùng `T-001` (mặc định của skill pm-create-tasks, không cho biết task thuộc story nào) và không dùng `E-TRD-01.1` (dạng mã task estimate LAB-1, dễ lẫn khi so).
- **68 dòng "Việc LAB-5"** ở §4 detail design (và 5 dòng _common §6.6) **không thành issue riêng**: mỗi dòng nằm trong AC của một task (cột `lab5` trong JSON, hiện ở issue; PREMISE H2). Kiểm ở Phụ lục B.
- **Chênh với ước lượng ban đầu của plan:** plan ước 35–50 task; tách BE / FE / QA theo luật 1–3 ngày ra 73 task (người dùng chọn giữ độ mịn, 2026-12-01); sau review SWP tách T-LOT-01-05 (SWP 9) thành 2, còn 74 task (2026-12-02; mã mới T-LOT-01-13 đặt cuối story để giữ mã cũ).
- **Thứ tự làm gợi ý:** Nền tảng (P6.4 → P3.1, E-USR-01, E-AUD-01, E-PTY-02) → Lô (E-LOT-01, E-LOT-03) → Giao dịch E-TRD-01 → phần còn lại. Phụ thuộc chi tiết ở cột "Phụ thuộc" của từng story.

## 2. Spec → issue

Mỗi file spec LAB-4 → epic và story (issue) có task dùng file đó; số trong ngoặc là số task. Cột cuối: phần của spec chưa thành issue (mã NI, đủ ở Phụ lục C).

<!-- gen:spec-issue -->
| Spec | Epic | Issue (story → số task) | Phần spec chưa thành issue và vì sao |
| --- | --- | --- | --- |
| SC-LOT-01 | E-BASE, E-LOT | [#4](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/4) E-USR-01 (1), [#8](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/8) P3.1 (1), [#10](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/10) E-LOT-01 (10) | Không |
| SC-LOT-02 | E-BASE, E-LOT | [#5](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/5) E-PTY-02 (1), [#7](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/7) E-OPS-01 (3), [#8](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/8) P3.1 (3), [#10](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/10) E-LOT-01 (11) | Không |
| SC-LOT-03 | E-BASE, E-LOT | [#7](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/7) E-OPS-01 (2), [#8](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/8) P3.1 (1), [#10](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/10) E-LOT-01 (1), [#11](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/11) E-LOT-02 (3), [#12](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/12) E-LOT-03 (4), [#13](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/13) E-LOT-04 (3), [#14](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/14) E-LOT-05 (3) | NI-02 Màn cấu hình hạng thẩm định: Ngoài 7 màn. Bảng appraisal_grades và dữ liệu mẫu đã có ở T-LOT-02-01 (phần trong 7 màn của SC-LOT-03 P1).<br>NI-03 Lịch sử sửa lô hiện trên SC-LOT-03: LAB-4 để sau ; thiết kế màn chưa có. Lịch sử sửa vẫn nằm trong audit_logs (T-LOT-04-01). |
| SC-TRD-01 | E-BASE, E-TRD | [#4](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/4) E-USR-01 (1), [#8](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/8) P3.1 (1), [#15](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/15) E-TRD-01 (7) | NI-08 Sửa câu trong tài liệu yêu cầu (user-stories, screen-list); dòng không còn việc: Việc tài liệu ở repo phân tích nội bộ, không phải việc dev. SC-TRD-01 P7: tài liệu cũ đã xóa, không còn việc. |
| SC-TRD-02 | E-BASE, E-TRD | [#5](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/5) E-PTY-02 (2), [#8](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/8) P3.1 (3), [#15](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/15) E-TRD-01 (9) | NI-08 Sửa câu trong tài liệu yêu cầu (user-stories, screen-list); dòng không còn việc: Việc tài liệu ở repo phân tích nội bộ, không phải việc dev. SC-TRD-01 P7: tài liệu cũ đã xóa, không còn việc. |
| SC-TRD-03 | E-BASE, E-TRD | [#5](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/5) E-PTY-02 (2), [#15](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/15) E-TRD-01 (5), [#17](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/17) E-TRD-03 (3) | Không |
| SC-TRD-04 | E-BASE, E-TRD | [#7](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/7) E-OPS-01 (4), [#8](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/8) P3.1 (2), [#15](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/15) E-TRD-01 (5), [#16](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/16) E-TRD-02 (3), [#17](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/17) E-TRD-03 (1), [#18](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/18) E-TRD-04 (5), [#19](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/19) E-COR-01 (3) | NI-06 Danh sách, gửi lại, duyệt đính chính (SC-COR-01, SC-COR-02, E-COR-02); khôi phục CHECK tách người duyệt: Ngoài 7 màn (PREMISE H4). T-TRD-04-01 chỉ thêm dòng ghi trade_events vào hai hàm của SC-COR-02.<br>NI-08 Sửa câu trong tài liệu yêu cầu (user-stories, screen-list); dòng không còn việc: Việc tài liệu ở repo phân tích nội bộ, không phải việc dev. SC-TRD-01 P7: tài liệu cũ đã xóa, không còn việc. |
| _common (spec/screens/_common.md, _messages.md) | E-BASE, E-LOT, E-TRD | [#4](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/4) E-USR-01 (3), [#7](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/7) E-OPS-01 (2), [#8](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/8) P3.1 (4), [#10](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/10) E-LOT-01 (3), [#15](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/15) E-TRD-01 (4) | NI-11 Soát câu tiếng Nhật mới của thiết kế: Việc của người đọc tiếng Nhật, không phải task dev; theo dõi ở rủi ro. |
| data-model (spec/system/data-model.md) | E-BASE, E-LOT, E-TRD | [#4](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/4) E-USR-01 (1), [#5](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/5) E-PTY-02 (1), [#6](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/6) E-AUD-01 (1), [#7](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/7) E-OPS-01 (1), [#8](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/8) P3.1 (1), [#10](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/10) E-LOT-01 (2), [#11](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/11) E-LOT-02 (1), [#12](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/12) E-LOT-03 (1), [#15](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/15) E-TRD-01 (3), [#18](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/18) E-TRD-04 (1), [#19](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/19) E-COR-01 (1) | NI-06 Danh sách, gửi lại, duyệt đính chính (SC-COR-01, SC-COR-02, E-COR-02); khôi phục CHECK tách người duyệt: Ngoài 7 màn (PREMISE H4). T-TRD-04-01 chỉ thêm dòng ghi trade_events vào hai hàm của SC-COR-02.<br>NI-07 Lưu trữ lạnh ảnh / chứng từ; offline bàn giao; đổi deliveries.id sang uuid: Thuộc bàn giao và vận hành, ngoài 7 màn.<br>NI-09 完納奨励金 và các nhóm ngoài 7 màn (bàn giao, đối soát, khóa ngày, tiền khuyến khích, báo cáo, thông báo, tra cứu audit, vận hành, tra cứu bên ngoài): Phạm vi LAB-5 = 7 màn LAB-4 (PREMISE H1). Biết đề yêu cầu tách riêng 完納奨励金; người dùng chấp nhận rủi ro (task-breakdown §3). |
| permissions-matrix (spec/system/permissions-matrix.md) | E-BASE | [#4](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/4) E-USR-01 (2) | NI-10 Quyền 011 xem SC-STL-01 / SC-INC-01: Màn ngoài 7 màn; việc LAB-4 chuyển sang nhưng không thuộc backlog này. |
| architecture (spec/system/architecture.md) | E-BASE, E-LOT | [#9](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/9) P6.4 (1), [#10](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/10) E-LOT-01 (1) | NI-12 Hạ tầng production: DNS / WAF, giám sát, backup, runbook, staging UAT: Không cần để làm 7 màn; nằm ở phase hạ tầng của LAB-1. |
| PREMISE (spec/PREMISE.md) | E-TRD | [#15](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/15) E-TRD-01 (1) | Không |
| ADR-0001 | E-BASE | [#9](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/9) P6.4 (1) | Không |
| ADR-0002 | E-BASE, E-TRD | [#6](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/6) E-AUD-01 (1), [#9](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/9) P6.4 (1), [#15](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/15) E-TRD-01 (1) | Không |
| ADR-0003 | E-BASE | [#5](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/5) E-PTY-02 (1) | Không |
| ADR-0004 | E-LOT, E-TRD | [#12](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/12) E-LOT-03 (1), [#15](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/15) E-TRD-01 (2) | Không |
| ADR-0005 | E-TRD | [#15](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/15) E-TRD-01 (1), [#17](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/17) E-TRD-03 (1) | Không |
| ADR-0006 | E-BASE, E-LOT | [#8](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/8) P3.1 (1), [#10](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/10) E-LOT-01 (4) | NI-07 Lưu trữ lạnh ảnh / chứng từ; offline bàn giao; đổi deliveries.id sang uuid: Thuộc bàn giao và vận hành, ngoài 7 màn. |
| ADR-0007 | — | — | NI-09 完納奨励金 và các nhóm ngoài 7 màn (bàn giao, đối soát, khóa ngày, tiền khuyến khích, báo cáo, thông báo, tra cứu audit, vận hành, tra cứu bên ngoài): Phạm vi LAB-5 = 7 màn LAB-4 (PREMISE H1). Biết đề yêu cầu tách riêng 完納奨励金; người dùng chấp nhận rủi ro (task-breakdown §3). |
| ADR-0008 | E-BASE, E-TRD | [#6](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/6) E-AUD-01 (1), [#18](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/18) E-TRD-04 (1) | Không |
| Ngoài spec LAB-4 (màn / việc chưa thiết kế) | — | — | NI-01 Danh mục mặt hàng / nhóm hàng SC-LOT-04→07: Ngoài 7 màn của LAB-4 (PREMISE H1). Lô dùng dữ liệu mẫu nạp ở T-LOT-01-01.<br>NI-04 Hồ sơ bên tham gia E-PTY-01; kiểm hiệu lực lúc bàn giao: Màn quản lý hồ sơ và bàn giao ngoài 7 màn. Bên tham gia dùng dữ liệu mẫu (T-PTY-02-01).<br>NI-05 MFA, timeout theo role, khóa tạm, log bất thường: E-USR-01.2; không role nào của 7 màn (001–005) cần MFA (NFR-SEC-01 chỉ 006, 008, 009).<br>NI-13 Review chéo / tech lead, planning, demo cuối sprint: Không tính vào giờ task (bước 4); ghi ở sức chứa sprint. |
<!-- /gen:spec-issue -->

## 3. Hạng mục chịu ràng buộc đặc thù của đề

Task ★ (nhãn `rang-buoc-dac-thu` trên Project) tách riêng để chấm SWP và review riêng, không gộp vào task chức năng.

| Ràng buộc | Issue | Vì sao tách riêng |
|---|---|---|
| **完納奨励金** (ràng buộc đề nêu cho Product A) | **Không có issue.** Ngoài phạm vi 7 màn (PREMISE H1, NI-09) | Không tách được ở backlog này: 7 màn LAB-4 không có màn hay hàm nào tính 完納奨励金; quy tắc nằm ở ADR-0007 (màn SC-INC, ngoài 7 màn) và còn chờ số từ KH (Q01, Q02). Người dùng biết đề yêu cầu tách riêng, đã chọn giữ phạm vi 7 màn và chấp nhận rủi ro. Khi mở rộng phạm vi sẽ tách thành story riêng: hàm tính theo phiên bản quy tắc, task QA nhiều biến (hệ số thuế, làm tròn, không ân hạn, ngày nghiệp vụ — ADR-0007) |
| ACT-02 / 03 / 04 không gộp (ADR-0003) | [T-PTY-02-01 #68](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/68), [T-PTY-02-02 #69](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/69) | Ba căn cứ tham gia khác nhau (giấy phép · chấp thuận · đăng ký); gộp vào task giao dịch thì dễ kiểm chung một kiểu. Tách để kiểm đủ 3 loại × 4 trạng thái |
| Hạn mức ACT-03 chỉ cảnh báo, không chặn (Q10) | [T-TRD-01-04 #111](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/111) | Luật riêng một loại người mua, tính theo ngày nghiệp vụ, cùng công thức ở hai nơi; nằm chung với kiểm khi xác nhận thì dễ bị làm thành chặn |
| Mất mạng: đồng bộ idempotent, bản ghi ≤ 24 giờ (ADR-0006, D2) | [T-LOT-01-05 #87](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/87), [T-LOT-01-13 #137](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/137), [T-LOT-01-08 #90](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/90), [T-LOT-01-09 #91](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/91), [T-LOT-01-11 #93](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/93) | Rủi ro cao nhất của backlog (LAB-1 R-006): cần thử trên tablet thật, đổi ca, gửi lại. Tách để thấy riêng giờ và tiến độ phần này |
| Sổ số lượng, hai người xác nhận cùng lúc (ADR-0004) | [T-LOT-03-01 #98](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/98), [T-TRD-01-14 #121](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/121) | Lỗi đồng thời làm số lô âm; cần test đồng thời và load test riêng, không lẫn với test chức năng |
| Chống tạo trùng bằng UUID của form (D9, G13) | [T-LOT-01-02 #84](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/84), [T-TRD-01-02 #109](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/109) | Bấm lưu hai lần hoặc gửi lại khi mạng chập chờn không được tạo hai bản ghi; cần ca kiểm riêng |
| Nhãn trạng thái theo FIG-012 (G12) | [T-TRD-01-12 #119](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/119) | Nhãn hiển thị phải theo RFP, khác prototype; tách để người đọc tiếng Nhật soát riêng |
| Audit chỉ ghi thêm (ADR-0008) | [T-AUD-01-01 #70](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/70) | Chặn sửa / xóa ở DB; mọi task chức năng phụ thuộc vào đây |
| Giờ đấu giá trong ngày nghiệp vụ (ADR-0005) | [T-TRD-03-01 #126](https://github.com/duongnctb-3797/sakura-lab5-backlog/issues/126) | Biên giờ JST theo ngày nghiệp vụ, dùng ở hai màn; một hàm chung để không lệch |

## 4. Chỗ hở hoặc mâu thuẫn của spec LAB-4

Phát hiện khi break (và khi reviewer soát backlog với spec, 2026-12-01). Không chỗ nào phải sửa thiết kế (PREMISE §1), nên cột Xử lý chỉ có giả định, hướng đã chốt hoặc để mở.

| Spec | Chỗ hở / mâu thuẫn | Xử lý |
|---|---|---|
| Detail design §4 "Prototype khác thiết kế" (7 màn) | Ghi prototype khác thiết kế ở đâu, không nói phần nào dùng lại được, estimate có trừ không | Giả định: PREMISE A1 |
| ADR-0001, ADR-0002, architecture | Chốt vùng và cách test, không nói số môi trường và các bước CI | Giả định: PREMISE A3 |
| SC-LOT-02, SC-LOT-03, SC-TRD-02 (chọn mặt hàng, hạng thẩm định, người mua) | 7 màn cần dữ liệu bên tham gia, mặt hàng, hạng thẩm định; màn quản lý các dữ liệu này không có trong 7 màn | Giả định: PREMISE A2 (dữ liệu mẫu) |
| SC-LOT-03 | Lịch sử sửa lô: LAB-4 để sau, chưa có thiết kế màn | Để mở: chưa có thiết kế thì không chia task được; dữ liệu lịch sử vẫn ghi ở audit_logs (T-LOT-04-01). NI-03 |
| SC-TRD-04, data-model G11 | Thiết kế khôi phục CHECK tách người duyệt cho đính chính, nhưng hàm duyệt nằm ở SC-COR-02 (ngoài 7 màn) | Để mở: thuộc phần SC-COR, làm khi mở rộng phạm vi. NI-06 |
| Spec 7 màn, các chỗ làm theo giả định LAB-4 | Câu hỏi KH còn mở: Q07, Q09, Q10, Q11, Q12, Q13, Q16, Q19, Q21, Q22, Q23 | Để mở: chờ KH trả lời, giữ giả định LAB-4 (`spec/PREMISE.md`); mỗi story ghi ở "Điểm chờ KH". Q09, Q12 vào rủi ro của [progress-report.md](progress-report.md) |
| Câu tiếng Nhật mới trong thiết kế (_common, _messages, nhãn màn) | Chưa có người đọc tiếng Nhật soát | Để mở: không phải việc dev. NI-11 |
| Lịch LAB-1 (đầu vào của giả lập sprint, không phải spec LAB-4) | Phát triển bắt đầu 2027-02-01, trùng Tết Nguyên đán 2027 | Hướng đã chốt: PREMISE H9 (Sprint 1 dời sang 02-15) |

## Phụ lục A. Danh sách epic, story, task

<!-- gen:summary -->
| Epic | Story | Nhóm | Task | ★ |
| --- | --- | --- | --- | --- |
| E-BASE Nền tảng | 6 | 14 | 19 | 3 |
| E-LOT Lô hàng | 5 | 15 | 26 | 7 |
| E-TRD Giao dịch | 5 | 15 | 29 | 5 |
| **Tổng** | **16** | **44** | **74** | **15** |
<!-- /gen:summary -->

<!-- gen:tasks -->
| Epic | Story | Nhóm | Mã | Task | Màn hình |
| --- | --- | --- | --- | --- | --- |
| E-BASE | [E-USR-01](project/01_management/stories/story-E-USR-01.md) | BE | T-USR-01-01 | Auth, profiles + role, app_has_role, app_is_internal, RLS nền | SC-USR-01 |
| E-BASE | [E-USR-01](project/01_management/stories/story-E-USR-01.md) | BE | T-USR-01-02 | Lớp API chung: requireApiUser, chặn khác origin, rpcResponse, lỗi 500 có câu | SC-LOT-01, SC-TRD-01 |
| E-BASE | [E-USR-01](project/01_management/stories/story-E-USR-01.md) | FE | T-USR-01-03 | Màn đăng nhập, menu theo role, xử lý 401 / 403 / 404 | SC-USR-01 |
| E-BASE | [E-USR-01](project/01_management/stories/story-E-USR-01.md) | QA | T-USR-01-04 | Kiểm thử E-USR-01 + ma trận quyền 7 màn | SC-USR-01 |
| E-BASE | [E-PTY-02](project/01_management/stories/story-E-PTY-02.md) | BE | T-PTY-02-01 | ★ Bảng parties theo loại ACT, app_party_is_valid, dữ liệu mẫu | SC-TRD-02, SC-TRD-03, SC-LOT-02 |
| E-BASE | [E-PTY-02](project/01_management/stories/story-E-PTY-02.md) | QA | T-PTY-02-02 | ★ Kiểm thử hiệu lực ba loại người mua | SC-TRD-02, SC-TRD-03 |
| E-BASE | [E-AUD-01](project/01_management/stories/story-E-AUD-01.md) | BE | T-AUD-01-01 | ★ audit_logs chỉ ghi thêm, app_reject, phân vùng theo tháng | — |
| E-BASE | [E-AUD-01](project/01_management/stories/story-E-AUD-01.md) | QA | T-AUD-01-02 | Kiểm thử E-AUD-01 | — |
| E-BASE | [E-OPS-01](project/01_management/stories/story-E-OPS-01.md) | BE | T-OPS-01-01 | Bảng attachments, kho file, API POST /api/attachments/upload-url, job dọn file tạm | SC-LOT-02, SC-TRD-04 |
| E-BASE | [E-OPS-01](project/01_management/stories/story-E-OPS-01.md) | BE | T-OPS-01-02 | API GET /api/attachments/{id} kiểm role theo loại file | SC-LOT-03, SC-TRD-04 |
| E-BASE | [E-OPS-01](project/01_management/stories/story-E-OPS-01.md) | FE | T-OPS-01-03 | Component chọn và tải file | SC-LOT-02, SC-TRD-04 |
| E-BASE | [E-OPS-01](project/01_management/stories/story-E-OPS-01.md) | QA | T-OPS-01-04 | Kiểm thử E-OPS-01 | SC-LOT-02, SC-LOT-03, SC-TRD-04 |
| E-BASE | [P3.1](project/01_management/stories/story-P3.1.md) | BE | T-P3.1-01 | Hàm DB dùng chung: ngày nghiệp vụ, day_locks + app_day_guard, sinh mã, kiểm số | — |
| E-BASE | [P3.1](project/01_management/stories/story-P3.1.md) | FE | T-P3.1-02 | Layout, header, bảng + bộ lọc trên URL + phân trang | SC-LOT-01, SC-TRD-01 |
| E-BASE | [P3.1](project/01_management/stories/story-P3.1.md) | FE | T-P3.1-03 | Form, hộp thoại xác nhận, 5 loại thông báo | SC-LOT-02, SC-TRD-02, SC-TRD-04 |
| E-BASE | [P3.1](project/01_management/stories/story-P3.1.md) | FE | T-P3.1-04 | Banner mất mạng và khóa nút ghi | SC-LOT-03, SC-TRD-02, SC-TRD-04 |
| E-BASE | [P3.1](project/01_management/stories/story-P3.1.md) | QA | T-P3.1-05 | Kiểm thử UI chung: bàn phím, a11y, tablet | SC-LOT-02, SC-TRD-02 |
| E-BASE | [P6.4](project/01_management/stories/story-P6.4.md) | Infra | T-P6.4-01 | Dựng Next.js + Supabase (dev, staging) + Vercel, đường chạy migration | — |
| E-BASE | [P6.4](project/01_management/stories/story-P6.4.md) | Infra | T-P6.4-02 | CI: lint, typecheck, unit test, test hàm DB, kiểm migration | — |
| E-LOT | [E-LOT-01](project/01_management/stories/story-E-LOT-01.md) | BE | T-LOT-01-01 | Migration lots, items, item_categories (+ dữ liệu mẫu), temp_code, client_recorded_at, index | SC-LOT-01, SC-LOT-02 |
| E-LOT | [E-LOT-01](project/01_management/stories/story-E-LOT-01.md) | BE | T-LOT-01-02 | ★ Hàm lot_create: chống tạo trùng, kiểm ACT-01, câu lỗi riêng, file theo path | SC-LOT-02 |
| E-LOT | [E-LOT-01](project/01_management/stories/story-E-LOT-01.md) | BE | T-LOT-01-03 | API GET /api/lots/options + POST /api/lots | SC-LOT-02, SC-LOT-01, SC-LOT-03 |
| E-LOT | [E-LOT-01](project/01_management/stories/story-E-LOT-01.md) | BE | T-LOT-01-04 | API GET /api/lots (phân trang, hạng mới nhất) | SC-LOT-01 |
| E-LOT | [E-LOT-01](project/01_management/stories/story-E-LOT-01.md) | BE | T-LOT-01-05 | ★ Hàm lot_create_offline + API POST /api/lots/sync | SC-LOT-01, SC-LOT-02 |
| E-LOT | [E-LOT-01](project/01_management/stories/story-E-LOT-01.md) | BE | T-LOT-01-13 | ★ Hàm lot_offline_discard + API POST /api/lots/sync/discard | SC-LOT-01 |
| E-LOT | [E-LOT-01](project/01_management/stories/story-E-LOT-01.md) | FE | T-LOT-01-06 | Form nhập lô SC-LOT-02 | SC-LOT-02 |
| E-LOT | [E-LOT-01](project/01_management/stories/story-E-LOT-01.md) | FE | T-LOT-01-07 | Màn SC-LOT-01 danh sách lô | SC-LOT-01 |
| E-LOT | [E-LOT-01](project/01_management/stories/story-E-LOT-01.md) | FE | T-LOT-01-08 | ★ Lưu lô trên máy khi mất mạng (IndexedDB, số tạm, cache lựa chọn) | SC-LOT-02 |
| E-LOT | [E-LOT-01](project/01_management/stories/story-E-LOT-01.md) | FE | T-LOT-01-09 | ★ Bộ đồng bộ ở khung app (gửi lần lượt, thử lại, cảnh báo đăng xuất) | SC-LOT-01, SC-LOT-02 |
| E-LOT | [E-LOT-01](project/01_management/stories/story-E-LOT-01.md) | FE | T-LOT-01-10 | Khối lô trên máy ở SC-LOT-01 (再送信, 修正, 破棄) | SC-LOT-01 |
| E-LOT | [E-LOT-01](project/01_management/stories/story-E-LOT-01.md) | QA | T-LOT-01-11 | ★ Thử mất mạng trên tablet thật (PoC) | SC-LOT-01, SC-LOT-02 |
| E-LOT | [E-LOT-01](project/01_management/stories/story-E-LOT-01.md) | QA | T-LOT-01-12 | Kiểm thử E-LOT-01 | SC-LOT-01, SC-LOT-02 |
| E-LOT | [E-LOT-02](project/01_management/stories/story-E-LOT-02.md) | BE | T-LOT-02-01 | Bảng appraisal_grades + hàm lot_record_appraisal + API POST /api/lots/{id}/appraisal | SC-LOT-03 |
| E-LOT | [E-LOT-02](project/01_management/stories/story-E-LOT-02.md) | FE | T-LOT-02-02 | Vùng thẩm định SC-LOT-03 (item 19–25) | SC-LOT-03 |
| E-LOT | [E-LOT-02](project/01_management/stories/story-E-LOT-02.md) | QA | T-LOT-02-03 | Kiểm thử E-LOT-02 | SC-LOT-03 |
| E-LOT | [E-LOT-03](project/01_management/stories/story-E-LOT-03.md) | BE | T-LOT-03-01 | ★ Sổ lot_qty_ledger, chặn âm, app_recompute_lot_status | SC-LOT-03 |
| E-LOT | [E-LOT-03](project/01_management/stories/story-E-LOT-03.md) | BE | T-LOT-03-02 | API GET /api/lots/{id} (dayLocked, unitLocked, 404) | SC-LOT-03 |
| E-LOT | [E-LOT-03](project/01_management/stories/story-E-LOT-03.md) | FE | T-LOT-03-03 | SC-LOT-03 khung trang: thông tin, số lượng, sổ, chứng từ, giao dịch của lô | SC-LOT-03 |
| E-LOT | [E-LOT-03](project/01_management/stories/story-E-LOT-03.md) | QA | T-LOT-03-04 | Kiểm thử E-LOT-03 | SC-LOT-03 |
| E-LOT | [E-LOT-04](project/01_management/stories/story-E-LOT-04.md) | BE | T-LOT-04-01 | Hàm lot_update hai vị từ + API PATCH /api/lots/{id} | SC-LOT-03 |
| E-LOT | [E-LOT-04](project/01_management/stories/story-E-LOT-04.md) | FE | T-LOT-04-02 | Khối sửa lô SC-LOT-03 (item 10–18) | SC-LOT-03 |
| E-LOT | [E-LOT-04](project/01_management/stories/story-E-LOT-04.md) | QA | T-LOT-04-03 | Kiểm thử E-LOT-04 | SC-LOT-03 |
| E-LOT | [E-LOT-05](project/01_management/stories/story-E-LOT-05.md) | BE | T-LOT-05-01 | Hàm lot_publish + API POST /api/lots/{id}/publish | SC-LOT-03 |
| E-LOT | [E-LOT-05](project/01_management/stories/story-E-LOT-05.md) | FE | T-LOT-05-02 | Nút công khai + hộp thoại (item 26, 27) | SC-LOT-03 |
| E-LOT | [E-LOT-05](project/01_management/stories/story-E-LOT-05.md) | QA | T-LOT-05-03 | Kiểm thử E-LOT-05 | SC-LOT-03 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | BE | T-TRD-01-01 | Migration trades, trade_adjustments, corrections, correction_events, view trade_effective, RLS, index | SC-TRD-01 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | BE | T-TRD-01-02 | ★ Hàm create_trade_draft, chống tạo trùng bằng p_id | SC-TRD-02, SC-TRD-03 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | BE | T-TRD-01-03 | Hàm confirm_trade: transaction, khóa dòng, kiểm, trừ sổ lô | SC-TRD-02, SC-TRD-04 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | BE | T-TRD-01-04 | ★ Cảnh báo hạn mức ACT-03 (chỉ cảnh báo, không chặn) | SC-TRD-02, SC-TRD-03 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | BE | T-TRD-01-05 | API GET /api/trades/options (tìm lô ở server) | SC-TRD-02, SC-TRD-03, SC-TRD-01 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | BE | T-TRD-01-06 | API POST /api/trades (lưu nháp, lưu + xác nhận) | SC-TRD-02, SC-TRD-03 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | BE | T-TRD-01-07 | Hàm update_trade_draft + API PATCH /api/trades/{id}, POST /api/trades/{id}/confirm | SC-TRD-04 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | BE | T-TRD-01-08 | API GET /api/trades (lọc, phân trang, giá trị hiệu lực) | SC-TRD-01 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | FE | T-TRD-01-09 | Form dùng chung trade-entry-form (SC-TRD-02) | SC-TRD-02 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | FE | T-TRD-01-10 | Ô chọn lô tìm ở server, giữ thao tác bàn phím | SC-TRD-02, SC-TRD-03 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | FE | T-TRD-01-11 | Màn SC-TRD-01 danh sách giao dịch | SC-TRD-01 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | FE | T-TRD-01-12 | ★ Nhãn trạng thái giao dịch theo FIG-012 (確認待ち, 更正) | SC-TRD-01, SC-TRD-04 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | FE | T-TRD-01-13 | SC-TRD-04 vùng D sửa nháp + hộp thoại xác nhận (40), lưu nháp (42) | SC-TRD-04 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | QA | T-TRD-01-14 | ★ Test hai người xác nhận cùng lô + load test giờ cao điểm | SC-TRD-01, SC-TRD-02 |
| E-TRD | [E-TRD-01](project/01_management/stories/story-E-TRD-01.md) | QA | T-TRD-01-15 | Kiểm thử E-TRD-01 | SC-TRD-01, SC-TRD-02, SC-TRD-04 |
| E-TRD | [E-TRD-02](project/01_management/stories/story-E-TRD-02.md) | BE | T-TRD-02-01 | Hàm cancel_trade + API POST /api/trades/{id}/cancel | SC-TRD-04 |
| E-TRD | [E-TRD-02](project/01_management/stories/story-E-TRD-02.md) | FE | T-TRD-02-02 | Nút hủy + hộp thoại 41 | SC-TRD-04 |
| E-TRD | [E-TRD-02](project/01_management/stories/story-E-TRD-02.md) | QA | T-TRD-02-03 | Kiểm thử E-TRD-02 | SC-TRD-04 |
| E-TRD | [E-TRD-03](project/01_management/stories/story-E-TRD-03.md) | BE | T-TRD-03-01 | ★ Giờ đấu giá trong ngày nghiệp vụ: app_auction_time_ok | SC-TRD-03, SC-TRD-04 |
| E-TRD | [E-TRD-03](project/01_management/stories/story-E-TRD-03.md) | FE | T-TRD-03-02 | Màn SC-TRD-03 trên form dùng chung | SC-TRD-03 |
| E-TRD | [E-TRD-03](project/01_management/stories/story-E-TRD-03.md) | QA | T-TRD-03-03 | Kiểm thử E-TRD-03 | SC-TRD-03 |
| E-TRD | [E-TRD-04](project/01_management/stories/story-E-TRD-04.md) | BE | T-TRD-04-01 | Bảng trade_events và ghi ở 7 hàm | SC-TRD-04 |
| E-TRD | [E-TRD-04](project/01_management/stories/story-E-TRD-04.md) | BE | T-TRD-04-02 | API GET /api/trades/{id} | SC-TRD-04 |
| E-TRD | [E-TRD-04](project/01_management/stories/story-E-TRD-04.md) | FE | T-TRD-04-03 | SC-TRD-04 khung trang, vùng A, B, C | SC-TRD-04 |
| E-TRD | [E-TRD-04](project/01_management/stories/story-E-TRD-04.md) | FE | T-TRD-04-04 | SC-TRD-04 vùng E lịch sử (item 28–30) | SC-TRD-04 |
| E-TRD | [E-TRD-04](project/01_management/stories/story-E-TRD-04.md) | QA | T-TRD-04-05 | Kiểm thử E-TRD-04 | SC-TRD-04 |
| E-TRD | [E-COR-01](project/01_management/stories/story-E-COR-01.md) | BE | T-COR-01-01 | Hàm request_correction + API POST /api/corrections nhận file thật | SC-TRD-04 |
| E-TRD | [E-COR-01](project/01_management/stories/story-E-COR-01.md) | FE | T-COR-01-02 | Khối đính chính (item 31–39) + hộp thoại 43 | SC-TRD-04 |
| E-TRD | [E-COR-01](project/01_management/stories/story-E-COR-01.md) | QA | T-COR-01-03 | Kiểm thử E-COR-01 (phần SC-TRD-04) | SC-TRD-04 |
<!-- /gen:tasks -->

## Phụ lục B. Kiểm không sót (4 chiều)

Mỗi mục của 4 tập dưới đây phải có task / story, hoặc nằm ở bảng Phụ lục C. Script báo lỗi nếu thiếu hoặc mã không có trong spec.

<!-- gen:coverage -->
**Chiều 1 — item / event / validation của 7 screen spec** (event, validation đi theo item)

| Màn | Item | Task |
| --- | --- | --- |
| SC-LOT-01 | 1–7, 16–26 | T-LOT-01-07 |
| SC-LOT-01 | 8–15, 27 | T-LOT-01-10 |
| SC-LOT-02 | 1–13 | T-LOT-01-06 |
| SC-LOT-02 | 14–15 | T-LOT-01-08 |
| SC-LOT-03 | 1–9, 28–35 | T-LOT-03-03 |
| SC-LOT-03 | 10–18 | T-LOT-04-02 |
| SC-LOT-03 | 19–25 | T-LOT-02-02 |
| SC-LOT-03 | 26–27 | T-LOT-05-02 |
| SC-TRD-01 | 1–23 | T-TRD-01-11 |
| SC-TRD-02 | 1 | T-TRD-01-09, T-TRD-01-10 |
| SC-TRD-02 | 2–12 | T-TRD-01-09 |
| SC-TRD-03 | 1–13 | T-TRD-03-02 |
| SC-TRD-04 | 1–3, 6–20 | T-TRD-04-03 |
| SC-TRD-04 | 4, 21–27, 40, 42 | T-TRD-01-13 |
| SC-TRD-04 | 5, 41 | T-TRD-02-02 |
| SC-TRD-04 | 28–30 | T-TRD-04-04 |
| SC-TRD-04 | 31–39, 43 | T-COR-01-02 |

**Chiều 2 — feature**

| Mục | Task / story / NI |
| --- | --- |
| FT-LOT-01-01 | E-LOT-01 |
| FT-LOT-01-02 | E-LOT-01 |
| FT-LOT-01-03 | E-LOT-01 |
| FT-LOT-01-04 | E-LOT-01 |
| FT-LOT-01-05 | E-LOT-01 |
| FT-LOT-01-06 | NI-01 |
| FT-LOT-02-01 | E-LOT-02 |
| FT-LOT-02-02 | E-LOT-02 |
| FT-LOT-03-01 | E-LOT-03 |
| FT-LOT-03-02 | E-LOT-03 |
| FT-LOT-03-03 | E-LOT-03 |
| FT-LOT-03-04 | E-LOT-03 |
| FT-LOT-04-01 | E-LOT-04 |
| FT-LOT-05-01 | E-LOT-05 |
| FT-LOT-05-02 | E-LOT-02 |
| FT-LOT-05-03 | E-LOT-05 |
| FT-LOT-05-04 | E-LOT-05 |
| FT-TRD-01-01 | E-TRD-01 |
| FT-TRD-01-02 | E-TRD-01 |
| FT-TRD-01-03 | E-TRD-01 |
| FT-TRD-01-04 | E-TRD-01 |
| FT-TRD-02-01 | E-TRD-02 |
| FT-TRD-03-01 | E-TRD-03 |
| FT-TRD-03-02 | E-TRD-03 |
| FT-TRD-04-01 | E-TRD-04 |
| FT-TRD-04-02 | E-TRD-04 |
| FT-COR-01-01 | E-COR-01 |
| FT-COR-01-02 | NI-06 |
| FT-PTY-02-01 | E-PTY-02 |
| FT-PTY-02-02 | NI-04 |
| FT-PTY-02-03 | E-PTY-02 |
| FT-PTY-02-04 | E-TRD-01 |
| FT-USR-01-01 | E-USR-01 |
| FT-USR-01-02 | NI-05 |
| FT-USR-01-03 | NI-05 |
| FT-USR-01-04 | NI-05 |
| FT-USR-01-05 | NI-05 |
| FT-AUD-01-01 | E-AUD-01 |
| FT-OPS-01-01 | E-OPS-01 |
| FT-OPS-01-02 | E-OPS-01 |
| FT-OPS-01-03 | NI-07 |
| FT-OPS-02-01 | E-LOT-01 |
| FT-OPS-02-02 | E-LOT-01 |
| FT-OPS-02-03 | E-LOT-01 |

**Chiều 3 — task LAB-1**

| Mục | Task / story / NI |
| --- | --- |
| E-LOT-01.1 | E-LOT-01 |
| E-LOT-01.2 | E-LOT-01 |
| E-LOT-01.3 | NI-01 |
| E-LOT-02.1 | E-LOT-02 |
| E-LOT-03.1 | E-LOT-03 |
| E-LOT-03.2 | E-LOT-03 |
| E-LOT-04.1 | E-LOT-04 |
| E-LOT-05.1 | E-LOT-05 |
| E-TRD-01.1 | E-TRD-01 |
| E-TRD-01.2 | E-TRD-01 |
| E-TRD-01.3 | E-TRD-01 |
| E-TRD-02.1 | E-TRD-02 |
| E-TRD-03.1 | E-TRD-03 |
| E-TRD-04.1 | E-TRD-04 |
| E-COR-01.1 | E-COR-01 |
| E-USR-01.1 | E-USR-01 |
| E-USR-01.2 | NI-05 |
| E-PTY-02.1 | E-PTY-02 |
| E-AUD-01.1 | E-AUD-01 |
| E-OPS-01.1 | E-OPS-01 |
| E-OPS-02.1 | E-LOT-01 |
| E-OPS-02.2 | E-LOT-01 |
| E-OPS-02.3 | NI-07 |
| P3.1 | P3.1 |
| P3.2 | NI-13 |
| P3.3 | NI-13 |
| P6.3 | P6.4 |
| P6.4 | P6.4 |

**Chiều 4 — dòng "Việc LAB-5" (detail-design §4, _common §6.6)**

| Mục | Task / story / NI |
| --- | --- |
| SC-LOT-01 L1 | T-LOT-01-04, T-LOT-01-07 |
| SC-LOT-01 L2 | T-LOT-01-07 |
| SC-LOT-01 L3 | T-LOT-01-07 |
| SC-LOT-01 L4 | T-LOT-01-05, T-LOT-01-13, T-LOT-01-10 |
| SC-LOT-01 L5 | T-LOT-01-07 |
| SC-LOT-01 L6 | T-LOT-01-07 |
| SC-LOT-01 L7 | T-USR-01-02 |
| SC-LOT-01 L8 | T-LOT-01-04 |
| SC-LOT-02 P1 | T-OPS-01-01, T-LOT-01-02 |
| SC-LOT-02 P2 | T-OPS-01-03, T-LOT-01-06 |
| SC-LOT-02 P3 | T-OPS-01-01, T-OPS-01-03, T-LOT-01-06 |
| SC-LOT-02 P4 | T-LOT-01-06 |
| SC-LOT-02 P5 | T-LOT-01-02 |
| SC-LOT-02 P6 | T-LOT-01-02 |
| SC-LOT-02 P7 | T-LOT-01-05, T-LOT-01-13, T-LOT-01-08, T-LOT-01-09, T-LOT-01-11 |
| SC-LOT-02 P8 | T-LOT-01-08 |
| SC-LOT-02 P9 | T-LOT-01-06 |
| SC-LOT-02 P10 | T-LOT-01-02, T-LOT-01-03, T-LOT-01-06 |
| SC-LOT-03 P1 | T-LOT-02-01, T-LOT-02-02 |
| SC-LOT-03 P2 | T-OPS-01-02, T-LOT-03-03 |
| SC-LOT-03 P3 | T-LOT-02-02, T-LOT-03-03 |
| SC-LOT-03 P4 | T-LOT-04-01, T-LOT-04-02 |
| SC-LOT-03 P5 | T-LOT-04-02 |
| SC-LOT-03 P6 | T-USR-01-02, T-LOT-03-02 |
| SC-LOT-03 P7 | T-LOT-04-02 |
| SC-LOT-03 P8 | T-LOT-03-03 |
| SC-LOT-03 P9 | T-LOT-04-02 |
| SC-LOT-03 P10 | T-LOT-03-02, T-LOT-04-01 |
| SC-LOT-03 P11 | T-LOT-03-02, T-LOT-03-03 |
| SC-TRD-01 P1 | T-TRD-01-08, T-TRD-01-11 |
| SC-TRD-01 P2 | T-TRD-01-11 |
| SC-TRD-01 P3 | T-TRD-01-08 |
| SC-TRD-01 P4 | T-TRD-01-11 |
| SC-TRD-01 P5 | T-TRD-01-11 |
| SC-TRD-01 P6 | T-TRD-01-01, T-TRD-01-14 |
| SC-TRD-01 P7 | NI-08 |
| SC-TRD-01 P8 | T-TRD-01-12 |
| SC-TRD-02 P1 | T-TRD-01-04, T-TRD-01-09 |
| SC-TRD-02 P2 | T-TRD-01-05, T-TRD-01-10 |
| SC-TRD-02 P3 | T-TRD-01-09 |
| SC-TRD-02 P4 | T-TRD-01-09 |
| SC-TRD-02 P5 | T-TRD-01-09 |
| SC-TRD-02 P6 | T-TRD-01-09 |
| SC-TRD-02 P7 | NI-08 |
| SC-TRD-02 P8 | T-TRD-01-09 |
| SC-TRD-02 P9 | T-TRD-01-15 |
| SC-TRD-02 P10 | T-TRD-01-02, T-TRD-01-06, T-TRD-01-09 |
| SC-TRD-03 A1 | T-TRD-03-02 |
| SC-TRD-03 A2 | T-TRD-03-01, T-TRD-03-02 |
| SC-TRD-03 A3 | T-TRD-03-02 |
| SC-TRD-04 P1 | T-TRD-04-01, T-TRD-04-04 |
| SC-TRD-04 P2 | T-TRD-04-01, T-TRD-04-04 |
| SC-TRD-04 P3 | T-TRD-04-03 |
| SC-TRD-04 P4 | T-TRD-02-02 |
| SC-TRD-04 P5 | T-TRD-04-03 |
| SC-TRD-04 P6 | T-TRD-01-13, T-TRD-04-03 |
| SC-TRD-04 P7 | T-TRD-01-13 |
| SC-TRD-04 P8 | T-COR-01-02 |
| SC-TRD-04 P9 | T-TRD-01-13 |
| SC-TRD-04 P10 | T-OPS-01-03, T-COR-01-01, T-COR-01-02 |
| SC-TRD-04 P11 | T-USR-01-02, T-TRD-04-02 |
| SC-TRD-04 P12 | T-TRD-04-02 |
| SC-TRD-04 P13 | T-TRD-01-13, T-TRD-02-02, T-TRD-04-03, T-COR-01-02 |
| SC-TRD-04 P14 | T-TRD-01-11 |
| SC-TRD-04 P15 | NI-08 |
| SC-TRD-04 P16 | T-TRD-04-03 |
| SC-TRD-04 P17 | T-TRD-01-13, T-TRD-03-01 |
| SC-TRD-04 P18 | T-TRD-01-12 |
| _common E1 | T-USR-01-03 |
| _common E2 | T-P3.1-03 |
| _common E3 | T-USR-01-03 |
| _common E4 | T-P3.1-03 |
| _common E5 | T-P3.1-03 |

**Thêm — data-model D / G**

| Mục | Task / story / NI |
| --- | --- |
| D1 | T-OPS-01-01, T-LOT-01-02, T-COR-01-01 |
| D2 | T-LOT-01-01, T-LOT-01-05 |
| D3 | NI-09 |
| D4 | T-LOT-02-01 |
| D5 | NI-09 |
| D6 | NI-09 |
| D7 | T-AUD-01-01 |
| D8 | T-TRD-04-01 |
| D9 | T-LOT-01-02, T-TRD-01-02 |
| G1 | T-OPS-01-01, T-LOT-01-02, T-COR-01-01 |
| G2 | T-LOT-01-01, T-LOT-01-05 |
| G3 | T-LOT-02-01 |
| G4 | NI-09 |
| G5 | T-TRD-01-01 |
| G6 | T-PTY-02-01 |
| G7 | T-USR-01-01 |
| G8 | NI-09 |
| G9 | NI-09 |
| G10 | T-AUD-01-01 |
| G11 | NI-06 |
| G12 | T-TRD-01-12 |
| G13 | T-LOT-01-02, T-TRD-01-02 |
<!-- /gen:coverage -->

## Phụ lục C. Chưa thành issue, vì sao

<!-- gen:not-issue -->
| Mã | Việc | Vì sao | Mục đối chiếu |
| --- | --- | --- | --- |
| NI-01 | Danh mục mặt hàng / nhóm hàng SC-LOT-04→07 | Ngoài 7 màn của LAB-4 (PREMISE H1). Lô dùng dữ liệu mẫu nạp ở T-LOT-01-01. | FT-LOT-01-06, E-LOT-01.3 |
| NI-02 | Màn cấu hình hạng thẩm định | Ngoài 7 màn. Bảng appraisal_grades và dữ liệu mẫu đã có ở T-LOT-02-01 (phần trong 7 màn của SC-LOT-03 P1). | — |
| NI-03 | Lịch sử sửa lô hiện trên SC-LOT-03 | LAB-4 để sau ; thiết kế màn chưa có. Lịch sử sửa vẫn nằm trong audit_logs (T-LOT-04-01). | — |
| NI-04 | Hồ sơ bên tham gia E-PTY-01; kiểm hiệu lực lúc bàn giao | Màn quản lý hồ sơ và bàn giao ngoài 7 màn. Bên tham gia dùng dữ liệu mẫu (T-PTY-02-01). | FT-PTY-02-02 |
| NI-05 | MFA, timeout theo role, khóa tạm, log bất thường | E-USR-01.2; không role nào của 7 màn (001–005) cần MFA (NFR-SEC-01 chỉ 006, 008, 009). | FT-USR-01-02, FT-USR-01-03, FT-USR-01-04, FT-USR-01-05, E-USR-01.2 |
| NI-06 | Danh sách, gửi lại, duyệt đính chính (SC-COR-01, SC-COR-02, E-COR-02); khôi phục CHECK tách người duyệt | Ngoài 7 màn (PREMISE H4). T-TRD-04-01 chỉ thêm dòng ghi trade_events vào hai hàm của SC-COR-02. | FT-COR-01-02, G11 |
| NI-07 | Lưu trữ lạnh ảnh / chứng từ; offline bàn giao; đổi deliveries.id sang uuid | Thuộc bàn giao và vận hành, ngoài 7 màn. | FT-OPS-01-03, E-OPS-02.3 |
| NI-08 | Sửa câu trong tài liệu yêu cầu (user-stories, screen-list); dòng không còn việc | Việc tài liệu ở repo phân tích nội bộ, không phải việc dev. SC-TRD-01 P7: tài liệu cũ đã xóa, không còn việc. | SC-TRD-02 P7, SC-TRD-04 P15, SC-TRD-01 P7 |
| NI-09 | 完納奨励金 và các nhóm ngoài 7 màn (bàn giao, đối soát, khóa ngày, tiền khuyến khích, báo cáo, thông báo, tra cứu audit, vận hành, tra cứu bên ngoài) | Phạm vi LAB-5 = 7 màn LAB-4 (PREMISE H1). Biết đề yêu cầu tách riêng 完納奨励金; người dùng chấp nhận rủi ro (task-breakdown §3). | D3, D5, D6, G4, G8, G9 |
| NI-10 | Quyền 011 xem SC-STL-01 / SC-INC-01 | Màn ngoài 7 màn; việc LAB-4 chuyển sang nhưng không thuộc backlog này. | — |
| NI-11 | Soát câu tiếng Nhật mới của thiết kế | Việc của người đọc tiếng Nhật, không phải task dev; theo dõi ở rủi ro. | — |
| NI-12 | Hạ tầng production: DNS / WAF, giám sát, backup, runbook, staging UAT | Không cần để làm 7 màn; nằm ở phase hạ tầng của LAB-1. | — |
| NI-13 | Review chéo / tech lead, planning, demo cuối sprint | Không tính vào giờ task (bước 4); ghi ở sức chứa sprint. | P3.2, P3.3 |
<!-- /gen:not-issue -->
