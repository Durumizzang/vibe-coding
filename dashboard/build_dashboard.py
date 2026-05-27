from __future__ import annotations

import csv
import html
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_CSV = ROOT / "합본" / "Module6_Codex데이터자동화_실습자료" / "장비유지보수_2022-2024.csv"
OUTPUT_HTML = ROOT / "dashboard" / "maintenance-dashboard.html"


def _read_csv_with_fallback(path: Path) -> list[dict[str, str]]:
    for encoding in ("utf-8-sig", "cp949"):
        try:
            with path.open("r", encoding=encoding, newline="") as csv_file:
                return list(csv.DictReader(csv_file))
        except UnicodeDecodeError:
            continue
    raise UnicodeDecodeError("csv", b"", 0, 1, f"Unable to decode {path}")


def _to_int(value: str) -> int:
    return int(float((value or "0").replace(",", "").strip()))


def _to_float(value: str) -> float:
    return float((value or "0").replace(",", "").strip())


def load_maintenance_rows(path: Path = SOURCE_CSV) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for row in _read_csv_with_fallback(path):
        date = row["날짜"].strip()
        rows.append(
            {
                "날짜": date,
                "월": date[:7],
                "연도": date[:4],
                "장비ID": row["장비ID"].strip(),
                "장비명": row["장비명"].strip(),
                "설치위치": row["설치위치"].strip(),
                "이상유형": row["이상유형"].strip(),
                "담당자": row["담당자"].strip(),
                "수리시간_시간": _to_float(row["수리시간_시간"]),
                "부품교체여부": row["부품교체여부"].strip(),
                "비용_원": _to_int(row["비용_원"]),
                "비고": row.get("비고", "").strip(),
            }
        )
    return rows


def build_dashboard(output_path: Path = OUTPUT_HTML) -> Path:
    rows = load_maintenance_rows()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(rows, ensure_ascii=False)
    output_path.write_text(_render_html(payload), encoding="utf-8")
    return output_path


