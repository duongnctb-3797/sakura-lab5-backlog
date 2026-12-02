"""Render swp-report/index.html: one self-contained page (inline CSS / JS, no network)."""
import json
from html import escape

FLAG_TEXT = {"bat-tach": "Bắt tách (9)", "xem-tach": "Xem tách (6)", "lech-cung-kieu": "Lệch cùng kiểu",
             "lech-lab1": "Lệch LAB-1"}
CSS = """
:root{--bg:#fff;--fg:#1d1d1f;--muted:#5f6368;--line:#dadce0;--card:#f6f8fa;--accent:#1a73e8;--warn:#b06000;--bad:#c5221f;--ok:#188038}
@media (prefers-color-scheme:dark){:root{--bg:#16181c;--fg:#e8eaed;--muted:#9aa0a6;--line:#3c4043;--card:#202327;--accent:#8ab4f8;--warn:#fdd663;--bad:#f28b82;--ok:#81c995}}
body{margin:0;background:var(--bg);color:var(--fg);font:14px/1.5 system-ui,"Segoe UI","Noto Sans JP",sans-serif}
main{max-width:1180px;margin:0 auto;padding:24px 16px 64px}
h1{font-size:22px;margin:0 0 4px}h2{font-size:17px;margin:32px 0 8px;border-bottom:1px solid var(--line);padding-bottom:4px}
.muted{color:var(--muted)}.wrap{overflow-x:auto}
table{border-collapse:collapse;width:100%;margin:8px 0}th,td{border:1px solid var(--line);padding:4px 6px;text-align:left;vertical-align:top}
th{background:var(--card);position:sticky;top:0}td.n{text-align:right;font-variant-numeric:tabular-nums}
td:first-child{white-space:nowrap}
.flag{display:inline-block;border-radius:10px;padding:0 6px;margin:1px;font-size:12px;border:1px solid var(--warn);color:var(--warn)}
.flag.bat-tach{border-color:var(--bad);color:var(--bad)}.star{color:var(--warn)}
.bar{display:inline-block;height:10px;background:var(--accent);vertical-align:middle;margin-right:6px}
.controls{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin:8px 0}
input,select,textarea,button{font:inherit;color:inherit;background:var(--bg);border:1px solid var(--line);border-radius:4px;padding:2px 4px}
button{cursor:pointer;background:var(--accent);color:var(--bg);border:none;padding:6px 12px}
textarea{width:100%;min-width:140px}
"""
JS = """
const KEY='swp-review-v1';let saved={};try{saved=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
document.querySelectorAll('[data-review]').forEach(el=>{const [id,f]=el.dataset.review.split('|');
 if(saved[id]&&saved[id][f]!==undefined)el.value=saved[id][f];
 el.addEventListener('input',()=>{saved[id]=saved[id]||{};saved[id][f]=el.value;try{localStorage.setItem(KEY,JSON.stringify(saved))}catch(e){}})});
document.getElementById('copy').addEventListener('click',()=>{const out=Object.entries(saved).map(([id,v])=>({id,...v}));
 const txt=JSON.stringify(out,null,1);const done=()=>{document.getElementById('copied').textContent='Đã chép '+out.length+' dòng'};
 if(navigator.clipboard){navigator.clipboard.writeText(txt).then(done,()=>prompt('Chép thủ công:',txt))}else{prompt('Chép thủ công:',txt)}});
const fEpic=document.getElementById('f-epic'),fFlag=document.getElementById('f-flag'),fText=document.getElementById('f-text');
function filt(){document.querySelectorAll('#all tbody tr').forEach(tr=>{const ok=(!fEpic.value||tr.dataset.epic===fEpic.value)
 &&(!fFlag.checked||tr.dataset.flag==='1')&&(!fText.value||tr.textContent.toLowerCase().includes(fText.value.toLowerCase()));tr.hidden=!ok})}
[fEpic,fFlag,fText].forEach(e=>e.addEventListener('input',filt));
"""


def _flags(s):
    return "".join(f'<span class="flag {f}">{FLAG_TEXT.get(f, f)}</span>' for f in s.get("flags", []))


def _row(s, review=False):
    star = '<span class="star">★</span> ' if s["star"] else ""
    cells = [f"<td>{s['id']}</td>", f"<td>{star}{escape(s['title'])}</td>", f"<td>{s['role']}</td>",
             f"<td class=n>{s['scope']}</td>", f"<td class=n>{s['complexity']}</td>", f"<td class=n><b>{s['swp']}</b></td>",
             f"<td>S: {escape(s['scope_reason'])}<br>C: {escape(s['complexity_reason'])}</td>",
             f"<td>{_flags(s)}<br><span class=muted>{escape(s.get('flag_note', ''))}</span></td>"]
    if review:
        rid = s["id"]
        cells += [f'<td><select data-review="{rid}|verdict"><option value="">—</option><option>Đồng ý</option>'
                  f'<option>Sửa</option></select></td>',
                  f'<td><input data-review="{rid}|scope" size=2 placeholder="S"> × '
                  f'<input data-review="{rid}|complexity" size=2 placeholder="C"></td>',
                  f'<td><textarea data-review="{rid}|note" rows=2></textarea></td>']
    return "".join(cells)


