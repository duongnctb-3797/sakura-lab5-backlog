# Schedule — LAB-5 backlog

## 1. Lịch sprint (giả lập)

| Sprint | Từ | Đến | Ghi chú |
|---|---|---|---|
| — | 2027-02-01 | 2027-02-12 | Tuần khởi động + nghỉ Tết Nguyên đán (mùng 1 = 2027-02-06); không xếp sprint |
| Sprint 1 | 2027-02-15 | 2027-02-26 | 10 ngày làm việc; **sprint duy nhất được giả lập** (bước 5) |

Lịch LAB-1 cho phase phát triển bắt đầu 2027-02-01, nhưng chưa trừ Tết Nguyên đán (rủi ro R-014 của LAB-1 chỉ kể Tết dương lịch, Golden Week, 30/4 – 1/5). Người dùng chọn dời Sprint 1 ra sau Tết (2026-12-02), nên phát triển bắt đầu muộn 2 tuần so với lịch LAB-1. Ảnh hưởng tới mốc: xem `progress-report.md`. Ngày nghỉ Tết chính thức là thông tin ngoài RFP, cần kiểm lại khi có lịch nhà nước.

Sức chứa mỗi người / sprint = 10 ngày × 6 giờ × tỷ lệ tham gia (bước 5). Lịch cả dự án theo WBS của estimate LAB-1; backlog này chỉ gồm 7 màn Lô + Giao dịch và phần nền tảng chúng gọi.

## 2. Mốc

Mốc của cả dự án theo lịch estimate LAB-1 (team tự lập, không phải số của RFP). Backlog này là một phần của phase phát triển; rủi ro trễ so với các mốc: [progress-report.md](../../progress-report.md) §4.

| Mốc | Ngày (lịch LAB-1) | Liên quan backlog LAB-5 |
|---|---|---|
| Kết thúc phase phát triển | 2027-05-07 | 7 màn Lô + Giao dịch phải xong trước mốc này |
| M-04 Sẵn sàng chuyển đổi dữ liệu + UAT | 2027-06-04 | Kiểm thử tích hợp / hệ thống đạt |
| M-06 Go-live (mục tiêu) | 2027-08-09 | — |

## 3. WBS (Epic / Story)

Epic là nhóm chức năng, không phải phase. Story giữ mã LAB-1. Sinh từ `backlog/` — sửa JSON rồi chạy `scripts/render-backlog.py`.

<!-- gen:wbs -->
| Epic | Story | Tên | Function | Màn hình | Nhóm | Task |
| --- | --- | --- | --- | --- | --- | --- |
| E-BASE Nền tảng | [E-USR-01](stories/story-E-USR-01.md) | Đăng nhập theo role | F-USR-01 | SC-USR-01 | BE / FE / QA | 4 |
| E-BASE Nền tảng | [E-PTY-02](stories/story-E-PTY-02.md) | Kiểm tra hiệu lực bên tham gia | F-PTY-02 | SC-TRD-02, SC-TRD-03, SC-LOT-02 | BE / QA | 2 |
| E-BASE Nền tảng | [E-AUD-01](stories/story-E-AUD-01.md) | Ghi audit log | F-AUD-01 | — | BE / QA | 2 |
| E-BASE Nền tảng | [E-OPS-01](stories/story-E-OPS-01.md) | Đính kèm file dùng chung | F-OPS-01 | SC-LOT-02, SC-LOT-03, SC-TRD-04 | BE / FE / QA | 4 |
| E-BASE Nền tảng | [P3.1](stories/story-P3.1.md) | UI và hàm DB dùng chung | — | SC-LOT-01, SC-LOT-02, SC-LOT-03, SC-TRD-01, SC-TRD-02, SC-TRD-03, SC-TRD-04 | BE / FE / QA | 5 |
| E-BASE Nền tảng | [P6.4](stories/story-P6.4.md) | Môi trường và CI | — | — | Infra | 2 |
| E-LOT Lô hàng | [E-LOT-01](stories/story-E-LOT-01.md) | Tiếp nhận lô | F-LOT-01 | SC-LOT-01, SC-LOT-02 | BE / FE / QA | 13 |
| E-LOT Lô hàng | [E-LOT-02](stories/story-E-LOT-02.md) | Ghi kết quả thẩm định | F-LOT-02 | SC-LOT-03 | BE / FE / QA | 3 |
| E-LOT Lô hàng | [E-LOT-03](stories/story-E-LOT-03.md) | Số lượng khả dụng và trang chi tiết lô | F-LOT-03 | SC-LOT-03 | BE / FE / QA | 4 |
| E-LOT Lô hàng | [E-LOT-04](stories/story-E-LOT-04.md) | Sửa lô có lý do | F-LOT-04 | SC-LOT-03 | BE / FE / QA | 3 |
| E-LOT Lô hàng | [E-LOT-05](stories/story-E-LOT-05.md) | Công khai lô | F-LOT-05 | SC-LOT-03 | BE / FE / QA | 3 |
| E-TRD Giao dịch | [E-TRD-01](stories/story-E-TRD-01.md) | Giao dịch thỏa thuận | F-TRD-01 | SC-TRD-01, SC-TRD-02, SC-TRD-04 | BE / FE / QA | 15 |
| E-TRD Giao dịch | [E-TRD-02](stories/story-E-TRD-02.md) | Hủy giao dịch | F-TRD-02 | SC-TRD-04 | BE / FE / QA | 3 |
| E-TRD Giao dịch | [E-TRD-03](stories/story-E-TRD-03.md) | Kết quả đấu giá | F-TRD-03 | SC-TRD-03 | BE / FE / QA | 3 |
| E-TRD Giao dịch | [E-TRD-04](stories/story-E-TRD-04.md) | Tra cứu, lịch sử giao dịch | F-TRD-04 | SC-TRD-04 | BE / FE / QA | 5 |
| E-TRD Giao dịch | [E-COR-01](stories/story-E-COR-01.md) | Gửi đính chính (phần trên SC-TRD-04) | F-COR-01 | SC-TRD-04 | BE / FE / QA | 3 |
<!-- /gen:wbs -->
