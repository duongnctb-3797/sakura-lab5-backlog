# Data Model — Chợ Sakura

**Khuôn:** `data-model-template.md` (rebuild-spec): ERD → Entities (thuộc tính, quan hệ, discriminator) → Validation Rules → Summary. **Mở rộng:** §5 "Thiết kế bổ sung" và §6 "Prototype khác thiết kế" (đề LAB-4: đối chiếu bảng thật LAB-2).
**Nguồn:** migration `05_build/sakura-app/supabase/migrations/0001–0041` (đọc ngày 2026-11-28), RFP 08-01…08-05 p.46–48, Phụ lục B p.70.
**Số liệu:** 27 bảng trong schema `public` + 1 bảng meta (`app_meta.schema_migrations`), 2 view. `auth.users` là bảng của Supabase Auth.

## 1. Entity Relationship Diagram

### 1.1 Lô, giao dịch, bàn giao, đính chính (luồng chính)

```mermaid
erDiagram
    parties ||--o{ party_status_history : "đổi trạng thái"
    parties ||--o{ profiles : "tài khoản bên ngoài (Q08)"
    parties ||--o{ lots : "ACT-01 bán"
    parties ||--o{ trades : "người mua ACT-02/03/04"
    item_categories ||--o{ items : "nhóm hàng (荷目, Q22)"
    items |o--o{ lots : "mặt hàng (null = その他)"
    lots ||--o{ lot_documents : "受入証憑"
    lots ||--o{ appraisals : "目視評価"
    lots ||--o{ lot_qty_ledger : "sổ số lượng"
    lots ||--o{ trades : "bán cho nhiều người mua (Q07)"
    trades ||--o{ deliveries : "bàn giao từng phần"
    trades ||--o{ corrections : "đính chính"
    trades ||--o{ trade_adjustments : "chênh lệch đã duyệt"
    corrections ||--o{ trade_adjustments : "sinh"
    corrections ||--o{ correction_events : "lịch sử"
    trades |o--o{ lot_qty_ledger : "trade / cancel"
    corrections |o--o{ lot_qty_ledger : "correction"

    parties {
        uuid id PK
        text code UK
        party_type party_type "ACT-01..04"
        party_status status "FIG-010"
        date valid_from
        date valid_to
        bigint daily_limit_jpy "chỉ ACT-03"
    }
    lots {
        uuid id PK
        text lot_code UK
        date business_date
        int item_id FK
        text other_item_name
        uuid wholesaler_party_id FK
        text shipper_name "không bắt buộc"
        numeric initial_qty
        numeric available_qty ">= 0"
        lot_status status "FIG-011"
    }
    trades {
        uuid id PK
        text trade_code UK
        trade_kind kind "相対 / せり"
        uuid lot_id FK
        uuid buyer_party_id FK
        numeric qty
        int unit_price_jpy
        bigint amount_jpy "floor(qty x giá)"
        date business_date
        trade_status status "FIG-012"
        numeric delivered_qty
        timestamptz auction_at "chỉ せり"
    }
    deliveries {
        bigint id PK
        uuid trade_id FK
        int seq
        numeric qty
        delivery_exception exception_type
        text reason
    }
    corrections {
        uuid id PK
        uuid trade_id FK
        jsonb before_values
        jsonb proposed_values
        correction_status status
        uuid requested_by
        uuid decided_by "khác requested_by"
    }
```

### 1.2 Đối soát, quy tắc, thông báo, vận hành, audit

```mermaid
erDiagram
    day_locks ||..o{ trades : "khóa theo business_date"
    disputes }o--o| trades : "liên quan"
    disputes }o--o| parties : "liên quan"
    disputes ||--o{ dispute_events : "lịch sử"
    rule_versions ||--o{ incentive_runs : "phiên bản áp dụng"
    incentive_runs ||--o{ incentive_results : "theo bên tham gia"
    parties ||--o{ incentive_results : "nhận"
    notification_settings ||..o{ notifications : "event_code"

    day_locks {
        date business_date PK
        boolean locked
        text unlock_reason
    }
    rule_versions {
        uuid id PK
        text rule_code
        int version
        jsonb params
        date effective_from
        text status "draft / approved / retired"
        uuid maker_id
        uuid checker_id "khác maker_id"
    }
    export_batches {
        uuid id PK
        text batch_code UK
        date business_date
        text kind "accounting / report"
        timestamptz day_locked_at
    }
    audit_logs {
        bigint id PK
        timestamptz at
        text action
        text entity
        text result "ok / blocked"
        jsonb before_values
        jsonb after_values
    }
```