def _render_html(payload: str) -> str:
    escaped_payload = html.escape(payload, quote=False)
    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>장비 유지보수 현황 대시보드</title>
  <style>
    :root {{
      color-scheme: light;
      --bg: #f6f7f9;
      --panel: #ffffff;
      --ink: #1f2933;
      --muted: #637381;
      --line: #d9e2ec;
      --navy: #1d4ed8;
      --teal: #0f766e;
      --amber: #b45309;
      --rose: #be123c;
      --green: #15803d;
      --shadow: 0 10px 24px rgba(31, 41, 51, 0.08);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: var(--bg);
      color: var(--ink);
      font-family: "Segoe UI", "Malgun Gothic", Arial, sans-serif;
      letter-spacing: 0;
    }}
    .shell {{
      width: min(1420px, calc(100% - 32px));
      margin: 0 auto;
      padding: 24px 0 36px;
    }}
    header {{
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      gap: 20px;
      margin-bottom: 18px;
    }}
    h1 {{
      margin: 0 0 8px;
      font-size: 30px;
      line-height: 1.2;
    }}
    .subtitle {{
      margin: 0;
      color: var(--muted);
      font-size: 14px;
    }}
    .filters {{
      display: grid;
      grid-template-columns: repeat(3, minmax(150px, 1fr));
      gap: 10px;
      min-width: min(560px, 100%);
    }}
    label {{
      display: grid;
      gap: 6px;
      color: var(--muted);
      font-size: 12px;
      font-weight: 700;
    }}
    select {{
      width: 100%;
      height: 38px;
      border: 1px solid var(--line);
      border-radius: 6px;
      background: #fff;
      color: var(--ink);
      padding: 0 10px;
      font: inherit;
      font-size: 14px;
    }}
    .kpis {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
      margin-bottom: 12px;
    }}
    .card {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      box-shadow: var(--shadow);
    }}
    .kpi {{
      padding: 16px;
      min-height: 104px;
    }}
    .kpi span {{
      display: block;
      color: var(--muted);
      font-size: 13px;
      font-weight: 700;
    }}
    .kpi strong {{
      display: block;
      margin-top: 10px;
      font-size: 28px;
      line-height: 1.1;
    }}
    .grid {{
      display: grid;
      grid-template-columns: 1.35fr 1fr;
      gap: 12px;
      align-items: start;
    }}
    .panel {{
      padding: 16px;
      min-width: 0;
    }}
    .panel h2 {{
      margin: 0 0 12px;
      font-size: 17px;
      line-height: 1.25;
    }}
    canvas {{
      display: block;
      width: 100%;
      height: 280px;
    }}
    .wide {{ grid-column: 1 / -1; }}
    .table-wrap {{
      overflow: auto;
      border: 1px solid var(--line);
      border-radius: 8px;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      min-width: 900px;
      background: #fff;
      font-size: 13px;
    }}
    th, td {{
      padding: 10px 12px;
      border-bottom: 1px solid var(--line);
      text-align: left;
      white-space: nowrap;
    }}
    th {{
      background: #eef2f7;
      color: #344054;
      font-size: 12px;
      position: sticky;
      top: 0;
      z-index: 1;
    }}
    td.num {{ text-align: right; font-variant-numeric: tabular-nums; }}
    .empty {{
      display: none;
      padding: 28px;
      text-align: center;
      color: var(--muted);
      background: #fff;
      border: 1px dashed var(--line);
      border-radius: 8px;
    }}
    @media (max-width: 980px) {{
      header {{ display: block; }}
      .filters {{ margin-top: 16px; grid-template-columns: 1fr; }}
      .kpis {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
      .grid {{ grid-template-columns: 1fr; }}
    }}
    @media (max-width: 560px) {{
      .shell {{ width: min(100% - 20px, 1420px); padding-top: 16px; }}
      h1 {{ font-size: 24px; }}
      .kpis {{ grid-template-columns: 1fr; }}
      canvas {{ height: 240px; }}
    }}
  </style>
</head>
<body>
  <main class="shell">
    <header>
      <div>
        <h1>장비 유지보수 현황 대시보드</h1>
        <p class="subtitle">장비별 고장 유형, 비용, 수리 시간을 한 화면에서 확인합니다.</p>
      </div>
      <section class="filters" aria-label="대시보드 필터">
        <label>연도<select id="yearFilter"></select></label>
        <label>설치위치<select id="locationFilter"></select></label>
        <label>이상유형<select id="issueFilter"></select></label>
      </section>
    </header>

    <section class="kpis" aria-label="핵심 지표">
      <article class="card kpi"><span>총 유지보수 건수</span><strong id="totalCount">0</strong></article>
      <article class="card kpi"><span>총 비용</span><strong id="totalCost">0원</strong></article>
      <article class="card kpi"><span>평균 수리시간</span><strong id="avgHours">0시간</strong></article>
      <article class="card kpi"><span>부품교체 발생 건수</span><strong id="partCount">0</strong></article>
    </section>

    <section class="grid">
      <article class="card panel">
        <h2>월별 유지보수 비용 추이</h2>
        <canvas id="monthlyCostChart" width="900" height="320"></canvas>
      </article>
      <article class="card panel">
        <h2>부품교체 여부 비율</h2>
        <canvas id="partRatioChart" width="520" height="320"></canvas>
      </article>
      <article class="card panel">
        <h2>이상유형별 발생 건수</h2>
        <canvas id="issueCountChart" width="640" height="320"></canvas>
      </article>
      <article class="card panel">
        <h2>설치위치별 비용 합계</h2>
        <canvas id="locationCostChart" width="640" height="320"></canvas>
      </article>
      <article class="card panel wide">
        <h2>장비별 반복 발생 Top 5</h2>
        <canvas id="equipmentTopChart" width="1100" height="280"></canvas>
      </article>
      <article class="card panel wide">
        <h2>최근 유지보수 기록</h2>
        <div id="emptyState" class="empty">선택한 조건에 해당하는 데이터가 없습니다.</div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>날짜</th><th>장비명</th><th>설치위치</th><th>이상유형</th>
                <th>담당자</th><th>수리시간</th><th>부품교체</th><th>비용</th>
              </tr>
            </thead>
            <tbody id="recordBody"></tbody>
          </table>
        </div>
      </article>
    </section>
  </main>

  <script id="maintenance-data" type="application/json">{escaped_payload}</script>
  <script>
    const rawData = JSON.parse(document.getElementById('maintenance-data').textContent);
    const colors = ['#1d4ed8', '#0f766e', '#b45309', '#be123c', '#15803d', '#6d28d9', '#0369a1'];
    const won = new Intl.NumberFormat('ko-KR');
    const number = new Intl.NumberFormat('ko-KR');

    const filters = {{
      year: document.getElementById('yearFilter'),
      location: document.getElementById('locationFilter'),
      issue: document.getElementById('issueFilter'),
    }};

    function unique(values) {{
      return [...new Set(values.filter(Boolean))].sort((a, b) => String(a).localeCompare(String(b), 'ko'));
    }}

    function fillSelect(select, values, allLabel) {{
      select.innerHTML = `<option value="">${{allLabel}}</option>` + values.map(value => `<option value="${{escapeAttr(value)}}">${{value}}</option>`).join('');
    }}

    function escapeAttr(value) {{
      return String(value).replaceAll('&', '&amp;').replaceAll('"', '&quot;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
    }}

    function sumBy(rows, key, valueKey = null) {{
      const map = new Map();
      rows.forEach(row => {{
        const label = row[key] || '미지정';
        const value = valueKey ? Number(row[valueKey]) : 1;
        map.set(label, (map.get(label) || 0) + value);
      }});
      return [...map.entries()].map(([label, value]) => ({{ label, value }}));
    }}

    function filteredRows() {{
      return rawData.filter(row =>
        (!filters.year.value || row['연도'] === filters.year.value) &&
        (!filters.location.value || row['설치위치'] === filters.location.value) &&
        (!filters.issue.value || row['이상유형'] === filters.issue.value)
      );
    }}

    function updateKpis(rows) {{
      const totalCost = rows.reduce((sum, row) => sum + Number(row['비용_원']), 0);
      const totalHours = rows.reduce((sum, row) => sum + Number(row['수리시간_시간']), 0);
      const partCount = rows.filter(row => row['부품교체여부'] === 'Y').length;
      document.getElementById('totalCount').textContent = number.format(rows.length);
      document.getElementById('totalCost').textContent = `${{won.format(totalCost)}}원`;
      document.getElementById('avgHours').textContent = rows.length ? `${{(totalHours / rows.length).toFixed(1)}}시간` : '0시간';
      document.getElementById('partCount').textContent = number.format(partCount);
    }}

    function clearCanvas(canvas) {{
      const ctx = canvas.getContext('2d');
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      return ctx;
    }}

    function drawEmpty(ctx, canvas) {{
      ctx.fillStyle = '#637381';
      ctx.font = '16px Malgun Gothic, Segoe UI, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText('표시할 데이터가 없습니다.', canvas.width / 2, canvas.height / 2);
    }}

    function drawLineChart(canvasId, items) {{
      const canvas = document.getElementById(canvasId);
      const ctx = clearCanvas(canvas);
      if (!items.length) return drawEmpty(ctx, canvas);
      const pad = {{ left: 74, right: 24, top: 24, bottom: 54 }};
      const max = Math.max(...items.map(item => item.value), 1);
      const w = canvas.width - pad.left - pad.right;
      const h = canvas.height - pad.top - pad.bottom;
      ctx.strokeStyle = '#d9e2ec';
      ctx.lineWidth = 1;
      for (let i = 0; i <= 4; i++) {{
        const y = pad.top + (h / 4) * i;
        ctx.beginPath(); ctx.moveTo(pad.left, y); ctx.lineTo(canvas.width - pad.right, y); ctx.stroke();
      }}
      ctx.strokeStyle = colors[0];
      ctx.lineWidth = 3;
      ctx.beginPath();
      items.forEach((item, index) => {{
        const x = pad.left + (items.length === 1 ? w / 2 : (w / (items.length - 1)) * index);
        const y = pad.top + h - (item.value / max) * h;
        if (index === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }});
      ctx.stroke();
      items.forEach((item, index) => {{
        const x = pad.left + (items.length === 1 ? w / 2 : (w / (items.length - 1)) * index);
        const y = pad.top + h - (item.value / max) * h;
        ctx.fillStyle = colors[0];
        ctx.beginPath(); ctx.arc(x, y, 4, 0, Math.PI * 2); ctx.fill();
        if (index % Math.ceil(items.length / 8) === 0) {{
          ctx.fillStyle = '#637381';
          ctx.font = '12px Malgun Gothic, Segoe UI, sans-serif';
          ctx.textAlign = 'center';
          ctx.fillText(item.label, x, canvas.height - 18);
        }}
      }});
      ctx.fillStyle = '#637381';
      ctx.textAlign = 'right';
      ctx.font = '12px Malgun Gothic, Segoe UI, sans-serif';
      ctx.fillText(`${{won.format(max)}}원`, pad.left - 8, pad.top + 6);
      ctx.fillText('0원', pad.left - 8, pad.top + h);
    }}

    function drawBarChart(canvasId, items, formatter = value => number.format(value)) {{
      const canvas = document.getElementById(canvasId);
      const ctx = clearCanvas(canvas);
      if (!items.length) return drawEmpty(ctx, canvas);
      const pad = {{ left: 160, right: 74, top: 18, bottom: 24 }};
      const max = Math.max(...items.map(item => item.value), 1);
      const rowHeight = (canvas.height - pad.top - pad.bottom) / items.length;
      items.forEach((item, index) => {{
        const y = pad.top + rowHeight * index + rowHeight * 0.18;
        const barHeight = Math.max(14, rowHeight * 0.52);
        const barWidth = ((canvas.width - pad.left - pad.right) * item.value) / max;
        ctx.fillStyle = colors[index % colors.length];
        ctx.fillRect(pad.left, y, barWidth, barHeight);
        ctx.fillStyle = '#344054';
        ctx.font = '13px Malgun Gothic, Segoe UI, sans-serif';
        ctx.textAlign = 'right';
        ctx.fillText(item.label, pad.left - 10, y + barHeight * 0.72);
        ctx.textAlign = 'left';
        ctx.fillText(formatter(item.value), pad.left + barWidth + 8, y + barHeight * 0.72);
      }});
    }}

    function drawDonutChart(canvasId, items) {{
      const canvas = document.getElementById(canvasId);
      const ctx = clearCanvas(canvas);
      if (!items.length) return drawEmpty(ctx, canvas);
      const total = items.reduce((sum, item) => sum + item.value, 0);
      const cx = canvas.width * 0.38;
      const cy = canvas.height * 0.5;
      const radius = Math.min(canvas.width, canvas.height) * 0.27;
      let start = -Math.PI / 2;
      items.forEach((item, index) => {{
        const angle = (item.value / total) * Math.PI * 2;
        ctx.beginPath();
        ctx.moveTo(cx, cy);
        ctx.arc(cx, cy, radius, start, start + angle);
        ctx.closePath();
        ctx.fillStyle = colors[index % colors.length];
        ctx.fill();
        start += angle;
      }});
      ctx.globalCompositeOperation = 'destination-out';
      ctx.beginPath(); ctx.arc(cx, cy, radius * 0.58, 0, Math.PI * 2); ctx.fill();
      ctx.globalCompositeOperation = 'source-over';
      ctx.fillStyle = '#1f2933';
      ctx.font = '700 24px Malgun Gothic, Segoe UI, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(number.format(total), cx, cy + 8);
      items.forEach((item, index) => {{
        const y = 108 + index * 34;
        ctx.fillStyle = colors[index % colors.length];
        ctx.fillRect(canvas.width * 0.66, y - 12, 14, 14);
        ctx.fillStyle = '#344054';
        ctx.font = '14px Malgun Gothic, Segoe UI, sans-serif';
        ctx.textAlign = 'left';
        ctx.fillText(`${{item.label}} ${{number.format(item.value)}}건`, canvas.width * 0.66 + 24, y);
      }});
    }}

    function updateTable(rows) {{
      const body = document.getElementById('recordBody');
      const empty = document.getElementById('emptyState');
      const latest = [...rows].sort((a, b) => b['날짜'].localeCompare(a['날짜']) || Number(b['비용_원']) - Number(a['비용_원'])).slice(0, 18);
      empty.style.display = rows.length ? 'none' : 'block';
      body.innerHTML = latest.map(row => `
        <tr>
          <td>${{row['날짜']}}</td>
          <td>${{row['장비명']}}</td>
          <td>${{row['설치위치']}}</td>
          <td>${{row['이상유형']}}</td>
          <td>${{row['담당자']}}</td>
          <td class="num">${{Number(row['수리시간_시간']).toFixed(1)}}</td>
          <td>${{row['부품교체여부']}}</td>
          <td class="num">${{won.format(row['비용_원'])}}원</td>
        </tr>
      `).join('');
    }}

    function render() {{
      const rows = filteredRows();
      updateKpis(rows);
      const monthly = sumBy(rows, '월', '비용_원').sort((a, b) => a.label.localeCompare(b.label));
      const issues = sumBy(rows, '이상유형').sort((a, b) => b.value - a.value).slice(0, 8);
      const locations = sumBy(rows, '설치위치', '비용_원').sort((a, b) => b.value - a.value);
      const equipment = sumBy(rows, '장비명').sort((a, b) => b.value - a.value).slice(0, 5);
      const parts = sumBy(rows, '부품교체여부').sort((a, b) => a.label.localeCompare(b.label));
      drawLineChart('monthlyCostChart', monthly);
      drawDonutChart('partRatioChart', parts);
      drawBarChart('issueCountChart', issues);
      drawBarChart('locationCostChart', locations, value => `${{won.format(value)}}원`);
      drawBarChart('equipmentTopChart', equipment);
      updateTable(rows);
    }}

    fillSelect(filters.year, unique(rawData.map(row => row['연도'])), '전체 연도');
    fillSelect(filters.location, unique(rawData.map(row => row['설치위치'])), '전체 설치위치');
    fillSelect(filters.issue, unique(rawData.map(row => row['이상유형'])), '전체 이상유형');
    Object.values(filters).forEach(select => select.addEventListener('change', render));
    window.addEventListener('resize', render);
    render();
  </script>
</body>
</html>
"""


if __name__ == "__main__":
    path = build_dashboard()
    print(path)
