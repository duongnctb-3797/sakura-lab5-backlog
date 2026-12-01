# Permissions Matrix — Chợ Sakura

**Khuôn:** `permissions-matrix-template.md` (rebuild-spec): Permissions Index → từng mục PERM (Type, Enforced At, Description, Routes / Screens, Permission Rules) → Summary → Cross-Reference Validation. **Mở rộng:** §0 bảng role × màn hình (toàn hệ thống) và cột "Loại · nguồn".
**Nguồn:** `02_requirements/role-list.md`, `02_requirements/screen-list.md`, prototype `src/lib/auth/screens.ts`, kiểm role trong hàm DB (migration 0007–0041).
**Chi tiết theo field / nút** của 7 màn Lô + Giao dịch: mục Conditional Rendering / Security Surface trong `screens/`.

## 0. Role và ma trận role × màn hình

| Mã | Role | Mã RFP | Nhóm |
|---|---|---|---|
| 001 | Tiếp nhận đầu vào | ROLE-INTAKE | ACT-05 |
| 002 | Thẩm định | ROLE-JUDGE | ACT-05 |
| 003 | Giao dịch | ROLE-TRADE | ACT-05 |
| 004 | Bàn giao hàng | ROLE-DELIVERY | ACT-05 |
| 005 | Đối soát | ROLE-SETTLEMENT | ACT-06 |
| 006 | Người phê duyệt | không có mã (P-01) | ACT-06 |
| 007 | Quản lý bên tham gia | không có mã (Q09 (5)) | ACT-06 |
| 008 | Quản trị quy tắc | ROLE-RULE-ADMIN | nội bộ |
| 009 | Quản trị hệ thống | ROLE-SYS-ADMIN | nội bộ |
| 010 | Quản lý chợ | không có mã (Q09 (5)) | nội bộ, chỉ xem |
| 011 | Kiểm toán nội bộ | không có mã (Q09 (5)) | nội bộ, chỉ xem |
| 012–015 | Bên ngoài ACT-01 / 02 / 03 / 04 | ACT-01…04 | bên ngoài (Q08) |

`●` mở được và **có trong `MENU`** của role (`src/lib/auth/screens.ts`) · `○` mở được (`SCREENS.roles`), **không** có trong `MENU` (mở từ link: màn chi tiết, tạo · sửa) · `◇` mở từ chuông thông báo trên header, không có trong `MENU` (GĐ7-18) · `—` trang công khai, mở trước khi đăng nhập · trống = không mở được (lớp 2 chặn). Màn ★ có screen spec chi tiết.

| Màn | 001 | 002 | 003 | 004 | 005 | 006 | 007 | 008 | 009 | 010 | 011 | 012–015 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SC-USR-01 Đăng nhập | — | — | — | — | — | — | — | — | — | — | — | — |
| SC-USR-03 Danh sách tài khoản |  |  |  |  |  |  |  |  | ● |  |  |  |
| SC-USR-04 Tạo / sửa tài khoản |  |  |  |  |  |  |  |  | ○ |  |  |  |
| SC-PTY-01 Danh sách bên tham gia |  |  |  |  |  |  | ● |  |  |  |  |  |
| SC-PTY-02 Hồ sơ bên tham gia |  |  |  |  |  |  | ○ |  |  |  |  |  |
| ★ SC-LOT-01 Danh sách lô | ● | ● | ● |  | ● |  |  |  |  |  |  |  |
| ★ SC-LOT-02 Nhập lô | ● |  |  |  |  |  |  |  |  |  |  |  |
| ★ SC-LOT-03 Chi tiết lô | ○ | ○ | ○ | ○ | ○ |  |  |  |  |  |  |  |
| SC-LOT-04 / 05 Danh sách mặt hàng, nhóm hàng |  |  |  |  |  |  |  |  | ● |  |  |  |
| SC-LOT-06 / 07 Tạo · sửa mặt hàng, nhóm hàng |  |  |  |  |  |  |  |  | ○ |  |  |  |
| ★ SC-TRD-01 Danh sách giao dịch |  |  | ● |  | ● |  |  |  |  |  |  |  |
| ★ SC-TRD-02 Giao dịch thỏa thuận |  |  | ● |  |  |  |  |  |  |  |  |  |
| ★ SC-TRD-03 Kết quả đấu giá |  |  | ● |  |  |  |  |  |  |  |  |  |
| ★ SC-TRD-04 Chi tiết giao dịch |  |  | ○ |  | ○ |  |  |  |  |  |  |  |
| SC-DLV-01 Danh sách bàn giao |  |  |  | ● |  |  |  |  |  |  |  |  |
| SC-DLV-02 Ghi bàn giao |  |  |  | ○ |  |  |  |  |  |  |  |  |
| SC-COR-01 Danh sách đính chính |  |  | ● |  | ● | ● |  |  |  |  |  |  |
| SC-COR-02 Chi tiết đính chính |  |  | ○ |  | ○ | ○ |  |  |  |  |  |  |
| SC-STL-01 Đối soát ngày |  |  |  |  | ● |  |  |  |  |  | ● |  |
| SC-STL-02 Danh sách tranh chấp |  |  |  |  | ● |  |  |  |  |  |  |  |
| SC-STL-03 Chi tiết tranh chấp |  |  |  |  | ○ |  |  |  |  |  |  |  |
| SC-INC-01 Tiền khuyến khích |  |  |  |  | ● |  |  |  |  |  | ● |  |
| SC-INC-02 Phiên bản quy tắc |  |  |  |  |  |  |  | ● |  |  |  |  |
| SC-INC-03 Nhập ngày thanh toán |  |  |  |  | ● |  |  |  |  |  |  |  |
| SC-REP-01 Báo cáo |  |  |  |  | ● |  |  |  |  | ● |  |  |
| SC-REP-02 Xuất kế toán |  |  |  |  | ● |  |  |  |  |  |  |  |
| SC-NTF-01 Thông báo | ◇ | ◇ | ◇ | ◇ | ◇ | ◇ | ◇ | ◇ | ◇ | ◇ | ◇ | ◇ |
| SC-NTF-02 Cấu hình cảnh báo |  |  |  |  |  |  |  |  | ● |  |  |  |
| SC-NTF-03 Sửa cấu hình một sự kiện |  |  |  |  |  |  |  |  | ○ |  |  |  |
| SC-AUD-01 Audit log |  |  |  |  |  |  |  |  | ● |  | ● |  |
| SC-OPS-01 / 02 Giám sát, import |  |  |  |  |  |  |  |  | ● |  |  |  |
| SC-EXT-01 Trang của tôi |  |  |  |  |  |  |  |  |  |  |  | ● |

