# 03_spec — Bộ thiết kế LAB-4 (Product A · Chợ Sakura)

Bộ thiết kế chi tiết cho hệ thống hỗ trợ nghiệp vụ chợ bán buôn thủy sản Sakura, phát triển từ prototype LAB-2 (`05_build/sakura-app`, https://sakura-app-gold.vercel.app). Đầu vào trực tiếp để break task ở LAB-5.

> Trạng thái: hoàn thành 2026-11-28 sau review độc lập (0 critical; 17 warning, 9 suggestion đã xử lý — `plans/reports/reviewer-261128-2000-lab4-spec-review.md`). Câu tiếng Nhật mới (đánh dấu "Thiết kế" trong `screens/_messages.md`) cần người đọc tiếng Nhật soát.

## Đọc theo thứ tự

1. [PREMISE.md](PREMISE.md): quyết định và giả định đặt thêm sau LAB-1, phạm vi của bộ thiết kế.
2. `system/`: kiến trúc, mô hình dữ liệu, ma trận quyền (toàn hệ thống, 35 màn).
3. `decisions/`: ADR, lý do đứng sau kiến trúc và mô hình dữ liệu.
4. `screens/`: quy ước chung [`_common.md`](screens/_common.md), danh sách message [`_messages.md`](screens/_messages.md), rồi 7 màn cụm Lô + Giao dịch (bảng dưới). Mỗi màn một thư mục: `screen-spec.md` (hình đánh số, bảng item, event, trạng thái) → `detail-design.md` (API, xử lý server, sequence, prototype khác thiết kế) → `assets/` (wireframe HTML + PNG).
5. [AI-report.md](AI-report.md): cách dùng AI và review output AI.

## Chuẩn spec dùng làm khuôn

Công ty yêu cầu theo "bộ spec-standard". Repo và bộ công cụ AI không có bộ nào mang tên này, nên dùng **bộ template của skill `tkm:rebuild-spec`** (Takumi Agent Kit của Sun*, `~/.claude/skills/rebuild-spec/templates/`) làm chuẩn — **Giả định**, người dùng chốt 2026-11-28. Có bộ chuẩn thật thì đổi khuôn theo bộ đó.

## Cấu trúc và nguồn gốc từng file

Nhãn: **Kế thừa** = file theo đúng template của chuẩn · **Kế thừa + mở rộng** = theo template, thêm mục ghi rõ bên dưới · **Mới** = template không có, tạo theo yêu cầu đề LAB-4.

| Đường dẫn | Nội dung | Nguồn gốc | Template | Trạng thái |
|---|---|---|---|---|
| `README.md` | File này | Mới (đề yêu cầu) | — | Xong |
| `PREMISE.md` | Tiền đề sau LAB-1 | Mới (đề yêu cầu) | — | Duyệt (2026-11-28) |
| `AI-report.md` | Báo cáo dùng AI: công cụ, cách giao việc, các điểm người review, lỗi AI và cách xử lý, tự đánh giá | Mới (đề yêu cầu) | — | Xong (giờ thật: người làm điền) |
| `system/architecture.md` | Thành phần, luồng dữ liệu chính, điểm tích hợp, điểm phân nhánh nghiệp vụ | Kế thừa + mở rộng: §4–§7 (tích hợp, phân nhánh, phi chức năng, prototype khác thiết kế) | `architecture-template.md` | Xong |
| `system/data-model.md` | ERD (Mermaid) đối chiếu migration LAB-2 | Kế thừa + mở rộng: §5 "Thiết kế bổ sung", §6 "Prototype khác thiết kế" | `data-model-template.md` | Xong |
| `system/permissions-matrix.md` | Role × màn / hành động, phân nhánh ACT-02 / 03 / 04 | Kế thừa + mở rộng: §0 bảng role × màn hình | `permissions-matrix-template.md` | Xong |
| `decisions/ADR-0001…0008-*.md` | 8 quyết định kiến trúc / mô hình dữ liệu: trạng thái, bối cảnh, lựa chọn, phương án đã bỏ, hệ quả, khi nào xem lại, nguồn | Mới (đề yêu cầu); khuôn theo ADR của chính skill rebuild-spec (`rebuild-spec/docs/decisions/`) | — | Xong |
| `screens/_common.md` | Quy ước chung mọi màn: kiểm quyền, bố cục, danh sách, form (bắt buộc, giới hạn, 2 cột giá trị), thao tác ghi, hiển thị lỗi 5 loại, file đính kèm, wireframe | Mới; một phần chuyển từ `ui/README.md` (LAB-2, đã xóa 2026-11-28 — xem git history) | — | Xong |
| `screens/_messages.md` | Danh sách message: common `MSG-C-…` + theo màn `MSG-{màn}-…` (171 mã); spec chỉ trỏ mã | Mới (người dùng yêu cầu) | — | Xong |
| `screens/SC-*/screen-spec.md` | Thông tin màn, hình đánh số, bảng item 9 cột, event, trạng thái màn | Rút gọn từ `screen-spec-template.md`: giữ ý Data Inventory, Validation, UI States, Conditional Rendering; bỏ các mục dịch ngược code (Source Walkthrough, Call Hierarchy…) | `screen-spec-template.md` | Xong 7 màn |
| `screens/SC-*/detail-design.md` | API, xử lý server theo thứ tự, dữ liệu đọc / ghi, sequence, prototype khác thiết kế | Lấy ý từ `api-contracts-template.md` (request, response, lỗi) | `api-contracts-template.md` | Xong 7 màn |
| `screens/SC-*/assets/wireframe.html` + `wireframe.png` | Wireframe chi tiết grayscale, chấm số = cột No của bảng item; PNG nhúng vào §2 của screen spec | Mới (đề yêu cầu "wireframe chi tiết"; template chỉ có Layout Sketch ASCII theo vùng) | — | Xong 7 màn |
| `screens/_wireframe.css` | Kiểu chung cho mọi wireframe | Mới | — | Xong |

## 7 màn có spec chi tiết

| Màn | Tên | Loại | Thư mục |
|---|---|---|---|
| SC-LOT-01 | ロット一覧 · Danh sách lô | Danh sách, hiện trường | [SC-LOT-01-lot-list](screens/SC-LOT-01-lot-list/screen-spec.md) |
| SC-LOT-02 | ロット受付登録 · Nhập lô | Form, hiện trường, làm được khi mất mạng | [SC-LOT-02-lot-intake](screens/SC-LOT-02-lot-intake/screen-spec.md) |
| SC-LOT-03 | ロット詳細 · Chi tiết lô (gồm thẩm định) | Màn ghép theo vùng / role | [SC-LOT-03-lot-detail](screens/SC-LOT-03-lot-detail/screen-spec.md) |
| SC-TRD-01 | 取引一覧 · Danh sách giao dịch | Danh sách | [SC-TRD-01-trade-list](screens/SC-TRD-01-trade-list/screen-spec.md) |
| SC-TRD-02 | 相対取引登録 · Giao dịch thỏa thuận (~90%) | Form — **màn mẫu** | [SC-TRD-02-negotiated-trade](screens/SC-TRD-02-negotiated-trade/screen-spec.md) |
| SC-TRD-03 | せり結果登録 · Kết quả đấu giá (~10%) | Form, dùng chung API với SC-TRD-02 | [SC-TRD-03-auction-result](screens/SC-TRD-03-auction-result/screen-spec.md) |
| SC-TRD-04 | 取引詳細 · Chi tiết giao dịch | Màn ghép theo vùng / trạng thái | [SC-TRD-04-trade-detail](screens/SC-TRD-04-trade-detail/screen-spec.md) |

28 màn còn lại chỉ có ở architecture, ma trận quyền, ERD.

## Công cụ kiểm tra / dựng hình

- `python 04_prompts/artifact-generators/check-screen-specs.py`: soát mọi màn (đủ mục, bảng item 9 cột, số chấm trên hình ↔ bảng item, mã message trùng / thiếu, link, wireframe không có tiếng Việt).
- `python 04_prompts/artifact-generators/render-wireframes-png.py [SC-…]`: chụp `assets/wireframe.html` → `wireframe.png` (Chrome headless).

## Danh sách ADR

| ADR | Quyết định | Trạng thái |
|---|---|---|
| [0001](decisions/ADR-0001-web-monolith-nextjs-supabase-vercel.md) | Web app một khối Next.js + Supabase + Vercel (Tokyo) | Chấp nhận |
| [0002](decisions/ADR-0002-business-rules-in-postgres-functions.md) | Kiểm 3 lớp, luật chính trong hàm Postgres; `super_admin` chỉ ở môi trường dev | Chấp nhận |
| [0003](decisions/ADR-0003-party-model-single-table-by-act-type.md) | Bên tham gia: một bảng, phân loại ACT-01…04 (giấy phép / chấp thuận / đăng ký), kiểm hiệu lực lúc giao dịch | Chấp nhận |
| [0004](decisions/ADR-0004-lot-quantity-ledger-and-correction-deltas.md) | Sổ số lượng lô; giao dịch không ghi đè, đính chính sinh chênh lệch | Chấp nhận |
| [0005](decisions/ADR-0005-negotiated-and-auction-in-one-trade-table.md) | Thỏa thuận ~90% và đấu giá ~10% chung một bảng; đấu giá chỉ ghi kết quả cuối; 003 tự xác nhận | Chấp nhận |
| [0006](decisions/ADR-0006-offline-intake-and-delivery-on-tablet.md) | Mất mạng: lưu tạm trên tablet cho 2 tác vụ, đồng bộ idempotent | Đề xuất (prototype chưa làm) |
| [0007](decisions/ADR-0007-versioned-market-rules-and-rates.md) | Quy tắc / biểu phí của chợ có phiên bản, ngày hiệu lực, người lập ≠ người duyệt | Chấp nhận |
| [0008](decisions/ADR-0008-append-only-audit-and-entity-histories.md) | Audit chỉ ghi thêm + bảng lịch sử riêng theo đối tượng | Chấp nhận |

## Quy ước

- Dẫn nguồn: `p.N` + mã RFP (FR-, BR-, NFR-, ACT-, ROLE-, FIG-…), hoặc `file:line` của prototype, hoặc mã Q / P / GĐ (xem PREMISE).
- Loại thông tin: **Trích** (RFP nói thẳng) · **Suy luận** (rút ra từ RFP) · **Giả định** (RFP không nói, team chốt, có mã).
- Mã màn hình `SC-…`, function `F-…`, feature `FT-…` theo `02_requirements/`.
