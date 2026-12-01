# ADR-0006 — Làm việc khi mất mạng: lưu tạm trên tablet cho đúng 2 tác vụ, đồng bộ không tạo trùng

**Trạng thái:** Đề xuất — **prototype LAB-2 chưa làm** (mock); là việc mới của LAB-5
**Ngày:** 2026-11-28 (hướng đi chốt từ proposal LAB-1 §5.1 phương án A; P-22)
**Liên quan:** NFR-AVL-02, 09-04 p.53, TBL-ROLE-01 p.14, P-22, P-29, P-30, R-006 · [architecture.md](../system/architecture.md) §3.3 · [data-model.md](../system/data-model.md) D2, G2

## Bối cảnh

- Khu tiếp nhận và khu bàn giao là hiện trường, mạng có thể đứt ngắn. Bên dự thầu phải nêu: tác vụ nào làm tiếp được khi mất kết nối ngắn, dữ liệu lưu cục bộ hay vào hàng đợi, cách cảnh báo, điều hòa (reconcile) và phân định trách nhiệm khi đồng bộ lại (09-04 p.53, NFR-AVL-02, Trích). RFP **không** đòi offline cho mọi nghiệp vụ (09-04, Trích).
- ROLE-INTAKE hiện "tạo số tạm" khi tiếp nhận (TBL-ROLE-01 p.14, ASIS-01 p.27, Trích).
- Proposal LAB-1 §5.1 so 2 cách: A. web có lưu tạm trên máy · B. mất mạng thì ghi giấy rồi nhập lại. Đã chốt **A** (PREMISE §1).
- Tablet dùng chung, đổi ca (R-006).

## Quyết định

1. **Chỉ 2 tác vụ** làm được khi mất mạng (P-22): (1) tiếp nhận lô của 001; (2) ghi bàn giao và ngoại lệ bàn giao của 004. Mọi tác vụ khác, **kể cả xác nhận giao dịch**, cần mạng (vì phải khóa số lượng lô trên server — ADR-0002, ADR-0004).
2. **Lưu tạm trên trình duyệt** (IndexedDB) thành hàng đợi; mỗi bản ghi có khóa idempotent (UUID form sinh khi mở, dùng làm luôn khóa chính `lots.id` — cùng cơ chế chống tạo trùng của mọi thao tác tạo khi có mạng, _common §5), số tạm (lô; định dạng ở SC-LOT-02 detail design, phải khác mã giao dịch `T{yymmdd}-…`), giờ ghi thật, người ghi.
3. **Đồng bộ** tự chạy khi có mạng lại, gửi lần lượt theo thứ tự ghi. Server dùng khóa idempotent nên gửi lại không tạo trùng. Lô nhận **mã chính thức** từ server (P-29); ngày nghiệp vụ lấy theo giờ ghi thật (P-30).
4. **Kiểm lại toàn bộ luật lúc đồng bộ** như khi có mạng. Không qua được thì **không bỏ, không tự sửa**: bản ghi chuyển "lỗi đồng bộ", hiện ở SC-LOT-01 / SC-DLV-01 cho người ghi xử lý (再送信 / 修正 / 破棄 có lý do). Sửa rồi gửi lại giữ giờ ghi gốc. Riêng bàn giao mà người mua đã hết hiệu lực: ghi thành **ngoại lệ** bàn giao (P-22).
   - **Bản ghi quá 24 giờ** (vd. tablet tắt qua đêm): server vẫn từ chối, câu báo nói rõ lý do (`MSG-LOT02-31`). 001 báo 005, nhập lại bằng form thường (giờ ghi = giờ nhập lại), rồi 破棄 bản ghi cũ với lý do ghi giờ ghi thật; 破棄 ghi audit cả nội dung bản ghi (người dùng duyệt 2026-11-28, quyết định C).
5. **Đổi ca:** hàng đợi gắn với người ghi; đăng xuất khi còn bản chưa đồng bộ thì cảnh báo, bản ghi không mất (P-22). "Không mất" nghĩa là: bản ghi nằm trên máy tới khi đồng bộ được hoặc bị **破棄 có lý do** (nội dung vào audit) — không có đường nào tự xóa. Điều kiện dùng: đã mở app và đăng nhập khi còn mạng.

## Phương án đã bỏ

| Phương án | Vì sao bỏ |
|---|---|
| B. Mất mạng thì ghi giấy, có mạng nhập lại | Chính là việc nhập lại mà dự án muốn bỏ; giờ ghi là giờ nhập lại, truy vết sai (proposal §5.1) |
| Offline cho cả app (PWA đầy đủ, đồng bộ hai chiều mọi bảng) | RFP không đòi; xác nhận giao dịch offline sẽ bán vượt số lượng lô khi hai máy cùng bán một lô — không điều hòa được an toàn |
| Không làm gì (chờ có mạng) | Không đáp ứng NFR-AVL-02; khung giờ sáng là cao điểm (09-04) |

## Hệ quả

**Được**
- Hiện trường không dừng khi mạng đứt ngắn; giờ ghi đúng giờ làm thật.
- Phạm vi offline nhỏ, rõ ràng → test được; các luật chính vẫn chỉ chạy trên server.

**Mất / phải lo**
- Việc mới: hàng đợi IndexedDB, API đồng bộ idempotent, cột số tạm / giờ ghi thật (data-model D2; trạng thái đồng bộ chỉ nằm trên tablet, không có cột ở server), hiển thị "chưa đồng bộ / lỗi đồng bộ" trên SC-LOT-01, SC-DLV-01.
- Đồng bộ có thể thất bại vì ngày đã khóa, mặt hàng ngừng dùng, số lượng bàn giao vượt phần còn lại (máy khác đã ghi) → cần quy trình người xử lý (001 / 004 cùng 005), ghi vào hướng dẫn vận hành. Bản ghi chỉ người ghi thấy trên đúng tablet đó (005 không thấy IndexedDB của máy) → 001 / 004 phải tự báo 005; bản ghi quá 24 giờ xử lý theo quyết định 4 (bản ghi quá 24 giờ).
- Rủi ro kỹ thuật R-006 (mức Cao): làm PoC offline ở sprint đầu, thử trên tablet thật.
- Dữ liệu tạm nằm trên tablet dùng chung: xóa sau khi đồng bộ, không lưu dữ liệu ngoài 2 tác vụ trên.

## Khi nào xem lại

Kết quả PoC (R-006); KH trả lời Q12 (thiết bị) khác giả định; KH yêu cầu thêm tác vụ offline.

## Nguồn

RFP TBL-ROLE-01 p.14, ASIS-01 p.27, NFR-AVL-02 p.50, 09-04 p.53 (Trích) · P-22, P-29, P-30 · `06_proposal/proposal-content.vi.md` §5.1 · `06_proposal/risk-list.md` R-006.