`profiles`, các cột `*_by` (người tạo / xác nhận / duyệt) đều trỏ `auth.users`; không vẽ để sơ đồ đỡ rối. `app_counters`, `import_jobs`, `app_events` không có quan hệ khóa ngoại.

## 2. Entities

Kiểu: `uuid`, `text`, `date`, `timestamptz`, `numeric(12,2)` (số lượng), `integer` / `bigint` (yên). Mọi bảng có RLS (migration 0006).

### D-PARTY — bên tham gia, tài khoản (RFP 08-01 p.46)

**parties** — hồ sơ bên tham gia ACT-01…04. Một bảng, phân biệt bằng `party_type` (lý do: ADR).

| Attribute | Type | Constraints | Description |
|---|---|---|---|
| id | uuid | PK | |
| code | text | NOT NULL, UNIQUE | Mã bên tham gia (08-05: bắt buộc) |
| name | text | NOT NULL | |
| party_type | party_type | NOT NULL | Loại ACT |
| status | party_status | NOT NULL, default active | Trạng thái tư cách |
| valid_from, valid_to | date | NOT NULL, `valid_to >= valid_from` | Kỳ hiệu lực (B.2 p.70) |
| daily_limit_jpy | bigint | > 0, **chỉ** khi `party_type = approved_trader` | Hạn mức ngày ACT-03 (Q10) |
| created_at, updated_at | timestamptz | NOT NULL | |

| Field | DISC | Values | Description |
|---|---|---|---|
| party_type | DISC-001 | wholesaler · intermediary · approved_trader · market_buyer | ACT-01 卸売業者 (đăng ký với chợ) · ACT-02 仲卸 (**giấy phép**) · ACT-03 売買参加者 (**chấp thuận**) · ACT-04 買出人 (đăng ký tại điểm giao dịch) — p.13; không gộp (p.18, p.62) |
| status | DISC-002 | active · suspended · expired · under_review | 有効 · 一時停止 · 失効 · 再審査 (FIG-010 p.37) |

**party_status_history** — mỗi lần đổi trạng thái tư cách: `party_id` FK, `from_status`, `to_status`, `reason`, `changed_by`, `changed_at`.

**profiles** — tài khoản ứng dụng gắn `auth.users`: `user_id` PK/FK, `display_name`, `roles app_role[]`, `party_id` FK (chỉ tài khoản bên ngoài 012–015), `is_active`. DISC-003 `app_role`: 15 role theo `02_requirements/role-list.md` + `super_admin` (chỉ môi trường phát triển, L8).

### D-LOT — lô (08-01: mã lô, thuộc tính hàng, kết quả đánh giá, chứng từ tiếp nhận)

**item_categories** — nhóm hàng (荷目, Q22): `id` PK, `name` UNIQUE, `sort_order`, `is_active`.
**items** — mặt hàng: `id` PK, `category_id` FK, `code` UNIQUE, `name`, `unit` (`kg` / `case`, Q07), `is_active` (ngừng dùng, không xóa).

**lots**

| Attribute | Type | Constraints | Description |
|---|---|---|---|
| id | uuid | PK | |
| lot_code | text | NOT NULL, UNIQUE | Cấp ngay khi tiếp nhận (P-29), dạng `L{yymmdd}-{nnnn}` qua `app_counters` |
| business_date | date | NOT NULL, default ngày JST | P-30 |
| item_id | int | FK items, null được | Null khi chọn その他 |
| other_item_name | text | | Tên mặt hàng khi chọn その他 (Q16); CHECK: `item_id` hoặc `other_item_name` phải có |
| wholesaler_party_id | uuid | FK parties, NOT NULL | Đơn vị bán buôn ACT-01 |
| shipper_name | text | null được (từ 0024) | Chủ hàng / tàu, chỉ là thông tin (P-19, Q22) |
| initial_qty | numeric | > 0 | Số lượng ban đầu |
| unit | text | `kg` / `case` | Lấy theo mặt hàng |
| available_qty | numeric | `0 <= available_qty <= initial_qty` | BR-LOT-02: không âm |
| status | lot_status | NOT NULL | |
| received_by, received_at, updated_at | | | |

