# ADR-0004 — Số lượng lô có sổ điều chỉnh; giao dịch không ghi đè, đính chính sinh dòng chênh lệch

**Trạng thái:** Chấp nhận — prototype LAB-2 đã làm
**Ngày:** 2026-11-28 (quyết định gốc: LAB-2 phase 2, 2026-11-18)
**Liên quan:** BR-LOT-02, BR-CLOSE-01, FR-CORR-01/02, B.4 p.70, 08-05 p.48, Q07, P-32 · [data-model.md](../system/data-model.md) D-LOT, D-TRADE

## Bối cảnh

- Một lô = một mặt hàng của một chủ hàng trong một ngày, **bán cho nhiều người mua**, số khả dụng trừ dần (Giả định Q07).
- Số khả dụng không được âm và phải truy vết được tới lịch sử điều chỉnh (BR-LOT-02 p.36, Trích).
- Sửa sau khi chốt sổ chỉ bằng bút toán đảo hoặc bản ghi chênh lệch đã duyệt; giao dịch đã chốt phải giữ nguyên lịch sử (B.4 p.70, Trích). Dữ liệu sửa phải giữ bản trước và sau (08-05 p.48, Trích).
- Đính chính được duyệt mà đổi số lượng thì số khả dụng của lô cũng đổi theo (P-32).

## Quyết định

- `lots` giữ `initial_qty` và `available_qty` (CHECK `0 ≤ available ≤ initial`). **Mọi** thay đổi số khả dụng sinh một dòng `lot_qty_ledger` (`delta`, `reason` = intake · trade · cancel · correction · lot_edit, trỏ giao dịch / đính chính gây ra).
- Giao dịch đã 確定 **không bị sửa**. Đính chính đi qua `corrections` (trước / đề xuất, người gửi, người duyệt); khi duyệt thì sinh một dòng `trade_adjustments` (chênh lệch số lượng, tiền, đơn giá mới) và dòng ledger tương ứng cho lô.
- Giá trị dùng cho đối soát, báo cáo, tiền khuyến khích = giao dịch gốc + tổng chênh lệch (view `trade_effective`).
- Duyệt sau khi ngày đã khóa vẫn được: dòng chênh lệch tự đánh dấu `approved_while_locked` (trigger, migration 0030), bảng đối soát hiện nhãn 「締め後訂正」. Ngày nào khóa lại sau lần xuất kế toán cuối thì SC-REP-02 báo 「要再出力」 (so `day_locks.locked_at`, P-21).

## Phương án đã bỏ

| Phương án | Vì sao bỏ |
|---|---|
| Sửa thẳng `trades.qty`, `unit_price_jpy` khi duyệt đính chính | Mất giá trị gốc; trái B.4 (giữ lịch sử) và 08-05 (trước / sau); không biết ngày đã khóa bị đổi bao nhiêu |
| Không lưu số khả dụng, mỗi lần tính lại = ban đầu − tổng giao dịch | Kiểm "không âm" lúc xác nhận phải tính trên nhiều bảng trong khi có người khác ghi cùng lúc; khó khóa đúng một dòng |
| Chỉ dựa vào audit log để truy vết số lượng | Audit là bản ghi chung dạng jsonb, không cộng trừ được; BR-LOT-02 cần lịch sử điều chỉnh đọc được ngay trên màn chi tiết lô |

## Hệ quả

**Được**
- SC-LOT-03 hiện sổ số lượng (cũ → mới) đọc được như sổ tay; mỗi dòng biết vì sao đổi.
- Đính chính làm lô âm bị chặn (`QTY_NEGATIVE`, có test).
- Đối soát và xuất kế toán đọc một view, không phải tự cộng chênh lệch.

**Mất / phải lo**
- Hai nơi giữ số lượng (`available_qty` và tổng ledger) phải luôn khớp; mọi hàm ghi phải đi qua cùng một đường. Nên có job đối chiếu định kỳ (thiết kế, chưa có).
- Báo cáo phải nhớ đọc `trade_effective`, không đọc `trades` gốc.
- Đơn giá mới là "đơn giá cuối cùng được duyệt"; tiền chênh lệch tính lại theo công thức làm tròn xuống (Suy luận, RFP không nói cách làm tròn tiền giao dịch).

## Khi nào xem lại

KH trả lời Q07 khác giả định (ví dụ lô không bán cho nhiều người mua, hoặc đơn vị không phải kg / thùng).

## Nguồn

RFP BR-LOT-02 p.36, 08-05 p.48, B.4 p.70 (Trích) · Q07, P-32 · migration 0002 (`lots`, `lot_qty_ledger`), 0003 (`trade_adjustments`, `trade_effective`), 0026 (`decide_correction`), 0030 (`approved_while_locked`), 0038 (xuất lại) · `scripts/test-trade-functions.mjs` (QTY_NEGATIVE).
