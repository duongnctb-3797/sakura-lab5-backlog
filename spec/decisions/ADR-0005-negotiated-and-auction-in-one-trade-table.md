# ADR-0005 — Thỏa thuận và đấu giá chung một bảng giao dịch; đấu giá chỉ ghi kết quả cuối; 003 tự xác nhận

**Trạng thái:** Chấp nhận — prototype LAB-2 đã làm
**Ngày:** 2026-11-28 (quyết định gốc: LAB-2 phase 2 và phase 5, 2026-11-18 / 21)
**Liên quan:** FR-AITAI-01/02/03, FR-SERI-01/02/03, FIG-009 p.22, FIG-012 p.39, B.3 p.70, SCOPE-OUT-02, Q11, P-10 · màn SC-TRD-01…04

## Bối cảnh

- Chợ Sakura **không phải chợ chỉ đấu giá**: giao dịch thỏa thuận trực tiếp (相対取引) khoảng 90%, đấu giá (せり) khoảng 10% (FIG-009 p.22, C.5 p.73, Trích). Thỏa thuận là luồng chính (B.3 p.70, FR-AITAI-01 p.40, Trích).
- Đấu giá: hệ thống **chỉ ghi kết quả cuối** do người vận hành nhập (người thắng, số lượng, đơn giá, thời điểm, người xác nhận), không nhận dạng ký hiệu ra giá viết tay (FR-SERI-01/02 p.40, SCOPE-OUT-02 p.25, Trích). Điều hành phiên và chọn lô đi đấu giá nằm ngoài hệ thống (P-10).
- Cả hai loại đều phải: gắn ngày nghiệp vụ, bên tham gia, lô (B.3); kiểm hiệu lực người mua và số lượng lô lúc xác nhận (FR-AITAI-02); đi vào đối soát, xuất kế toán, đính chính như nhau.
- FIG-012 (p.39, Trích) có 5 trạng thái 下書き · 確認待ち · 確定 · 取消 · 更正; RFP không nói ai xác nhận ở 確認待ち (Q11 (1)). Màn hiển thị đúng nhãn này; prototype đang hiện 確定待ち / 訂正中 → đổi ở LAB-5 (data-model G12, người dùng duyệt 2026-11-28).

## Quyết định

- **Một bảng `trades`**, cột `kind` = `negotiated` (相対) / `auction` (せり). Đấu giá có thêm `auction_at` (thời điểm chốt, bắt buộc, không ở tương lai); thỏa thuận thì để trống (CHECK).
- Hai màn nhập riêng cho đúng thao tác thực tế: SC-TRD-02 (thỏa thuận) và SC-TRD-03 (kết quả đấu giá). Danh sách SC-TRD-01 và chi tiết SC-TRD-04 dùng chung, lọc theo loại.
- Cả hai đi qua cùng một luồng: lưu 下書き → 確定 (kiểm hiệu lực người mua, số lượng, lô 公開, ngày chưa khóa); bị từ chối thì giữ nháp và hiện lý do.
- **003 tự xác nhận** (lưu người và giờ xác nhận); không dùng 確認待ち; người mua không xác nhận trên hệ thống (Giả định Q11 (1)). Giá trị `pending` vẫn giữ trong enum để bật lại nếu KH cần.

## Phương án đã bỏ

| Phương án | Vì sao bỏ |
|---|---|
| Hai bảng `negotiated_trades` / `auction_results` | Đối soát, xuất kế toán, đính chính, bàn giao, báo cáo theo loại (RPT-11) phải gộp hai nguồn ở mọi chỗ; khóa ngoại từ bàn giao / đính chính trỏ hai nơi |
| Module điều hành phiên đấu giá (mở phiên, nhận giá, chốt) | Ngoài phạm vi: RFP chỉ cần kết quả cuối (FR-SERI-01), điều hành phiên ngoài hệ thống (P-10) |
| Bước 確認待ち với người duyệt thứ hai | RFP không nêu ai duyệt; thêm một bước cho tới 1,200 giao dịch / ngày cao điểm (FIG-LOAD-01 p.52) làm chậm hiện trường; chờ Q11 |

## Hệ quả

**Được**
- Mọi luật xác nhận viết một lần trong `confirm_trade`; đấu giá không có đường tắt bỏ qua kiểm hiệu lực người mua.
- Báo cáo theo loại giao dịch chỉ là lọc `kind`.
- Luồng thỏa thuận (chính) không bị thiết kế theo khuôn đấu giá.

**Mất / phải lo**
- Cột `auction_at` chỉ có nghĩa với một loại → phải giữ CHECK theo `kind`.
- Nếu KH trả lời Q11 (1) cần người duyệt: bật `pending`, thêm role duyệt giao dịch, thêm màn hàng đợi chờ duyệt.
- Giờ đấu giá chưa ràng theo ngày nghiệp vụ (ghi chú review LAB-2 phase 5) → việc cho LAB-5.

## Khi nào xem lại

KH trả lời Q11; KH muốn đưa giao dịch từ xa (SCOPE-OUT-03, tùy chọn phase 2) vào phạm vi.

## Nguồn

RFP p.22, p.25, p.39, p.40, p.70, p.73 (Trích) · Q11, P-10 · migration 0003 (`trade_kind`, `trades`), 0007 (`confirm_trade`, `cancel_trade`), 0022 (`auction_at`) · `scripts/test-trade-draft-functions.mjs`.