| Field | DISC | Values | Description |
|---|---|---|---|
| status | DISC-004 | received · previewed · public · confirmed · delivered | 受付 · 下見済 · 公開 · 確定 · 引渡し完了 (FIG-011 p.37; Q13) |

**lot_documents** — chứng từ tiếp nhận: `lot_id` FK, `file_name`, `uploaded_by`, `uploaded_at` (prototype: chỉ tên file).
**appraisals** — kết quả thẩm định, mỗi lần ghi một dòng: `lot_id` FK, `grade` (特上 / 上 / 中 / 並, hàm `app_appraisal_grades`), `note`, `recorded_by`, `recorded_at` (FR-LOT-02; Q19).
**lot_qty_ledger** — sổ thay đổi số khả dụng: `lot_id` FK, `delta`, `reason` (DISC-005: intake · trade · cancel · correction · lot_edit), `trade_id` FK, `correction_id` FK, `created_by`, `created_at` (BR-LOT-02).
**app_counters** — số chạy theo ngày cho mã lô / giao dịch / batch: PK (`prefix`, `business_date`), `last_value`.

### D-TRADE — giao dịch

**trades**

| Attribute | Type | Constraints | Description |
|---|---|---|---|
| id | uuid | PK | |
| trade_code | text | NOT NULL, UNIQUE | Mã giao dịch (08-05: bắt buộc) |
| kind | trade_kind | NOT NULL | |
| lot_id | uuid | FK lots | |
| buyer_party_id | uuid | FK parties | ACT-02/03/04; ACT-01 bị chặn ở hàm `create_trade_draft` |
| qty | numeric | > 0 | |
| unit_price_jpy | integer | >= 0 | |
| amount_jpy | bigint | generated: `floor(qty × unit_price_jpy)` | Làm tròn: tài liệu không nói → làm tròn xuống như BR-INC-01 (Suy luận) |
| business_date | date | NOT NULL | Ngày bán (P-30) |
| status | trade_status | NOT NULL | |
| delivered_qty | numeric | >= 0 | Lũy kế đã bàn giao |
| auction_at | timestamptz | chỉ khi `kind = auction` | Thời điểm chốt đấu giá |
| created_by/at, confirmed_by/at, cancelled_by/at, cancel_reason | | `cancel_reason` bắt buộc khi `cancelled` | Bằng chứng xác nhận (D-TRADE) |

| Field | DISC | Values | Description |
|---|---|---|---|
| kind | DISC-006 | negotiated · auction | 相対取引 ~90% · せり ~10% (C.5 p.73) |
| status | DISC-007 | draft · pending · confirmed · cancelled · correcting | 下書き · 確認待ち (không dùng, Q11 (1)) · 確定 · 取消 · 更正 — nhãn hiển thị theo FIG-012 p.39 (Trích). Prototype hiện 確定待ち / 訂正中 (G12). 訂正申請 là tên của yêu cầu đính chính (FR-CORR, bảng `corrections`), không phải trạng thái giao dịch |

**trade_adjustments** — chênh lệch từ đính chính đã duyệt, không ghi đè giao dịch: `trade_id` FK, `correction_id` FK, `delta_qty`, `delta_amount_jpy`, `new_unit_price_jpy`, `approved_while_locked` (締め後訂正).
**View `trade_effective`** — giao dịch + tổng chênh lệch = giá trị hiệu lực (dùng cho đối soát, báo cáo). **View `trade_delivery_status`** — còn lại, số lần giao, trạng thái bàn giao (waiting · in_progress · exception · complete; GĐ6-(2)).

### D-DELIVERY — bàn giao

**deliveries** — mỗi lần bàn giao một dòng: `trade_id` FK, `seq` (UNIQUE theo giao dịch), `qty >= 0`, `exception_type` (DISC-008: shortage · excess · returned · partial_cancel = 不足 · 過剰 · 返品 · 一部取消, P-31), `reason` (bắt buộc khi có ngoại lệ), `photo_name`, `business_date`, `recorded_by/at`.

### D-SETTLE — đối soát, khóa kỳ, tranh chấp, xuất dữ liệu

