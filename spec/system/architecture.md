# Architecture — Hệ thống hỗ trợ nghiệp vụ chợ Sakura

**Khuôn:** `architecture-template.md` (rebuild-spec) — giữ 3 mục System Architecture / Tech Stack / Data Flow, thêm các mục 4–7 theo đề LAB-4 (điểm tích hợp, điểm phân nhánh nghiệp vụ, prototype khác thiết kế).
**Phạm vi:** toàn hệ thống (35 màn, 15 role). Tiền đề: [PREMISE.md](../PREMISE.md). Lý do từng lựa chọn: [decisions/](../decisions/).
**Loại thông tin:** Trích (RFP nói thẳng) · Suy luận · Giả định (mã Q / P). Code prototype: `05_build/sakura-app/`.

## 1. System Architecture

Một web app duy nhất (Next.js) chạy trên Vercel, dữ liệu và xác thực trên Supabase (Postgres + Auth), cùng vùng Tokyo. Không có app native: PC văn phòng và tablet hiện trường đều dùng trình duyệt (NFR-COMP-01 p.50, Trích).

```mermaid
graph TB
    subgraph Users["Người dùng (trình duyệt)"]
        PC["PC văn phòng<br/>003 · 005 · 006 · 007 · 008 · 009 · 010 · 011"]
        TAB["Tablet hiện trường ~10 inch<br/>001 · 002 · 004 (Q12)"]
        EXT["Bên tham gia ACT-01…04<br/>012 · 013 · 014 · 015 (Q08)"]
    end
    subgraph TabletLocal["Trên tablet (thiết kế, P-22)"]
        IDB["Lưu tạm IndexedDB<br/>lô + bàn giao chờ đồng bộ"]
    end
    subgraph Vercel["Vercel · vùng hnd1 Tokyo"]
        PX["proxy.ts<br/>lớp 1: bắt đăng nhập"]
        PG["Trang Next.js App Router<br/>ScreenGuard: lớp 2 theo role"]
        API["API routes /api/*<br/>requireApiUser: lớp 2 theo role"]
        CRON["Job định kỳ (thiết kế)<br/>kiểm thông báo, gửi email"]
    end
    subgraph Supabase["Supabase · Tokyo"]
        AUTH["Supabase Auth<br/>email + mật khẩu, MFA (NFR-SEC-01)"]
        DB[("Postgres<br/>hàm nghiệp vụ RPC + RLS: lớp 3<br/>audit_logs chỉ ghi thêm")]
        ST["Storage (thiết kế)<br/>chứng từ, ảnh — TBL-ATTACH-01"]
    end
    MAIL["Dịch vụ email (thiết kế)<br/>BR-NOTIFY-01"]
    ACC["Hệ thống kế toán hiện có<br/>IF-ACC-01"]

    PC --> PX
    TAB --> PX
    EXT --> PX
    TAB -.mất mạng.-> IDB
    IDB -.có mạng lại: đồng bộ.-> API
    PX --> PG
    PX --> API
    PG --> API
    API --> AUTH
    API -->|RPC| DB
    API --> ST
    CRON --> DB
    CRON --> MAIL
    API -->|CSV theo batch| ACC
```

Nét đứt = chỉ có trong thiết kế, prototype chưa làm (xem §7).

## 2. Tech Stack

| Tầng | Công nghệ | Version (prototype) | Ghi chú |
|---|---|---|---|
| Frontend | Next.js App Router, React, TypeScript | next 16.4.6 · react 19.3.0 | Giao diện tiếng Nhật (Q15); font Noto Sans JP |
| UI | Tailwind CSS, shadcn/ui (@base-ui/react), lucide-react, sonner | tailwind 4.3.3 · shadcn 4.23 | Cỡ "hiện trường" cho tablet: ô / nút ≥ 44px (R9) |
| Backend | Next.js API routes (Node runtime trên Vercel) | — | 59 route (56 kiểm role bằng `requireApiUser`, 3 công khai: login, logout, health); mỏng: kiểm role rồi gọi RPC |
| Database | Supabase Postgres | — | 27 bảng `public`, 2 view, 52 hàm nghiệp vụ (chưa tính hàm `app_*` hỗ trợ), RLS mọi bảng; migration 0001–0041 |
| Auth | Supabase Auth (@supabase/ssr cookie session) | supabase-js 2.119 · ssr 0.12 | Role ở `profiles.roles` |
| File | Supabase Storage | — | Thiết kế; prototype chỉ lưu tên file |
| Lưu tạm offline | IndexedDB trên trình duyệt tablet | — | Thiết kế (P-22); prototype không làm |
| Job định kỳ | Vercel Cron hoặc pg_cron | — | Thiết kế; prototype chạy tay bằng nút 「今すぐチェック」 (GĐ7-13) |
| Hosting | Vercel (hnd1) + Supabase (Tokyo) | — | Dữ liệu ở Nhật (Suy luận từ APPI, P-28) |

Không có cache hay hàng đợi riêng: tải baseline nhỏ (C.5 p.73), Postgres đủ (Suy luận, ADR).

## 3. Data Flow

