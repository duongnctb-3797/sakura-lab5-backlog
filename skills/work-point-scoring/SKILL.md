---
name: work-point-scoring
description: Chấm SWP (Work Point = Scope × Complexity) cho từng task trong backlog, mỗi điểm kèm một dòng lý do trỏ spec; cộng lên story / epic; gắn cờ task lệch; xuất báo cáo HTML tự chứa để Leader review mẫu. Dùng khi cần chấm hoặc chấm lại SWP cho backlog.json.
---

# Work Point Scoring (SWP)

Chấm độ lớn công việc của từng task bằng hai trục độc lập, không quy ra giờ. Giờ được quy ở bước sau (`giờ = SWP × k`, xem `estimate.md`).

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
| 3 | Khó kỹ thuật | transaction nhiều bảng, đồng thời, offline / đồng bộ, nhiều biến tương tác |

**SWP = S × C** ∈ {1, 2, 3, 4, 6, 9}.
- 9 → **bắt tách** task trước khi chấm tiếp.
- 6 → xem có tách được không; giữ thì ghi vì sao.

## Quy trình
1. **Chấm từng task:** S và C, mỗi trục 1 dòng lý do có mã spec. Không chấm theo cảm giác "to / nhỏ"; chỉ dựa vào AC và spec.
2. **Cộng lên:** SWP story = tổng task; epic = tổng story.
3. **So chéo trong backlog:** các task cùng kiểu (vd. API danh sách của các màn) có SWP khác nhau → cờ `lech-cung-kieu`, ghi chênh vì sao hoặc sửa.
4. **So với LAB-1:** task khớp 1:1 với task LAB-1 mà tỷ lệ giờ LAB-1 / SWP lệch xa trung vị → cờ `lech-lab1`.
5. **Chọn mẫu cho Leader (~10–12 task):** mỗi epic ≥ 2; mọi task nhãn `rang-buoc-dac-thu`; mọi task bị cờ; task SWP cao nhất và thấp nhất.
6. **Xuất báo cáo:** `swp-report/index.html` (tự chứa, mở offline) + `swp-report/scores.json`. Chạy `python -I skills/work-point-scoring/scripts/build-swp-report.py` ở gốc repo: tính SWP, tổng story / epic, kiểm luật 9 / 6, so LAB-1 (`swp-report/lab1-reference.json`, story lệch phải có giải thích ở `story_notes`), chọn mẫu, sinh HTML.
7. **Leader review mẫu:** sửa điểm nào thì áp cho mọi task cùng kiểu, ghi lại vào phần "Đã sửa sau review".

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
  "flags": ["lech-cung-kieu"],
  "sample": true,
  "reviewed": null
}
```

## Báo cáo HTML gồm
1. Thang chấm và giả định (phần trên).
2. Bảng tổng: epic / story / số task / tổng SWP, phân bố SWP (1–9).
3. Bảng task mẫu cho Leader: S, C, SWP, lý do, cờ, ô ghi chú review.
4. Bảng toàn bộ task (lọc theo epic, cờ).
5. Đã sửa sau review: điểm cũ → mới, lý do, các task áp theo.

## Không làm
- Không quy giờ trong skill này.
- Không sửa backlog (tách task là việc của bước break task; skill chỉ báo task cần tách).