Nguồn: `screens.ts` (`SCREENS.roles` = mở được, `MENU` = ●; prototype, khớp `screen-list.md`); SC-INC-03 theo screen-list (chưa dựng, giả định vào menu 005). Trang vào sau đăng nhập = mục đầu trong `MENU` của role (_common §2). 011 mở SC-STL-01, SC-INC-01 theo `screens.ts`, khác `role-list.md` (xem Cross-Reference Validation).

## Permissions Index

| Code | Name | Type | Enforced At |
|---|---|---|---|
| PERM001_SignedIn | Phải đăng nhập | route-guard | `src/proxy.ts` |
| PERM002_ScreenByRole | Mở màn theo role (§0) | screen-permission | `ScreenGuard` + `screens.ts` |
| PERM003_ApiByRole | Gọi API theo role | role-based | `requireApiUser` ở 56 / 59 route (trừ 3 route công khai) |
| PERM004_FunctionByRole | Hàm nghiệp vụ kiểm role lần nữa | role-based | `app_has_role` trong hàm DB, RLS |
| PERM005_LotIntake | Nhập lô | action-permission | `lot_create` |
| PERM006_LotAppraise | Ghi / sửa thẩm định | action-permission | `lot_record_appraisal` |
| PERM007_LotPublish | Chuyển lô sang 公開 | action-permission | `lot_publish` |
| PERM008_LotEdit | Sửa lô có lý do | action-permission | `lot_update` |
| PERM009_TradeEntry | Tạo / sửa nháp, xác nhận giao dịch | action-permission | `create_trade_draft`, `update_trade_draft`, `confirm_trade` |
| PERM010_BuyerQualification | Người mua theo loại ACT và hiệu lực | data-permission | `create_trade_draft`, `confirm_trade`, `app_party_is_valid` |
| PERM011_Act03LimitWarning | Cảnh báo hạn mức ACT-03 | action-permission | `confirm_trade` |
| PERM012_TradeCancel | Hủy giao dịch | action-permission | `cancel_trade` |
| PERM013_CorrectionRequest | Gửi / gửi lại đính chính | action-permission | `request_correction`, `resubmit_correction` |
| PERM014_CorrectionDecide | Duyệt đính chính, không tự duyệt | action-permission | `decide_correction` |
| PERM015_DayLock | Khóa / mở khóa ngày | action-permission | `lock_day`, `unlock_day`; mọi hàm ghi kiểm `app_day_is_locked` |
| PERM016_RuleApprove | Duyệt phiên bản quy tắc, người lập ≠ người duyệt | action-permission | `rule_approve` |
| PERM017_ExternalOwnData | Bên ngoài chỉ thấy dữ liệu của mình | resource-ownership | RLS theo `app_current_party()` |
| PERM018_DeliveryHidesMoney | 004 không thấy giá, tiền | field-permission | API bàn giao |
| PERM019_AuditReadOnly | Audit chỉ đọc, không sửa / xóa | data-permission | trigger `audit_logs_append_only` |
| PERM020_SuperAdminDevOnly | `super_admin` qua mọi kiểm tra | env-gate | `app_has_role`, `canOpen` (0015) |