### 3.1 Ba lớp kiểm (mọi thao tác ghi)

| Lớp | Ở đâu | Kiểm gì | Code |
|---|---|---|---|
| 1 | `proxy.ts` | Đã đăng nhập chưa; chưa thì về `/login`, API trả 401 | `src/proxy.ts` |
| 2 | Trang + API route | Role có được mở màn / gọi API không | `ScreenGuard` (`src/components/shell/screen-guard.tsx`), `requireApiUser` (`src/lib/api/require-api-user.ts`), bảng quyền `src/lib/auth/screens.ts` |
| 3 | Hàm Postgres (SECURITY DEFINER) + RLS | Role lần nữa + **mọi luật nghiệp vụ** (hiệu lực tư cách, trạng thái lô, số lượng, khóa ngày, tách người); từ chối thì ghi audit `blocked` | `app_has_role`, `app_reject`, `app_write_audit` (migration 0001, 0005) |

Giao diện chỉ ẩn nút; gõ thẳng URL hay gọi API vẫn bị lớp 2–3 chặn và ghi audit. Căn cứ: FR-IAM-01 p.38 (người dùng không hợp lệ bị từ chối và có log), BR-PERM-01 p.36 (kiểm hiệu lực lúc giao dịch) — Trích; chia 3 lớp là quyết định LAB-2 (L3), lý do ở ADR.

### 3.2 Luồng chính: giao dịch thỏa thuận (~90% số giao dịch, FIG-009 p.22)