**corrections** — yêu cầu đính chính: `trade_id` FK, `reason`, `evidence_name`, `before_values` / `proposed_values` (jsonb {qty, unit_price_jpy}; 08-05: giữ trước / sau), `status` (DISC-009: pending · returned · approved · rejected = 承認待ち · 差戻し · 承認済 · 却下), `requested_by/at`, `decided_by/at` (≠ người gửi, kiểm trong hàm `decide_correction`, P-01), `decision_message`.
**correction_events** — lịch sử: `correction_id` FK, `action` (request · return · resubmit · approve · reject), `actor_id`, `at`, `message`, `values_after`.
**day_locks** — PK `business_date`, `locked`, `locked_by/at`, `unlocked_by/at`, `unlock_reason` (bắt buộc khi mở lại, P-21).
**disputes** — `business_date`, `trade_id` FK?, `party_id` FK?, `cause`, `assignee_id`, `due_date`, `status` (open · resolved = 対応中 · 解決済), `resolution` (bắt buộc khi resolved), `photo_name`; **dispute_events** lịch sử trước / sau.
**export_batches** — `batch_code` UNIQUE, `business_date`, `kind` (accounting · report), `report_code`, `row_count`, `total_amount_jpy`, `file_name`, `day_locked_at` (phát hiện khóa lại sau khi xuất), `created_by/at` (08-05: thời điểm, ngày, người chạy, batch code).

### D-INCENTIVE — quy tắc, tiền khuyến khích

**rule_versions** — `rule_code` (prototype chỉ có `INCENTIVE`), `version` (UNIQUE theo rule), `params` jsonb, `effective_from`, `status` (draft · approved · retired), `maker_id`, `checker_id` (≠ maker, kiểm trong hàm `rule_approve`), `note`, `retired_at/by`, `retire_reason`; UNIQUE một bản approved cho mỗi ngày hiệu lực (0040).
**incentive_runs** — `period_from/to` (không chồng kỳ, 0040), `rule_version_id` FK, `run_by/at`.
**incentive_results** — `run_id` FK, `party_id` FK, `base_amount_jpy`, `incentive_amount_jpy` (110/100, làm tròn xuống, BR-INC-01), `paid_on_time`, `note`.

### D-AUDIT, thông báo, vận hành

**audit_logs** — chỉ ghi thêm (trigger chặn UPDATE / DELETE): `at`, `actor_id`, `actor_roles`, `action`, `entity`, `entity_id`, `business_date`, `party_id`, `result` (ok · blocked), `reason`, `before_values`, `after_values` (B.7 p.70).
**notification_settings** — PK `event_code` (5 sự kiện, Q14), `recipient_roles`, `threshold`, `enabled`, `is_critical`, `send_timing`.
**notifications** — `recipient_id`, `event_code`, `title`, `body`, `link`, `is_read`, `dedupe_key`.
**import_jobs** — `kind`, `file_name`, `status`, `total_rows`, `ok_rows`, `errors`. **app_events** — `level` (info · warning · critical), `source`, `message`.

## 3. Validation Rules (ở DB)

| Bảng | Luật | Ràng buộc | Nguồn |
|---|---|---|---|
| lots | Số khả dụng không âm, không vượt ban đầu | CHECK + khóa dòng khi trừ | BR-LOT-02 |
| lots | Có mặt hàng hoặc tên その他 | CHECK | Q16 |
| parties | Hạn mức chỉ cho ACT-03 | CHECK | p.13, Q10 |
| trades | Hủy phải có lý do; `auction_at` chỉ cho đấu giá | CHECK | FR-AITAI-03, B.3 |
| trades | Người mua còn hiệu lực lúc xác nhận; ACT-01 không mua | hàm `confirm_trade`, `create_trade_draft` | BR-PERM-01, Q09 |
| corrections | Không tự duyệt | hàm `decide_correction` (CHECK ở 0004 bị bỏ ở 0015, xem G11) | P-01 |
| rule_versions | Người lập ≠ người duyệt; một bản duyệt / ngày hiệu lực | hàm `rule_approve` (CHECK bị bỏ ở 0015, G11) + UNIQUE | GOV-RULE-01 |
| deliveries | Ngoại lệ phải có lý do | CHECK | P-31 |
| mọi bảng nghiệp vụ | Không ghi vào ngày đã khóa | `app_day_is_locked` trong hàm ghi | BR-CLOSE-01 |
| audit_logs | Không sửa, không xóa | trigger | B.7 p.70 |

## 4. Summary (prototype)