---

## PERM001_SignedIn
**Type**: route-guard · **Enforced At**: `src/proxy.ts`
Chưa đăng nhập thì trang về `/login`, API trả 401. Công khai: `/login`, `/api/auth/login`, `/api/health`. Trích FR-IAM-01 p.38.

## PERM002_ScreenByRole
**Type**: screen-permission · **Enforced At**: `ScreenGuard`, `canOpen` (`src/lib/auth/screens.ts`)
Bảng §0. Menu theo role (`MENU`), đăng nhập xong vào mục đầu trong `MENU` của role (`homePathFor`; _common §2), không phải mục hiển thị đầu tiên của side menu. Chỉ là lớp giao diện — PERM003, PERM004 kiểm lại.

## PERM003_ApiByRole / PERM004_FunctionByRole
**Type**: role-based · **Enforced At**: `requireApiUser([...])` ở **56** route (59 route trừ 3 route công khai: `/api/auth/login`, `/api/auth/logout`, `/api/health`); `app_has_role(...)` ở **48 / 52** hàm nghiệp vụ; RLS mọi bảng.
4 hàm nghiệp vụ không kiểm role vì chỉ đọc / ghi dữ liệu của chính người gọi (lọc theo `auth.uid()` hoặc RLS): `log_auth_event` (ghi sự kiện đăng nhập của chính mình), `notification_mark_read`, `notification_mark_all_read` (thông báo có `recipient_id = auth.uid()`), `my_trade_items` (giao dịch của bên tham gia gắn với tài khoản, `app_current_party()`).
Bị chặn thì trả lỗi và ghi audit `result = blocked` (`app_reject`). Trích FR-IAM-01 (từ chối và có log).

## PERM005–008: Lô (FIG-011)