003 lưu + xác nhận trong một request; hàm DB khóa dòng lô, kiểm ngày khóa · lô 公開 · hiệu lực người mua · số lượng, rồi trừ số khả dụng, ghi sổ và audit; bị từ chối thì giữ nháp. Chi tiết và sequence: [SC-TRD-02 detail design](../screens/SC-TRD-02-negotiated-trade/detail-design.md#3-sequence--lưu--xác-nhận).

### 3.3 Tiếp nhận lô khi mất mạng (thiết kế, P-22 · P-29 · NFR-AVL-02)

```mermaid
sequenceDiagram
    participant T as 001 trên tablet (SC-LOT-02)
    participant L as IndexedDB
    participant A as API /api/lots/sync
    participant F as Hàm DB lot_create_offline
    T->>L: mất mạng: lưu lô, cấp số tạm + UUID trên máy
    Note over T,L: SC-LOT-01 hiện lô "chưa đồng bộ"
    L->>A: có mạng: gửi lần lượt, kèm UUID, số tạm, giờ ghi thật
    A->>F: lot_create_offline (idempotent theo id = UUID)
    F-->>A: mã lô chính thức
    A-->>L: xóa bản tạm, lỗi thì đánh dấu "lỗi đồng bộ"
```

Chi tiết (định dạng số tạm, API đồng bộ, xử lý lỗi đồng bộ): [SC-LOT-02 detail design](../screens/SC-LOT-02-lot-intake/detail-design.md), [SC-LOT-01](../screens/SC-LOT-01-lot-list/detail-design.md).

### 3.4 Chốt ngày và xuất kế toán (IF-ACC-01)

005 lập bảng đối soát (SC-STL-01) → khóa ngày (BR-CLOSE-01) → xuất CSV batch (SC-REP-02, `ACCyymmdd-nnnn`) → hệ thống kế toán nhận. Sửa sau khóa chỉ bằng đính chính được duyệt, ghi chênh lệch, không sửa thẳng (B.4 p.70). Khóa lại sau khi xuất thì batch đánh dấu 「要再出力」 (P-21).

## 4. Điểm tích hợp

| Mã | Đối tác | Chiều / cách | Trạng thái | Nguồn |
|---|---|---|---|---|
| IF-ACC-01 | Hệ thống kế toán hiện có | Một chiều; CSV theo batch hằng ngày sau khóa; trường tối thiểu: ngày nghiệp vụ, bên tham gia, tổng tiền, thuế, trạng thái, batch code | Prototype: tạo + tải CSV; chuyển file: mock. Cách truyền / xác thực chốt ở buổi họp interface | Trích p.48, p.75; Giả định Q03 |
| Email | Dịch vụ gửi mail | Gửi thông báo; thử lại tối đa 3 lần; Critical trong 5 phút | Prototype: chỉ in-app | Trích BR-NOTIFY-01, FR-NOTIFY-02; Q14 |
| Storage | Supabase Storage | Lưu chứng từ lô và bằng chứng đính chính 7 năm, ảnh bàn giao / tranh chấp 3 năm rồi lưu trữ lạnh (data-model D1); trình duyệt upload thẳng qua link ngắn hạn do API chung cấp (quy định file: `screens/_common.md` §7) | Prototype: chỉ lưu tên file | 3 năm + lưu trữ lạnh: Trích TBL-ATTACH-01 p.48; 7 năm cho chứng từ lô, bằng chứng đính chính: Giả định Q23 (p.48 mâu thuẫn B.7 p.70); giới hạn file: Giả định |
| Import chuyển đổi | File CSV từ bảng tính hiện có | Một lần trước go-live; kiểm trùng khóa trước khi nạp | Prototype: import bên tham gia, tất cả hoặc không | Trích 08-05 p.48; Q04, Q05 |

Không có liên kết với hệ thống đấu giá, thanh toán hay ngân hàng: hệ thống tính và ghi nhận, không chuyển tiền (SCOPE-OUT-05); điều hành phiên đấu giá nằm ngoài hệ thống (P-10).

## 5. Điểm phân nhánh nghiệp vụ (không phải luồng tuyến tính)

| Nhánh | Luật | Kiểm ở | Nguồn |
|---|---|---|---|
| Loại người mua | ACT-02 仲卸 (giấy phép), ACT-03 売買参加者 (chấp thuận), ACT-04 買出人 (đăng ký) mua được; ACT-01 không; **ba loại không gộp** | `create_trade_draft` chặn ACT-01; `parties.party_type` | Trích p.13, p.18, p.62; Giả định Q09 (3) |
| Hiệu lực tư cách | Chỉ `有効` và trong khoảng ngày mới giao dịch được; 一時停止 / 失効 / 再審査 bị từ chối | `app_party_is_valid` trong `confirm_trade` | Trích BR-PERM-01, FIG-010 p.37, B.2 p.70; P-18 |
| Hạn mức ACT-03 | Vượt hạn mức ngày: cảnh báo, không chặn; chỉ ACT-03 có hạn mức | `confirm_trade`; CHECK `daily_limit_jpy` chỉ cho approved_trader | Trích p.13; Giả định Q10 |
| Thỏa thuận / đấu giá | Cùng bảng `trades`, `kind` khác; đấu giá chỉ ghi kết quả cuối + thời điểm | `trades.kind`, `auction_at` | Trích B.3 p.70; P-10 |
| Trạng thái lô | Chỉ lô 公開 mới xác nhận giao dịch; 下見済 tự động khi thẩm định đầu | `lot_publish`, `confirm_trade` | Trích FIG-011; Giả định Q13 |
| Ngày đã khóa | Không sửa / hủy trực tiếp; chỉ đính chính có duyệt | `app_day_is_locked` ở mọi hàm ghi | Trích BR-CLOSE-01, B.4 |
| Tách người | Đính chính: người gửi ≠ người duyệt; quy tắc: người lập ≠ người duyệt; > 4 lần / năm cảnh báo | Hàm `decide_correction`, `rule_approve` (thiết kế: thêm CHECK ở DB, data-model G11) | Trích GOV-RULE-01, TBL-RATE-01; P-01; Q17 |
| Quy tắc của chợ | Tiền khuyến khích hệ số 110/100, làm tròn xuống, không ân hạn; áp phiên bản quy tắc có hiệu lực | `rule_versions`, `incentive_run` | Trích BR-INC-01, B.5–B.6 p.70; Q01, Q02 |

## 6. Phi chức năng chính

| Mã | Yêu cầu | Cách đáp ứng |
|---|---|---|
| NFR-COMP-01 | Trình duyệt + tablet hiện trường | Responsive; cỡ hiện trường cho SC-LOT-*, SC-DLV-*, SC-EXT-01 |
| NFR-AVL-02 | Làm tiếp khi mất mạng ngắn | §3.3 (thiết kế) |
| NFR-SEC-01 | MFA cho quản trị và role phê duyệt | Supabase Auth MFA cho 006, 008, 009 (thiết kế; prototype mock) |
| NFR-SEC-03 | Timeout phiên, khóa tạm khi sai nhiều lần, log bất thường | Cấu hình theo role (P-26); ghi `audit_logs` sự kiện đăng nhập (migration 0013); khóa tạm: prototype mock |
| NFR-SEC-04 | TLS, secret và backup tách khỏi source | HTTPS mặc định của Vercel / Supabase; key trong biến môi trường, `.env.local` không commit |
| NFR-PERF-01 | Tìm kiếm p95 ≤ 2 giây | Index theo ngày nghiệp vụ, trạng thái, bên tham gia; danh sách giới hạn dòng |
| P-27 | Audit log 7 năm, tra online | `audit_logs` chỉ ghi thêm (trigger chặn sửa / xóa) |

## 7. Prototype khác thiết kế

| # | Thiết kế | Prototype LAB-2 | Ảnh hưởng LAB-5 |
|---|---|---|---|
| A1 | Lưu tạm offline + đồng bộ (§3.3) | Không làm (mock) | Task mới: IndexedDB, API sync, trạng thái đồng bộ |
| A2 | Storage cho file, thời hạn lưu theo loại | Chỉ lưu tên file | Task mới: upload, xem / tải, lưu trữ lạnh 3 năm |
| A3 | Job định kỳ cho thông báo, gửi email, retry 3 lần | Nút chạy tay, chỉ in-app | Task mới: cron, email, retry |
| A4 | MFA, khóa đăng nhập tạm | Mock | Cấu hình Supabase Auth + màn MFA |
| A5 | Chuyển file CSV sang kế toán | Chỉ tải về | Chờ buổi họp interface (Q03) |
| A6 | Không có role `super_admin` ở môi trường vận hành | Có `super_admin` (L8) để test | Tắt / bỏ ở cấu hình production |