def _story_row(s, median):
    """Relative ratio only (× median), so absolute hours/SWP do not anchor the step-4 choice of k."""
    rel = f"×{s['ratio'] / median:.2f}" if s["ratio"] else "—"
    flag = '<span class="flag lech-lab1">Lệch LAB-1</span>' if s["lab1_flag"] else ""
    return (f"<tr><td>{s['epic']}</td><td>{s['id']}</td><td>{escape(s['title'])}</td><td class=n>{s['tasks']}</td>"
            f"<td class=n><b>{s['swp']}</b></td><td>{', '.join(s['lab1'])}</td><td class=n>{s['lab1_hours']}</td>"
            f"<td class=n>{rel}</td><td>{flag} <span class=muted>{escape(s['caveat'])}</span></td></tr>")


def render(scores, stories, epic_tot, median, factor, repo):
    tasks = scores["tasks"]
    head = "<tr><th>Mã</th><th>Task</th><th>Nhóm</th><th>S</th><th>C</th><th>SWP</th><th>Lý do</th><th>Cờ</th>"
    sample = [s for s in tasks if s["sample"]]
    dist = {v: sum(1 for s in tasks if s["swp"] == v) for v in (1, 2, 3, 4, 6, 9)}
    top = max(dist.values()) or 1
    epics = sorted(epic_tot)
    story_rows = "".join(_story_row(s, median) for s in stories)
    reviewed = [s for s in tasks if s.get("reviewed")]
    changes = "".join(f"<tr><td>{s['id']}</td><td>{escape(json.dumps(s['reviewed'], ensure_ascii=False))}</td></tr>"
                      for s in reviewed) or '<tr><td colspan=2 class=muted>Chưa có — chờ Leader review mẫu (bước 3.6).</td></tr>'
    return f"""<!doctype html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Báo cáo SWP LAB-5</title><style>{CSS}</style></head><body><main>
<h1>Báo cáo SWP — backlog LAB-5 (chợ Sakura)</h1>
<p class=muted>{escape(scores['scored_by'])} · nguồn: <code>swp-report/scores.json</code> + <code>backlog/*.json</code> · repo {escape(repo)} · sinh bằng <code>skills/work-point-scoring/scripts/build-swp-report.py</code></p>

<h2>1. Thang chấm và giả định</h2>
<p><b>SWP = Scope × Complexity</b> ∈ {{1, 2, 3, 4, 6, 9}}. 9 → bắt tách; 6 → xem tách, giữ thì ghi vì sao. Thang do team đặt (Giả định), Leader calibrate qua review mẫu.</p>
<p>{escape(scores['scale_note'])}</p>
{''.join(f'<p><b>Quy ước sau review:</b> {escape(r)}</p>' for r in scores.get('review_rules', []))}

<h2>2. Tổng</h2>
<div class=wrap><table><tr><th>Epic</th><th>SWP</th></tr>{''.join(f'<tr><td>{e}</td><td class=n><b>{epic_tot[e]}</b></td></tr>' for e in epics)}
<tr><td><b>Tổng</b></td><td class=n><b>{sum(epic_tot.values())}</b></td></tr></table></div>
<p>Phân bố SWP (số task):</p>{''.join(f'<div>{v:>2} <span class=bar style="width:{dist[v] / top * 300:.0f}px"></span>{dist[v]}</div>' for v in dist)}
<p class=muted>So với LAB-1 (bước 3.3): tỷ lệ giờ LAB-1 / SWP của story, chia cho trung vị các story. Lệch khi &gt; ×{factor} hoặc &lt; ×{1 / factor:.1f}. Hệ số quy giờ k <b>không</b> lấy từ bảng này — chọn ở bước 4 từ task mốc.</p>
<div class=wrap><table><tr><th>Epic</th><th>Story</th><th>Tên</th><th>Task</th><th>SWP</th><th>Task LAB-1</th><th>Giờ LAB-1</th><th>So trung vị</th><th>Ghi chú</th></tr>{story_rows}</table></div>

<h2>3. Task mẫu cho Leader review ({len(sample)})</h2>
<p class=muted>Chọn theo plan 3.4: mọi task ★, task bị cờ lệch / bắt tách, SWP cao nhất và thấp nhất, mỗi epic ≥ 2. Chọn "Sửa" thì ghi S × C mới và lý do; điểm sửa áp cho task cùng kiểu. Ghi chú lưu trên trình duyệt này; bấm nút để chép kết quả gửi lại.</p>
<div class=controls><button id=copy>Chép kết quả review</button><span id=copied class=muted></span></div>
<div class=wrap><table>{head}<th>Kết luận</th><th>S × C mới</th><th>Ghi chú</th></tr>{''.join(f'<tr>{_row(s, True)}</tr>' for s in sample)}</table></div>

<h2>4. Toàn bộ task ({len(tasks)})</h2>
<div class=controls><label>Epic <select id=f-epic><option value="">Tất cả</option>{''.join(f'<option>{e}</option>' for e in epics)}</select></label>
<label><input type=checkbox id=f-flag> Chỉ task có cờ</label><label>Tìm <input id=f-text size=20></label></div>
<div class=wrap><table id=all><thead>{head}</tr></thead><tbody>{''.join(f'<tr data-epic="{s["epic"]}" data-flag="{1 if s.get("flags") else 0}">{_row(s)}</tr>' for s in tasks)}</tbody></table></div>

<h2>5. Đã sửa sau review</h2>
<div class=wrap><table><tr><th>Task</th><th>Kết quả review</th></tr>{changes}</table></div>
</main><script>{JS}</script></body></html>
"""
