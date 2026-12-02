---
name: work-point-scoring
description: Chấm SWP (Work Point = Scope × Complexity) cho từng task trong backlog, mỗi điểm kèm một dòng lý do trỏ spec; cộng lên story / epic; gắn cờ task lệch; xuất báo cáo HTML tự chứa để Leader review mẫu; sau review quy giờ bằng hệ số k lấy từ task mốc LAB-1. Dùng khi cần chấm, chấm lại SWP hoặc quy giờ cho backlog.json.
---

# Work Point Scoring (SWP)

Chấm độ lớn công việc của từng task bằng hai trục độc lập. Giờ quy ở bước riêng, sau khi Leader review xong (`giờ = ⌈SWP × k⌉`, mục "Quy giờ").

> **Giả định:** thang dưới đây do nhóm tự đặt theo tài liệu Work Point của khóa học (bản chính thức "sắp ra mắt"). Có thể lệch chuẩn công ty, Leader calibrate ở bước review mẫu.

## Đầu vào
- `backlog.json`: danh sách epic → story → task (mã, tiêu đề, mô tả, AC, mã spec liên quan, nhãn).
- `spec/`: screen spec, detail design, data model, ADR. Lý do chấm phải trỏ về đây bằng mã (vd. `SC-TRD-02 §2`, `ADR-0004`, `D9`).
- (Tùy chọn) bảng task LAB-1 để so chéo.

## Thang chấm

**Scope (S)** — task chạm bao nhiêu thứ:
| S | Nghĩa | Ví dụ |
|---|---|---|
| 1 | Một mảnh nhỏ | 1 hàm DB đơn, 1 validation, 1 thành phần UI |
| 2 | Một thành phần trọn vẹn | 1 API kèm hàm DB, hoặc 1 màn / form đủ trạng thái |
| 3 | Nhiều thành phần | API + hàm DB + màn, hoặc nhiều API liên quan |

**Complexity (C)** — logic khó tới đâu:
| C | Nghĩa | Dấu hiệu |
|---|---|---|
| 1 | CRUD / hiển thị | đọc, ghi thẳng, lọc, phân trang |
| 2 | Có luật nghiệp vụ | nhiều nhánh, chuyển trạng thái, kiểm quyền / tư cách |
| 3 | Khó kỹ thuật | khóa dòng, đồng thời, sổ số lượng, offline / đồng bộ |

Quy ước Leader chốt sau review (2026-12-02): transaction ghi nhiều bảng thông thường vẫn là **C2**; C3 chỉ khi có một trong bốn dấu hiệu trên. Hàm có chuyển trạng thái tối thiểu C2. Quy ước mới ghi vào `scores.json` → `review_rules` (hiện ở HTML mục 1).

**SWP = S × C** ∈ {1, 2, 3, 4, 6, 9}.
- 9 → **bắt tách** task trước khi chấm tiếp.
- 6 → xem có tách được không; giữ thì ghi vì sao.

## Quy trình
1. **Chấm từng task:** S và C, mỗi trục 1 dòng lý do có mã spec. Không chấm theo cảm giác "to / nhỏ"; chỉ dựa vào AC và spec.
2. **Cộng lên:** SWP story = tổng task; epic = tổng story.
3. **So chéo trong backlog:** các task cùng kiểu (vd. API danh sách của các màn) có SWP khác nhau → cờ `lech-cung-kieu`, ghi chênh vì sao hoặc sửa.
4. **So với LAB-1:** task khớp 1:1 với task LAB-1 mà tỷ lệ giờ LAB-1 / SWP lệch xa trung vị → cờ `lech-lab1`.
5. **Chọn mẫu cho Leader:** mọi task nhãn `rang-buoc-dac-thu`; mọi task bị cờ lệch / bắt tách; task SWP cao nhất và thấp nhất; task lớn nhất của story lệch LAB-1; mỗi epic ≥ 2; task đã review luôn giữ trong mẫu. Số mẫu theo luật, không ép (backlog LAB-5: 25 / 74).
6. **Xuất báo cáo:** chạy `python -I skills/work-point-scoring/scripts/build-swp-report.py` ở gốc repo: tính SWP, tổng story / epic, kiểm luật 9 / 6, so LAB-1 (`swp-report/lab1-reference.json`, story lệch phải có giải thích ở `story_notes`), chọn mẫu, sinh `swp-report/index.html` (tự chứa, mở offline) và điền các khối `<!-- gen:… -->` của `estimate.md`.
7. **Leader review mẫu:** mỗi mẫu ghi `reviewed` (`verdict` đồng ý / sửa, `before` → `after`, `note`). Sửa điểm nào thì áp cho mọi task cùng kiểu; quy ước mới ghi vào `review_rules`. Task SWP 9 bị tách thì tách ở backlog (bước break task), task mới lấy số kế tiếp ở cuối story.
8. **Quy giờ** (sau review): Leader chốt 3–5 story mốc khớp 1:1 một task LAB-1 **trước khi xem giờ**, ghi vào `scores.json` → `hours.milestones` (mốc bỏ thì vào `hours.excluded` kèm lý do). Script (`swp_hours.py`) tính k = trung vị (giờ LAB-1 / SWP) của mốc, giờ task = ⌈SWP × k⌉, chặn task > 16 giờ, cảnh báo khi sửa giờ tay (`hours.overrides`) quá 10 % số task. Không gõ k bằng tay.

## Đầu ra `scores.json` (mỗi task một dòng)
```json
{
  "id": "T-TRD-02-03",
  "title": "...",
  "scope": 2,
  "complexity": 3,
  "swp": 6,
  "scope_reason": "API lưu giao dịch + hàm DB (SC-TRD-02 §2 API-3)",
  "complexity_reason": "2 người xác nhận cùng lúc, trừ sổ số lượng trong 1 transaction (ADR-0004)",
  "flags": ["xem-tach"],
  "flag_note": "SWP 6: một transaction, không tách",
  "sample": true,
  "reviewed": {"by": "Leader", "date": "2026-12-02", "verdict": "đồng ý"},
  "hours": 12
}
```
Cấp file: `scale_note`, `review_rules`, `hours` (`rule`, `milestones`, `excluded`, `overrides`, `k` do script tính).

## Báo cáo HTML gồm
1. Thang chấm và giả định (phần trên).
2. Bảng tổng: epic / story / số task / tổng SWP, phân bố SWP (1–9).
3. Bảng task mẫu cho Leader: S, C, SWP, lý do, cờ, ô ghi chú review.
4. Bảng toàn bộ task (lọc theo epic, cờ).
5. Đã sửa sau review: điểm cũ → mới, lý do, các task áp theo.

`estimate.md` (khối sinh): tổng SWP theo epic / story · bảng mẫu kèm kết quả review · bảng mốc và k · so giờ với LAB-1 theo epic / story.

## Không làm
- Không quy giờ trước khi Leader review xong và chốt mốc.
- Không sửa backlog (tách task là việc của bước break task; skill chỉ báo task cần tách).
- Không ghi lên GitHub Project; việc đó do `scripts/push-backlog-to-github.py` đọc `scores.json` (field SWP, Giờ ước lượng).
