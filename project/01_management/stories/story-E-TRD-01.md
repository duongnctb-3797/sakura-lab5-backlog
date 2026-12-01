# E-TRD-01 · Giao dịch thỏa thuận

> Sinh từ `backlog/` bằng `scripts/render-backlog.py` — sửa JSON rồi chạy lại, không sửa tay file này.

| Mục | Giá trị |
| --- | --- |
| Epic | E-TRD Giao dịch |
| Function | F-TRD-01 |
| Feature | FT-TRD-01-01, FT-TRD-01-02, FT-TRD-01-03, FT-TRD-01-04, FT-PTY-02-04 |
| Task LAB-1 tương ứng | E-TRD-01.1, E-TRD-01.2, E-TRD-01.3 |
| Màn hình | SC-TRD-01, SC-TRD-02, SC-TRD-04 |
| Role | 003 Giao dịch (tạo, xác nhận); 005 Đối soát (xem danh sách) |

**User story:** Là nhân viên giao dịch, tôi muốn tạo và xác nhận giao dịch thỏa thuận ngay tại bàn điều hành, để kết quả được ghi một lần, có người chịu trách nhiệm, không phải chép lại từ phiếu giấy và fax.

**Phạm vi:** Danh sách giao dịch (SC-TRD-01); tạo nháp → xác nhận (SC-TRD-02); sửa nháp và xác nhận nháp ở SC-TRD-04 (vùng D, hộp thoại 40, 42); kiểm lúc xác nhận; cảnh báo hạn mức ACT-03.

**Ngoài phạm vi:** Hủy (E-TRD-02), đấu giá (E-TRD-03), xem chi tiết / lịch sử (E-TRD-04), đính chính (E-COR-01), thanh toán / chuyển tiền (SCOPE-OUT-05).

## Tiêu chí chấp nhận (AC)

- AC-1 Lô 公開 còn số khả dụng → 003 nhập lô, người mua, số lượng, đơn giá rồi lưu → giao dịch 下書き, ngày nghiệp vụ = hôm nay JST (không sửa được, P-30)
- AC-2 Nháp hợp lệ → 003 xác nhận → 確定, mã giao dịch duy nhất, ghi người + giờ xác nhận, lô trừ đúng số đã bán, có audit
- AC-3 Người mua hết hiệu lực / tạm đình chỉ lúc xác nhận → từ chối, hiện lý do, nháp giữ lại, lô không đổi; không có nút vượt chặn (P-18)
- AC-4 Số lượng > số khả dụng → từ chối, hiện lý do, nháp giữ lại
- AC-5 Lô chưa 公開 → không cho tạo / xác nhận, hiện lý do (P-11, Q13)
- AC-6 Người mua ACT-03 vượt hạn mức ngày → chỉ cảnh báo, vẫn xác nhận được (Q10)
- AC-7 Thiếu trường / sai giới hạn → báo dưới đúng ô, không gửi
- AC-8 Cả luồng tạo → xác nhận làm được chỉ bằng bàn phím (NFR-USE-01)
- AC-9 Danh sách mặc định ngày nghiệp vụ hôm nay; lọc trạng thái, loại, người mua, mã giao dịch, mã lô; phân trang 100 dòng

**Ràng buộc kỹ thuật:** Ngày cao điểm ~1,200 giao dịch, 600 lô (FIG-LOAD-01); thao tác giao dịch không chậm giờ cao điểm (NFR-PERF-02); hai người xác nhận cùng lô không làm số âm (ADR-0004).

**Điểm chờ KH:** Q07, Q10, Q11 (1), Q13

## Task

| Nhóm | Mã | Task | Màn hình | Phụ thuộc |
| --- | --- | --- | --- | --- |
| BE | T-TRD-01-01 | Migration trades, trade_adjustments, corrections, correction_events, view trade_effective, RLS, index | SC-TRD-01 | T-P6.4-01, T-LOT-01-01, T-PTY-02-01 |
| BE | T-TRD-01-02 | ★ Hàm create_trade_draft, chống tạo trùng bằng p_id | SC-TRD-02, SC-TRD-03 | T-TRD-01-01, T-P3.1-01, T-AUD-01-01, T-TRD-04-01 |
| BE | T-TRD-01-03 | Hàm confirm_trade: transaction, khóa dòng, kiểm, trừ sổ lô | SC-TRD-02, SC-TRD-04 | T-TRD-01-02, T-LOT-03-01, T-PTY-02-01, T-TRD-04-01 |
| BE | T-TRD-01-04 | ★ Cảnh báo hạn mức ACT-03 (chỉ cảnh báo, không chặn) | SC-TRD-02, SC-TRD-03 | T-TRD-01-03, T-TRD-01-05 |
| BE | T-TRD-01-05 | API GET /api/trades/options (tìm lô ở server) | SC-TRD-02, SC-TRD-03, SC-TRD-01 | T-TRD-01-01, T-USR-01-02 |
| BE | T-TRD-01-06 | API POST /api/trades (lưu nháp, lưu + xác nhận) | SC-TRD-02, SC-TRD-03 | T-TRD-01-02, T-TRD-01-03, T-USR-01-02 |
| BE | T-TRD-01-07 | Hàm update_trade_draft + API PATCH /api/trades/{id}, POST /api/trades/{id}/confirm | SC-TRD-04 | T-TRD-01-03, T-TRD-04-01, T-USR-01-02 |
| BE | T-TRD-01-08 | API GET /api/trades (lọc, phân trang, giá trị hiệu lực) | SC-TRD-01 | T-TRD-01-01, T-USR-01-02 |
| FE | T-TRD-01-09 | Form dùng chung trade-entry-form (SC-TRD-02) | SC-TRD-02 | T-TRD-01-06, T-P3.1-03, T-P3.1-04, T-TRD-01-05 |
| FE | T-TRD-01-10 | Ô chọn lô tìm ở server, giữ thao tác bàn phím | SC-TRD-02, SC-TRD-03 | T-TRD-01-05 |
| FE | T-TRD-01-11 | Màn SC-TRD-01 danh sách giao dịch | SC-TRD-01 | T-TRD-01-08, T-P3.1-02, T-TRD-01-05 |
| FE | T-TRD-01-12 | ★ Nhãn trạng thái giao dịch theo FIG-012 (確認待ち, 更正) | SC-TRD-01, SC-TRD-04 | T-P3.1-02 |
| FE | T-TRD-01-13 | SC-TRD-04 vùng D sửa nháp + hộp thoại xác nhận (40), lưu nháp (42) | SC-TRD-04 | T-TRD-01-07, T-TRD-01-09, T-TRD-04-03, T-TRD-01-05 |
| QA | T-TRD-01-14 | ★ Test hai người xác nhận cùng lô + load test giờ cao điểm | SC-TRD-01, SC-TRD-02 | T-TRD-01-03, T-TRD-01-08 |
| QA | T-TRD-01-15 | Kiểm thử E-TRD-01 | SC-TRD-01, SC-TRD-02, SC-TRD-04 | T-TRD-01-11, T-TRD-01-13 |
