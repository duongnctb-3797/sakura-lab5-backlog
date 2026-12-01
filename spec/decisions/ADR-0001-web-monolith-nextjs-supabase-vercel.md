# ADR-0001 — Nền tảng: web app một khối Next.js + Supabase + Vercel (Tokyo)

**Trạng thái:** Chấp nhận — prototype LAB-2 đã chạy theo cách này
**Ngày:** 2026-11-28 (quyết định gốc: LAB-2, L2 / L3 / L5, 2026-11-18)
**Liên quan:** NFR-COMP-01, NFR-AVL-01, NFR-AVL-03, NFR-PERF-01/02, 04-06 p.26 · [architecture.md](../system/architecture.md) §1–§2

## Bối cảnh

- RFP không chỉ định cloud, framework hay mô hình triển khai, nhưng bên dự thầu phải chứng minh đáp ứng khung giờ vận hành, giữ quyết định của con người, xử lý quy tắc có hiệu lực theo thời gian (04-06 p.26, Trích); kiến trúc phải xử lý vòng đời lô, giao dịch, bàn giao, quyết toán rõ ràng và có audit mức nghiệp vụ (06-06 p.35, Trích).
- Người dùng làm trên trình duyệt: PC văn phòng và tablet ở hiện trường (NFR-COMP-01 p.50, Trích). Không yêu cầu app native.
- Tải nhỏ: ngày thường 350 lô / 700 giao dịch, ngày cao điểm 600 lô / 1,200 giao dịch, tối đa 60 người dùng đồng thời, 180 tài khoản (FIG-LOAD-01 p.52, Trích). Dịch vụ 02:00–10:00 JST, sẵn sàng 99.5%, RTO 4 giờ, RPO 15 phút (NFR-AVL-01, FIG-030 p.53, Trích).
- Đội dự kiến khoảng 6 người lúc đông nhất, go-live 2027-08-09 (estimate bản 2, P-34).
- Đề LAB-2 cố định stack prototype: Next.js, Vercel, Supabase (`04_prompts/lab-2-brief.md`). LAB-4 cần quyết có giữ stack này cho hệ thống thật hay không.

## Quyết định

Giữ **một web app duy nhất**: Next.js (App Router, TypeScript) chứa cả giao diện và API route, deploy lên Vercel vùng `hnd1` (Tokyo). Dữ liệu và đăng nhập dùng Supabase (Postgres + Auth + Storage), vùng Tokyo. Tablet hiện trường dùng cùng app, giao diện chuyển sang cỡ chạm (R9).

## Phương án đã bỏ

| Phương án | Vì sao bỏ |
|---|---|
| Tách frontend (SPA) và backend riêng (NestJS / Spring) | Hai codebase, hai lần deploy cho đội ~6 người; tải nhỏ, không cần scale riêng từng phần |
| Microservice theo miền (lô, giao dịch, đối soát) | Luồng lô → giao dịch → bàn giao → đối soát dùng chung transaction (trừ số lượng, khóa ngày); tách service thì phải làm giao dịch phân tán |
| App native cho tablet | RFP chỉ cần trình duyệt; app native thêm phát hành store, quản lý thiết bị, gấp đôi giao diện |
| Tự dựng server (VM / container) | Phải tự lo backup, vá lỗi, giám sát; Supabase / Vercel có sẵn |

## Hệ quả

**Được**
- Một repo, một lần deploy; mọi màn hình và API dùng chung kiểu dữ liệu TypeScript.
- Postgres có transaction và khóa dòng cho các luật số lượng, khóa ngày (ADR-0002, ADR-0004).
- Dữ liệu nằm ở Nhật (Tokyo) — hợp với APPI (P-28, Suy luận).

**Mất / phải lo**
- Phụ thuộc hai nhà cung cấp (Vercel, Supabase); đổi nhà cung cấp thì phải chuyển Auth và Storage.
- Đáp ứng RPO 15 phút cần backup liên tục (point-in-time recovery) của gói trả phí — *ngoài RFP, cần kiểm khi chọn gói*.
- Hàm serverless của Vercel có giới hạn thời gian chạy: job dài (tính tiền khuyến khích, kiểm thông báo, xuất batch) nên chạy trong DB hoặc job định kỳ, không chạy trong một request.

## Khi nào xem lại

- KH yêu cầu hạ tầng riêng (on-premise, cloud chỉ định) ở buổi họp interface hoặc rà bảo mật.
- Load test theo FIG-LOAD-01 không đạt NFR-PERF-01 / 02 (rủi ro R-008).

## Nguồn

RFP 04-06 p.26, 06-06 p.35, NFR-COMP-01 p.50, FIG-LOAD-01 p.52, FIG-030 p.53 (Trích) · LAB-2 L2, L3, L5 (`plans/261118-1626-lab2-sakura-prototype/plan.md`) · `05_build/sakura-app/vercel.json` (`regions: hnd1`).
