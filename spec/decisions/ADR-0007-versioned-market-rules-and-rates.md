# ADR-0007 — Quy tắc / biểu phí của chợ có phiên bản, ngày hiệu lực, người lập ≠ người duyệt

**Trạng thái:** Chấp nhận — prototype LAB-2 đã làm cho quy tắc tiền khuyến khích
**Ngày:** 2026-11-28 (quyết định gốc: LAB-2 phase 2 và phase 7, GĐ7-A, 2026-11-18 / 22)
**Liên quan:** GOV-RULE-01, TBL-RATE-01 (B.6 p.70), BR-INC-01 (B.5 p.70), FR-INC-02, FR-RULE-01, 04-06 p.26, Q01, Q02, Q17 · màn SC-INC-01, SC-INC-02 · [data-model.md](../system/data-model.md) D-INCENTIVE

## Bối cảnh

- Chợ Sakura có **quy định vận hành riêng** (Phụ lục B p.70): tiền khuyến khích thanh toán đúng hạn hệ số thuế 110/100, làm tròn xuống đơn vị yên, không ân hạn, dùng ngày nghiệp vụ JST, điều chỉnh sau chốt sổ sinh chênh lệch ở kỳ sau, áp theo phiên bản quy tắc có ngày hiệu lực (BR-INC-01, B.5, Trích).
- Biểu phí / quy tắc đổi **tối đa 4 lần / năm**, tách người lập – người duyệt, cho đặt ngày hiệu lực tương lai, rollback truy vết được (GOV-RULE-01, TBL-RATE-01, Trích).
- Giải pháp phải xử lý quy tắc có hiệu lực theo thời gian **mà không âm thầm ghi đè lịch sử** (04-06 p.26, Trích).
- Tỷ lệ, ngưỡng, kỳ, hạn thanh toán **chưa có số** (Q01, Q02). RFP không nói vượt 4 lần / năm thì chặn hay chỉ cảnh báo (Q17).

## Quyết định

- Bảng `rule_versions`: mỗi phiên bản là một dòng **không sửa sau khi duyệt** — `rule_code`, `version`, `params` (jsonb), `effective_from`, `status` (draft → approved → retired), `maker_id`, `checker_id`, lý do đổi, người / giờ / lý do rút.
- **Phần cố định theo RFP nằm trong code** (hệ số 110/100, làm tròn xuống, không ân hạn — BR-INC-01). **Phần KH chưa cho số nằm trong `params`** (tỷ lệ, hạn thanh toán, mức tối thiểu — Q01, Q02), đổi được qua phiên bản mới, không phải sửa code.
- Ngày hiệu lực phải sau hôm nay; mỗi ngày hiệu lực chỉ một bản approved. Lần tính tiền khuyến khích dùng bản có hiệu lực vào **ngày cuối kỳ**, và lưu `rule_version_id` vào lần chạy để truy vết (GĐ7-A).
- Người duyệt ≠ người lập (kiểm trong hàm `rule_approve`; thiết kế thêm CHECK ở DB — ADR-0002). Vượt 4 lần / năm: **cảnh báo**, không chặn (Giả định Q17).
- Rollback = rút phiên bản (giữ dòng, bắt lý do), không xóa.

## Phương án đã bỏ

| Phương án | Vì sao bỏ |
|---|---|
| Hằng số trong code / file cấu hình | Mỗi lần đổi tỷ lệ phải deploy; không có người duyệt, ngày hiệu lực tương lai, lịch sử — trái GOV-RULE-01 |
| Một bảng cấu hình, sửa tại chỗ | Ghi đè lịch sử (trái 04-06); tính lại kỳ cũ sẽ ra số khác |
| Mỗi loại quy tắc một bảng có cột cố định | Chưa biết tham số (Q01, Q02); mỗi lần KH thêm tham số phải đổi schema |

## Hệ quả

**Được**
- Đổi tỷ lệ không cần deploy; kỳ cũ tính lại vẫn ra đúng số vì dùng đúng phiên bản đã áp.
- Đáp ứng thẳng GOV-RULE-01 / TBL-RATE-01; màn SC-STL-01 và SC-INC-01 hiện được phiên bản đang áp.
- Thêm quy tắc khác (biểu phí — Q06) chỉ là thêm `rule_code`, không đổi bảng.

**Mất / phải lo**
- `params` là jsonb: phải kiểm kiểu / khoảng giá trị trong hàm (hàm `app_incentive_params`, migration 0040); thiếu kiểm thì phiên bản sai vẫn lưu được.
- Prototype dùng **công thức mẫu** vì chưa có Q01, Q02 (nhãn 「サンプル計算式（顧客確認中）」 trên màn). Khi KH trả lời, phải viết lại phép tính và thêm dữ liệu ngày thanh toán (data-model D3, SC-INC-03).
- Rollback hiện chỉ cần một người (ghi chú W3, GĐ7-A, chờ người dùng quyết) → có thể phải thêm người duyệt cho rollback.

## Khi nào xem lại

KH trả lời Q01, Q02, Q17; KH đưa biểu phí khác cần quản lý (Q06).

## Nguồn

RFP 04-06 p.26, 07-01 p.36, B.5–B.6 p.70 (Trích) · Q01, Q02, Q06, Q17 · `plans/261118-1626-lab2-sakura-prototype/phase-07-incentive-report-notify-ops-ext.md` (GĐ7-A) · migration 0005 (`rule_versions`), 0034 (`rule_*`), 0035 (`incentive_run`), 0040 (sửa sau review).