| Code | 001 | 002 | 003 | 004 | 005 | Điều kiện | Loại · nguồn |
|---|---|---|---|---|---|---|---|
| PERM005_LotIntake | ✓ | ✗ | ✗ | ✗ | ✗ | Ngày chưa khóa; 1–10 chứng từ; mặt hàng đang dùng hoặc その他 + tên | Trích TBL-ROLE-01 ROLE-INTAKE; Q21 |
| PERM006_LotAppraise | ✗ | ✓ | ✗ | ✗ | ✗ | Ngày nghiệp vụ của lô chưa khóa; lô đã có giao dịch 確定 / 更正 (không tính 下書き — #9) thì bắt lý do | Trích ROLE-JUDGE p.14; GĐ5 (2) |
| PERM007_LotPublish | ✗ | ✗ | ✓ | ✗ | ✗ | Lô ở 下見済; ngày nghiệp vụ của lô chưa khóa | Giả định Q13, P-11 |
| PERM008_LotEdit | ✓ | ✗ | ✗ | ✗ | ✓ | Bắt lý do; ngày chưa khóa. **Số lượng ban đầu** khóa khi lô có giao dịch 確定 / 更正 (không tính 下書き, 取消) — sửa qua đính chính. **Đơn vị** khóa khi lô có **bất kỳ** giao dịch chưa hủy, **kể cả 下書き** | Trích ROLE-INTAKE (sửa sau xác nhận phải truy vết); FT-LOT-04-01; GĐ5 (3); số lượng không tính nháp: người dùng duyệt 2026-11-28 (#9); đơn vị khóa cả khi có nháp: người dùng duyệt 2026-11-28 |

004 chỉ xem lô (số khả dụng) khi mở từ SC-DLV-02.

## PERM009_TradeEntry
**Type**: action-permission · **Enforced At**: `create_trade_draft`, `update_trade_draft`, `confirm_trade`
Chỉ 003. 003 tự xác nhận, không qua 確認待ち (Q11 (1)). Xác nhận chỉ khi: ngày chưa khóa · lô 公開 · số lượng ≤ khả dụng · PERM010.

## PERM010_BuyerQualification
**Type**: data-permission · **Enforced At**: `create_trade_draft` (chặn ACT-01), `confirm_trade` → `app_party_is_valid`

| Loại bên tham gia | Làm người mua | Điều kiện lúc xác nhận | Loại · nguồn |
|---|---|---|---|
| ACT-01 卸売業者 | ✗ | — (là bên bán của lô) | Giả định Q09 (3) |
| ACT-02 仲卸 | ✓ | **Giấy phép** còn hiệu lực: `status = active` và ngày trong `valid_from…valid_to` | Trích p.13, B.2 p.70, BR-PERM-01 |
| ACT-03 売買参加者 | ✓ | **Chấp thuận** còn hiệu lực (như trên) + PERM011 | Trích p.13, B.2 p.70, BR-PERM-01 |
| ACT-04 買出人 | ✓ | Đăng ký còn hiệu lực (RFP không nói hạn → giả định có hạn như ACT-02 / 03) | Giả định Q09 (2), (3) |

一時停止 / 失効 / 再審査 → từ chối, giữ nháp, hiện lý do (P-18). Ba loại ACT-02 / 03 / 04 giữ riêng `party_type`, không gộp (p.18, p.62).

## PERM011_Act03LimitWarning
**Type**: action-permission · **Enforced At**: `confirm_trade`
Chỉ ACT-03 có `daily_limit_jpy`. Tổng giao dịch 確定 / 更正 trong ngày + giao dịch này > hạn mức → **cảnh báo**, vẫn xác nhận (Giả định Q10).

## PERM012_TradeCancel
Chỉ 003, bắt lý do. Được khi: 下書き hoặc 確定; ngày chưa khóa; chưa bàn giao số nào. Ngày đã khóa → dùng đính chính. Trích FR-AITAI-03; Giả định Q11 (2).

## PERM013_CorrectionRequest / PERM014_CorrectionDecide
003, 005 gửi (bằng chứng luôn bắt buộc: Suy luận từ FORM-CORR-01 p.76 (bắt buộc khi ảnh hưởng quyết toán / bàn giao; đính chính luôn đổi số lượng hoặc đơn giá nên luôn ảnh hưởng quyết toán) — GĐ6-(7)); 006 duyệt / từ chối / trả lại. **Người gửi ≠ người duyệt** (P-01). Trích FR-CORR-01/02.

## PERM015_DayLock
005 khóa / mở khóa (mở bắt lý do, P-21). Ngày khóa: mọi hàm ghi trên ngày đó từ chối (BR-CLOSE-01).

## PERM016_RuleApprove
008 lập và duyệt; **người lập ≠ người duyệt**; > 4 lần / năm chỉ cảnh báo (GOV-RULE-01; Giả định Q17).

## PERM017_ExternalOwnData
**Type**: resource-ownership · 012–015 chỉ thấy dòng có `party_id` của mình (`profiles.party_id`); không thấy tên đối tác (GĐ7-17). Giả định Q08.

## PERM018_DeliveryHidesMoney
**Type**: field-permission · 004 không thấy đơn giá, thành tiền ở màn bàn giao (GĐ6-(3)).

## PERM019_AuditReadOnly
011, 009 tìm audit; không ai sửa / xóa được (trigger). Xem audit không ghi audit (GĐ7-12).

## PERM020_SuperAdminDevOnly
**Type**: env-gate · **source**: `supabase/migrations/0015_super_admin_bypass.sql`, `src/lib/auth/screens.ts` (`canOpen`, `menuFor`)
Ngoài RFP (L8): qua mọi kiểm tra role, miễn luật tách người, vẫn ghi audit. **Thiết kế: không tồn tại ở production** (data-model G7, G11).

---

## Summary
- **Total Permission Items**: 20
- **By Type**: route-guard 1 · screen-permission 1 · role-based 2 · action-permission 11 · data-permission 2 · resource-ownership 1 · field-permission 1 · env-gate 1

## Cross-Reference Validation
- [x] Mã PERM không trùng
- [x] Màn hình trong §0 khớp `screen-list.md` (35 màn)
- [x] Role khớp `role-list.md` (15 role) + `super_admin` (ngoài RFP)
- [x] Ký hiệu ● / ○ từng ô khớp `MENU` / `SCREENS.roles` của `screens.ts` (sửa sau review 2026-11-28: màn chi tiết, tạo · sửa là ○; SC-NTF-01 là ◇ chuông)
- [ ] Đối chiếu từng ô với ma trận 39 F × 15 role của `role-list.md` — làm ở phase review (phase 6). Đã thấy 2 chỗ lệch, **cần review**: (1) 011 mở **SC-STL-01** (`screens.ts`, prototype) trong khi `role-list.md` F-STL-01 chỉ ✅ 005; (2) 011 mở **SC-INC-01** trong khi F-INC-01 chỉ ✅ 005 (011 có F-AUD-03 chỉ đọc — có thể là lý do). Ma trận này giữ theo `screens.ts` (prototype); khi chốt thì sửa một trong hai nơi
