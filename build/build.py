#!/usr/bin/env python3
"""Собирает index.html публичной страницы «Дэшборд Авито».

build/page.html — текст страницы основного дашборда (документ files/index.html
артефакта «Расклад Авито», slug 47768e38-993b-4b58-b029-ef88750188e9).
Скрипт оборачивает его в самостоятельную HTML-страницу: стили, d3 и
маленькую среду window.dash, которая читает данные из data/*.csv.

Запуск из корня репозитория: python3 -I build/build.py
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
page = (ROOT / 'build' / 'page.html').read_text(encoding='utf-8')
page = re.sub(r'<meta name="dash-[^>]*>\s*', '', page)
SWITCH = '<div class="ttl"><h1>Дэшборд</h1><nav class="dsw" aria-label="Дэшборд"><a href="https://evgenyoz.github.io/insta/">Инста</a><a href="https://evgenyoz.github.io/avito/" class="on" aria-current="page">Авито</a></nav><span class="appico av" aria-hidden="true"></span></div>'
page = re.sub(r'<h1>[^<]*</h1>', SWITCH, page, count=1)
page = page.replace('<span data-draw="goal">—</span></span></div>', '<span data-draw="goal">—</span></span><span class="split" data-draw="goalPct">—</span><div class="bar" data-draw="goalBar"></div></div>', 1)
page = page.replace('data-source="seg_daily stamp">—</p>', 'data-source="seg_daily stamp">—</p>\n    <p class="muted" style="margin:4px 0 0;font-size:var(--cds-font-size-body)">Обновляется каждый день после 16:40 и 22:00 МСК (через 10–20 минут после старта).</p>', 1)

HEAD = '''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Дэшборд Авито</title>
<style>
:root{color-scheme:light dark;
--bgc:light-dark(#f6f5f2,#141413);--color-bg:light-dark(#ffffff,#1c1c1a);--color-panel:light-dark(#ffffff,#21211f);
--color-fg:light-dark(#191918,#ecebe6);--color-fg-muted:light-dark(#66655f,#a3a29b);--color-border-line:light-dark(#e3e1da,#34332f);
--color-bad:light-dark(#c2361f,#f07a63);--color-ok:light-dark(#1d7a46,#5cc58a);
--cds-text-secondary:light-dark(#66655f,#a3a29b);--cds-surface-popover:light-dark(#ffffff,#2a2a27);--cds-border:light-dark(#dcdad2,#3a3935);
--cds-shadow-popover:0 4px 16px rgba(0,0,0,.12);--cds-chart-grid:light-dark(#ecebe5,#2e2d2a);--cds-chart-reference:light-dark(#8a897f,#8f8e86);
--cds-chart-status-critical:light-dark(#c2361f,#f07a63);
--font-anthropic-sans:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;--font-anthropic-serif:Georgia,"Times New Roman",serif;
--cds-font-size-title:2rem;--cds-font-size-heading:1.15rem;--cds-font-size-body:.95rem;--cds-font-size-caption:.8rem;--cds-font-weight-medium:600;
--cds-gap-sm:8px;--cds-gap-md:12px;--cds-gap-lg:20px;--cds-radius:10px;--cds-pad-lg:18px}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bgc);color:var(--color-fg);font:16px/1.45 var(--font-anthropic-sans);overflow-x:clip}
.wrap{max-width:1240px;margin:0 auto;padding:clamp(14px,3vw,32px)}
.dash-select{font:inherit;font-size:1rem;padding:8px 12px;min-height:44px;border:1px solid var(--color-border-line);border-radius:var(--cds-radius);background:var(--color-bg);color:var(--color-fg)}
.dash-skeleton{opacity:.4}
.ad td a{color:inherit}
.bar{height:10px;border-radius:3px;background:var(--color-border-line);overflow:hidden;margin-top:6px}.bar i{display:block;height:100%;background:var(--color-ok)}
.ttl{display:flex;align-items:center;gap:14px;flex-wrap:wrap}.dsw{display:inline-flex;gap:4px;padding:4px;border:1px solid var(--color-border-line);border-radius:999px;background:var(--color-bg)}.dsw a{font-family:var(--font-anthropic-serif);font-size:var(--cds-font-size-title);line-height:1.1;padding:4px 18px;border-radius:999px;text-decoration:none;color:var(--color-fg-muted);transition:background .15s,color .15s}.dsw a:hover{color:var(--color-fg);background:color-mix(in srgb,var(--color-fg) 7%,transparent)}.dsw a.on{background:var(--color-fg);color:var(--color-bg)}.appico{width:44px;height:44px;border-radius:11px;flex:none;display:inline-block}.appico.av{background:linear-gradient(135deg,#3b6fb6 0%,#2f9e8f 55%,#d9822b 100%);box-shadow:0 2px 8px rgba(0,0,0,.18)}.appico.ig{background:var(--color-bg);border:1.5px solid var(--color-border-line);box-shadow:inset 0 0 0 4px color-mix(in srgb,var(--color-fg) 4%,transparent)}@media (max-width:640px){.appico{width:36px;height:36px;border-radius:9px}}@media (max-width:640px){.dsw a{font-size:1.5rem;padding:3px 14px}.ttl{gap:10px}}
.foot{font-size:var(--cds-font-size-caption);color:var(--color-fg-muted);margin:var(--cds-gap-lg) 0 0}
#loading{padding:40px 0;color:var(--color-fg-muted)}
.ad .scroll table th:first-child,.ad .scroll table td:first-child{position:sticky;left:0;z-index:1;background:var(--color-panel)}
@media (max-width:640px){
.ad{gap:var(--cds-gap-md)!important}
.ad .card{padding:12px!important}
.ad .tiles{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:8px!important}
.ad .tile .v{font-size:1.5rem!important;white-space:normal!important}
.ad .split{white-space:normal!important;font-size:12px!important}
.ad h1{font-size:1.75rem!important}
.ad .period{font-size:1rem!important}
.ad table{font-size:13px!important}
.ad th,.ad td{padding:5px 6px!important}
.ad .pnl .r{grid-template-columns:8em 1fr auto!important;font-size:13px}
.ad .tgs{width:100%}.ad .tg{flex:1}
}
</style>
</head>
<body>
<div class="wrap">
<p id="loading">Загружаю данные…</p>
<div id="app" hidden>
'''

SHIM = '''<script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js"></script>
<script>
{
  // ---- минимальная среда: датасеты из data/*.csv, расчёты, отрисовки ----
  const FILES = __FILES__;
  const DS = {}, CALC = {}, RES = {}, DRAW = {}, ON = [];
  const params = {};
  const parseCSV = (text) => { const rows = []; let row = [], f = '', q = false;
    for (let i = 0; i < text.length; i++) { const c = text[i];
      if (q) { if (c === '"') { if (text[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
      else if (c === '"') q = true; else if (c === ',') { row.push(f); f = ''; }
      else if (c === '\\n' || c === '\\r') { if (c === '\\r' && text[i + 1] === '\\n') i++; row.push(f); f = ''; if (row.length > 1 || row[0] !== '') rows.push(row); row = []; }
      else f += c; }
    if (f !== '' || row.length) { row.push(f); rows.push(row); }
    const h = rows.shift() || []; return rows.map((r) => Object.fromEntries(h.map((k, j) => [k, r[j] ?? ''])));
  };
  const BX = 'https://profitm.bitrix24.ru/crm/deal/details/';
  const linkDeals = () => document.querySelectorAll('#sales tbody tr, #pipe tbody tr').forEach((tr) => {
    const id = tr.dataset.key, td = tr.cells[0]; if (!id || !/^\\d+$/.test(id) || !td || td.querySelector('a')) return;
    const t = td.firstChild; if (!t || t.nodeType !== 3) return;
    const a = document.createElement('a'); a.href = BX + id + '/'; a.target = '_blank'; a.rel = 'noopener'; a.textContent = t.textContent; td.replaceChild(a, t);
  });
  const runAll = () => {
    for (const [id, c] of Object.entries(CALC)) { try { RES[id] = {status: 'ok', data: c.fn(...c.inputs.map((n) => DS[n] || []))}; } catch (e) { console.error(id, e); RES[id] = {status: 'error', data: null}; } }
    document.querySelectorAll('[data-draw]').forEach((el) => { const f = DRAW[el.getAttribute('data-draw')]; if (f) { try { f(el); } catch (e) { console.error(e); } } });
    ON.forEach((f) => { try { f(); } catch (e) { console.error(e); } });
    linkDeals();
  };
  window.dash = {
    calc: (id, c) => { CALC[id] = c; },
    data: (id) => id in RES ? RES[id] : id in DS ? {status: 'ok', data: DS[id]} : {status: 'loading', data: null},
    draw: (name, fn) => { if (fn) DRAW[name] = fn; else { document.querySelectorAll('[data-draw="' + name + '"]').forEach((el) => DRAW[name] && DRAW[name](el)); linkDeals(); } },
    params: () => params,
    setParams: (p) => { Object.assign(params, p); runAll(); },
    onData: (fn) => { ON.push(fn); },
    colors: ['#3b6fb6', '#d9822b', '#2f9e8f', '#b5476b', '#7a5cc4', '#8a8a3d'],
  };
  const GOALS = {'2026-11': 100000, '2026-12': 500000};
  const goalOf = () => GOALS[params.month || '2026-12'] || 0;
  const netOf = () => { const r = RES.money; return r && r.status === 'ok' && r.data[0] ? r.data[0].net : null; };
  DRAW.goalPct = (el) => { const g = goalOf(), n = netOf(); el.textContent = g && n != null ? (Math.round(Math.max(0, n) / g * 1000) / 10).toString().replace('.', ',') + '% цели' : ''; };
  DRAW.goalBar = (el) => { const g = goalOf(), n = netOf(); el.hidden = !(g && n != null); el.replaceChildren(); if (g && n != null) { const i = document.createElement('i'); i.style.width = Math.max(0, Math.min(100, n / g * 100)) + '%'; el.append(i); } };
  window.__start = async () => {
    await Promise.all(FILES.map(async (id) => { try { const r = await fetch('data/' + id + '.csv', {cache: 'no-store'}); DS[id] = r.ok ? parseCSV(await r.text()) : []; } catch { DS[id] = []; } }));
    const ms = [...new Set([...DS.item_daily, ...DS.sales].map((r) => String(r.date || r.money_date || '').slice(0, 7)).filter(Boolean))].sort();
    params.month = ms[ms.length - 1] || '2026-12';
    document.querySelectorAll('#monthSel').forEach((s) => { s.value = params.month; });
    document.getElementById('loading').hidden = true; document.getElementById('app').hidden = false;
    runAll();
    let t; new ResizeObserver(() => { clearTimeout(t); t = setTimeout(() => ['dViews', 'dCont', 'dFav', 'pieSpend', 'pieCont', 'pieSales', 'piePipe'].forEach((n) => dash.draw(n)), 150); }).observe(document.getElementById('app'));
  };
}
</script>
'''

TAIL = '''
</div>
<p class="foot">Данные: API Авито, Битрикс24 (воронка 44), реестр продаж РОПа. Обновляется в 16:40 и 22:00 МСК. Клик по сделке открывает её в Битрикс24 (нужен доступ).</p>
</div>
<script>window.__start();addEventListener('pageshow',()=>{const s=document.getElementById('dashSel');if(s)s.value=s.querySelector('[selected]').value;});</script>
</body>
</html>
'''

# Какие наборы данных нужны странице: всё из inputs: [...] в dash.calc и из ok('...') / dash.data('...').
names = set()
for block in re.findall(r"inputs:\s*\[([^\]]*)\]", page):
    names.update(re.findall(r"'([A-Za-z0-9_]+)'", block))
names.update(re.findall(r"(?:ok|dash\.data)\('([A-Za-z0-9_]+)'\)", page))
calcs = set(re.findall(r"dash\.calc\('([A-Za-z0-9_]+)'", page))
files = sorted((names - calcs) | {'stamp'})
SHIM = SHIM.replace('__FILES__', '[' + ', '.join("'" + n + "'" for n in files) + ']')
missing = [n for n in files if not (ROOT / 'data' / (n + '.csv')).exists()]
print('наборы:', ', '.join(files))
if missing:
    print('нет файлов в data/:', ', '.join(missing))

(ROOT / 'index.html').write_text(HEAD + SHIM + page + TAIL, encoding='utf-8')
print('index.html собран:', len(HEAD + SHIM + page + TAIL), 'символов')
