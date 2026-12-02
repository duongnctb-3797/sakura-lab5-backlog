# E-TRD-03 · Kết quả đấu giá

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-TRD Giao dịch |
| Function | F-TRD-03 |
| Feature | FT-TRD-03-01, FT-TRD-03-02 |
| Task LAB-1 tương ứng | E-TRD-03.1 |
| Màn hình | SC-TRD-03 |
| Role | 003 Giao dịch |

**User story:** Là nhân viên giao dịch, tôi muốn nhập kết quả cuối của phiên đấu giá ngay sau phiên, để kết quả có người chịu trách nhiệm và vào đối soát ngày mà không qua phiếu, fax.

**Phạm vi:** Ghi và xác nhận kết quả cuối (người thắng, số lượng, đơn giá, giờ chốt). Dùng chung API, hàm DB và form với E-TRD-01.

**Ngoài phạm vi:** Điều hành phiên, chọn lô đi đấu giá, OCR / nhận dạng ký hiệu (P-10, FR-SERI-01).

## Tiêu chí chấp nhận (AC)

- AC-1 003 nhập người thắng, số lượng, đơn giá, giờ chốt → lưu, kind = đấu giá
- AC-2 Kết quả hợp lệ → xác nhận, ghi người xác nhận, trừ số lượng lô
- AC-3 Người thắng hết hiệu lực, vượt số khả dụng, lô chưa 公開 → từ chối như E-TRD-01
- AC-4 Không có OCR, không suy kết quả từ ảnh
- AC-5 Cả luồng làm được bằng bàn phím
- AC-6 Giờ chốt không ở tương lai quá 5 phút và không trước 00:00 JST của ngày nghiệp vụ (SC-TRD-03 §2, thiết kế thêm)

**Ràng buộc kỹ thuật:** Khung giờ đấu giá trong RFP chưa thống nhất; mốc 00:00 JST là thiết kế LAB-4 suy luận (SC-TRD-03 §2).

**Điểm chờ KH:** Q11 (1)

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-TRD-03-01 | ★ Giờ đấu giá trong ngày nghiệp vụ: app_auction_time_ok | SC-TRD-03, SC-TRD-04 | T-TRD-01-02, T-TRD-01-07 |
| FE | T-TRD-03-02 | Màn SC-TRD-03 trên form dùng chung | SC-TRD-03 | T-TRD-01-09, T-TRD-03-01 |
| QA | T-TRD-03-03 | Kiểm thử E-TRD-03 | SC-TRD-03 | T-TRD-03-02, T-TRD-01-11 |