27 bảng `public` + 2 view; 23 khóa ngoại giữa các bảng `public` (20 khai báo trong `create table` + 3 `alter table … foreign key`), thêm 27 cột trỏ `auth.users` (người tạo / xác nhận / duyệt). Ba cụm ghi lịch sử riêng (party_status_history, correction_events, dispute_events) + sổ số lượng + audit chung.

## 5. Thiết kế bổ sung (chưa có ở prototype)

| # | Bảng / cột thêm | Lý do | Nguồn |
|---|---|---|---|
| D1 | `attachments` (id, owner_type, owner_id, storage_path, **file_name** (≤ 200), **mime**, **size**, sha256, **uploaded_by** → auth.users, **uploaded_at**, retention_class `7y` / `3y`, archived_at) thay cho các cột `*_name`. `owner_type` (chọn theo nơi tải, không do người dùng chọn): `lot_document` (chứng từ tiếp nhận, owner = lô) · `correction_evidence` (bằng chứng đính chính, owner = yêu cầu) · `delivery_photo` (ảnh bàn giao, owner = lần bàn giao) · `dispute_photo` (ảnh tranh chấp, owner = tranh chấp). `retention_class`: `lot_document` **7y** · `correction_evidence` **7y** · `delivery_photo`, `dispute_photo` **3y** rồi chuyển lưu trữ lạnh (`archived_at`, khôi phục ≤ 2 ngày làm việc). Không xóa cứng (không DELETE), xóa vật lý sau hạn cần phê duyệt (B.7) — ngoài phạm vi cơ bản | Lưu file thật, thời hạn lưu khác nhau theo loại. **RFP mâu thuẫn:** TBL-ATTACH-01 p.48 cho phiếu tiếp nhận / phiếu giao dịch / bảng đối soát 7 năm, ảnh / chứng từ bổ trợ tranh chấp, bàn giao 3 năm; B.7 p.70 lại ghi chung "tài liệu đính kèm 3 năm". Chứng từ lô và bằng chứng đính chính không nằm ở dòng nào của TBL-ATTACH-01 | 3y cho ảnh bàn giao / tranh chấp: Trích TBL-ATTACH-01 p.48 · 7y cho chứng từ lô và bằng chứng đính chính: **Giả định Q23** (coi là chứng từ giao dịch) · không xóa vật lý: Giả định Q23, B.7 p.70 |
| D2 | `lots.temp_code` (số tạm `TMP-…`, định dạng ở SC-LOT-02 detail design), `lots.client_recorded_at` (giờ ghi thật); `deliveries.client_recorded_at` tương tự. **Không** có cột `client_id`: UUID sinh trên tablet dùng làm luôn khóa chính (`lots.id = clientId`), PK là khóa chống ghi trùng khi đồng bộ (D9). `deliveries` cùng cách, nhưng `deliveries.id` hiện là `bigint` identity → phải đổi sang `uuid` (Suy luận; chốt khi viết spec SC-DLV-02). **Không** cần cột trạng thái đồng bộ ở server: bản chưa đồng bộ / lỗi đồng bộ chỉ nằm trên tablet | Tiếp nhận / bàn giao khi mất mạng, truy vết đúng giờ làm thật, đồng bộ không trùng | P-22, P-29, NFR-AVL-02, ADR-0006; quyết định người dùng 2026-11-28 (#1) |
| D3 | `payments` (party_id, paid_on, amount_jpy, source, entered_by) | Nhập ngày thanh toán cho tiền khuyến khích (SC-INC-03) | Q01, FT-INC-01-04 |
| D4 | `appraisal_grades` (code, name, sort_order, is_active) thay hàm cố định | Giả định Q19: danh sách hạng **do chợ cấu hình** | Q19 |
| D5 | `notification_deliveries` (notification_id, channel, attempt, status, sent_at, error) | Email + thử lại tối đa 3 lần, Critical trong 5 phút | BR-NOTIFY-01, FR-NOTIFY-02 |
| D6 | `export_batches.transfer_status`, `transferred_at` | Ghi kết quả chuyển file sang kế toán | IF-ACC-01; Q03 (cách truyền chưa chốt) |
| D7 | Phân vùng `audit_logs` theo tháng | Lưu và tra 7 năm (P-27) mà vẫn tìm nhanh | P-27, NFR-PERF-01 (Suy luận) |
| D8 | `trade_events` (trade_id, action: create · edit_draft · confirm · cancel · correction_request · correction_resubmit · correction_return · correction_approve · correction_reject, actor_id, at, before_values, after_values, reason, correction_id). 5 giá trị đính chính khớp `correction_events.action` (request · resubmit · return · approve · reject, 0025) | Lịch sử SC-TRD-04 hiện đủ trước / sau + lý do, gồm cả lần sửa nháp (audit chung 003 / 005 không đọc được) | FR-SERI-03 p.40; ADR-0008; quyết định người dùng 2026-11-28 (#17) |
| D9 | Không thêm cột: `lots.id`, `trades.id` nhận **UUID do form sinh** khi mở form (request `id`); `lot_create`, `create_trade_draft` thêm tham số `p_id`. Đã có dòng cùng `id` và cùng người tạo (`received_by` / `created_by`) → trả lại dòng đó, không ghi thêm; khác người → `DUPLICATE` (`MSG-C-501`). `default gen_random_uuid()` giữ cho đường khác (import, seed) | Mất phản hồi / bấm đúp / thử lại không tạo lô hay nháp trùng (_common §5); cùng cơ chế với đồng bộ lúc mất mạng (D2, ADR-0006) | Suy luận — người dùng duyệt 2026-11-28 (quyết định B) |

## 6. Prototype khác thiết kế

| # | Chỗ khác | Prototype LAB-2 | Thiết kế | Loại |
|---|---|---|---|---|
| G1 | File đính kèm | `lot_documents.file_name`, `corrections.evidence_name`, `deliveries.photo_name`, `disputes.photo_name`: chỉ tên file | D1 | Mock (GĐ5-(5), GĐ6-(4)) |
| G2 | Làm việc khi mất mạng | Không có cột mã máy / số tạm / giờ ghi thật | D2 | Mock (P-22) |
| G3 | Hạng thẩm định | Cố định trong hàm `app_appraisal_grades` (0021) | Bảng cấu hình D4 | **Lệch giả định Q19** |
| G4 | Ngày thanh toán | Không có bảng; công thức mẫu dùng ngày giao cuối thay ngày thanh toán (GĐ7-6) | D3 | Chưa làm (SC-INC-03) |
| G5 | Trạng thái 確認待ち | Có trong enum nhưng không dùng | Giữ enum, chỉ bật nếu KH trả lời Q11 cần người duyệt | Giả định Q11 (1) |
| G6 | Tư cách ACT-01, ACT-04 | Có `valid_from` / `valid_to` như ACT-02 / 03 | Giữ; RFP chỉ quy định hiệu lực cho ACT-02 / 03 (B.2), ACT-04 chờ Q09 (2) | Giả định Q09 (2) |
| G7 | Role `super_admin` | Trong enum `app_role`, qua mọi kiểm tra (0014, 0015) | Không có ở production | Ngoài RFP (L8) |
| G8 | Quy tắc / biểu phí | Chỉ `rule_code = INCENTIVE` | Bảng đã tổng quát (`rule_code`), thêm quy tắc khác khi KH đưa biểu phí | Q02, Q06 |
| G9 | Thông báo email | Chỉ in-app | D5 | Mock (GĐ7-13) |
| G10 | Phân vùng audit | Một bảng | D7 | Chưa cần ở prototype |
| G11 | Luật tách người (không tự duyệt đính chính; người lập ≠ người duyệt quy tắc) | CHECK ở DB bị bỏ (0015), chỉ kiểm trong hàm để miễn cho `super_admin` | Khôi phục CHECK ở DB vì production không có `super_admin` — chặn cả khi có hàm mới quên kiểm | Lệch do L8 |
| G12 | Nhãn trạng thái giao dịch | Hiện **確定待ち / 訂正中** cho `pending` / `correcting` (comment 0003:4, `src/lib/status/status-display.ts:19, 22`, câu 「訂正中」 trong hộp thoại đính chính) | Đổi nhãn hiển thị theo FIG-012 p.39: **確認待ち / 更正**; enum không đổi | Trích FIG-012 p.39 — người dùng duyệt 2026-11-28 (quyết định A) |
| G13 | Chống tạo trùng khi tạo lô / nháp giao dịch | API `POST /api/lots`, `POST /api/trades` không nhận `id`; `id` do DB sinh → thử lại sau khi mất phản hồi tạo bản ghi thứ hai | D9 (UUID do form sinh, hàm trả lại bản ghi cũ) | Suy luận — người dùng duyệt 2026-11-28 (quyết định B) |
