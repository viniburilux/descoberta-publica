#!/usr/bin/env python3
"""Gera a edicao publica estatica da Descoberta Publica (GitHub Pages).
Entrada: fichas editoriais aprovadas (status Publicada) em fichas/editorial/.
Saida: index.html autossuficiente ao lado deste script (mapa embutido a partir de fontes/mapa-credito.b64).
Deterministico: mesma entrada, mesmo bytes."""
import re, os, json, html, glob, shutil, sys

BASE = os.path.dirname(os.path.abspath(__file__))
EDITORIAL_DIR = os.path.join(BASE, "fontes")
OUT = os.path.join(BASE, "index.html")
LABEL_RE = re.compile(r"\*\*([^*]+?):\*\*")

def parse_ficha(text):
    m = re.search(r"^#\s+(.+)$", text, re.M)
    title = m.group(1).strip() if m else "Sem titulo"
    fields, matches = {}, list(LABEL_RE.finditer(text))
    for i, mm in enumerate(matches):
        label = mm.group(1).strip().lower()
        end = matches[i+1].start() if i+1 < len(matches) else len(text)
        fields[label] = text[mm.end():end].strip()
    def get(*names):
        for n in names:
            if n in fields and fields[n]: return fields[n]
        return ""
    return title, get

def bullets(txt):
    return [re.sub(r"^-\s*", "", l).strip() for l in txt.strip().splitlines() if l.strip()]

def parse_ap(txt):
    c = {}
    for line in txt.strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1); c[k.strip().lower()] = v.strip()
    return c

def parse_chart(txt):
    out = []
    for part in txt.split(";"):
        part = part.strip()
        if not part or "=" not in part: continue
        label, rest = part.split("=", 1)
        value, vlabel = (rest.split("|", 1) + [rest])[:2] if "|" in rest else (rest, rest)
        out.append({"label": label.strip(), "value": float(value.strip()), "valueLabel": vlabel.strip()})
    return out

def parse_linhas(txt):
    rows = []
    for part in txt.split(";"):
        c = [x.strip() for x in part.split("|")]
        if len(c) >= 3: rows.append({"name": c[0], "detail": c[1], "value": c[2]})
    return rows

def parse_fontes(txt):
    out = []
    for b in bullets(txt):
        m = re.search(r"(https?://\S+)", b)
        if m: out.append({"label": b[:m.start()].strip().rstrip(":").strip(), "href": m.group(1)})
    return out

stories = []
for path in sorted(glob.glob(os.path.join(EDITORIAL_DIR, "*.md"))):
    text = open(path).read()
    title, get = parse_ficha(text)
    status = get("status de aprovação", "status aprovação")
    if "publicad" not in status.lower() and "aprovad" not in status.lower():
        continue  # regra da casa: so entra o aprovado/publicado
    ap = parse_ap(get("apresentação"))
    stories.append({
        "slug": get("rota"), "editoria": get("editoria"), "manchete": get("manchete"),
        "descoberta": " ".join(get("descoberta em 1 frase").split()),
        "porque": " ".join(get("por que interessa").split()),
        "virada": get("virada"), "numeros": bullets(get("números")),
        "chave": ap.get("chave", ""), "destaque": ap.get("destaque") == "sim",
        "visual": ap.get("visual", ""), "chartLabel": ap.get("grafico-label", ""),
        "chart": parse_chart(ap.get("grafico", "")) or None,
        "chartBars": parse_chart(ap.get("grafico-barras", "")) or None,
        "linhas": parse_linhas(ap.get("linhas", "")) or None,
        "fontes": parse_fontes(get("fontes")),
    })

# dedupe por rota (idempotente)
seen, dedup = set(), []
for s in stories:
    if s["slug"] and s["slug"] not in seen:
        seen.add(s["slug"]); dedup.append(s)
stories = dedup
desks = []
for s in stories:
    if s["editoria"] not in desks: desks.append(s["editoria"])

DATA = {"stories": stories, "desks": desks, "gerada": "15 de dezembro de 2026"}

CSS = """
:root{--ink:#141114;--ink2:#57515a;--hair:#e5e1e4;--acc:#d63c1e;--paper:#faf8f6;--dark:#141114;}
*{margin:0;padding:0;box-sizing:border-box}
body{background:var(--paper);color:var(--ink);font:16px/1.6 system-ui,-apple-system,sans-serif;-webkit-font-smoothing:antialiased}
.wrap{max-width:780px;margin:0 auto;padding:0 20px}
.serif{font-family:Georgia,'Times New Roman',serif}
.mono{font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace;font-variant-numeric:tabular-nums}
header.mast{background:var(--dark);color:#fff;padding:20px 0 16px}
header.mast .wrap{display:flex;flex-wrap:wrap;align-items:flex-end;gap:12px}
.brand{font-family:Georgia,serif;font-size:30px;line-height:.95;letter-spacing:-.01em;font-weight:700}
.brand small{display:block;font-family:ui-monospace,monospace;font-size:10px;letter-spacing:.28em;font-weight:400;color:#b7adb2;margin-top:6px}
.mast-right{margin-left:auto;text-align:right;font-family:ui-monospace,monospace;font-size:11px;color:#b7adb2;line-height:1.5}
.tape{border-bottom:1px solid var(--hair);background:#fff;padding:9px 0;font-family:ui-monospace,monospace;font-size:12px;line-height:1.7;color:var(--ink2)}
.tape b{color:var(--acc);font-weight:700}
.eyebrow{font-family:ui-monospace,monospace;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--acc);margin:38px 0 12px;padding-top:14px;border-top:2px solid var(--ink)}
.eyebrow:first-of-type{border-top:none;padding-top:0}
.hero{display:block;text-decoration:none;background:var(--dark);color:#fff;border-radius:4px;padding:30px 26px;margin-bottom:8px}
.hero .kick{font-family:ui-monospace,monospace;font-size:11px;letter-spacing:.18em;color:#ff8b6d;text-transform:uppercase}
.hero h2{font-size:34px;line-height:1.08;letter-spacing:-.02em;font-weight:700;margin-top:10px}
.bignums{display:flex;flex-wrap:wrap;gap:26px;margin-top:20px;padding-top:18px;border-top:1px solid #3a333a}
.bignums .v{font-family:ui-monospace,monospace;font-size:26px;font-weight:700;letter-spacing:-.02em}
.bignums .l{font-family:ui-monospace,monospace;font-size:10px;letter-spacing:.12em;color:#b7adb2;text-transform:uppercase;margin-top:2px}
.bignums .vs{align-self:center;color:#ff8b6d;font-family:ui-monospace,monospace;font-size:13px}
.hero .dek{margin-top:16px;color:#d8d2d6;font-size:15px}
.hero .virada{margin-top:10px;font-weight:600;color:#fff}
.hero .cta{display:inline-block;margin-top:18px;color:#ff8b6d;font-weight:700;font-size:13px;font-family:ui-monospace,monospace;letter-spacing:.08em;text-transform:uppercase}
.card{display:flex;flex-wrap:wrap;gap:14px;padding:20px 0;border-top:1px solid var(--hair);text-decoration:none;color:inherit}
.card .n{color:var(--acc);font-weight:700;font-family:ui-monospace,monospace}
.card .t{font-family:Georgia,serif;font-weight:700;font-size:19px;line-height:1.25}
.card .d{color:var(--ink2);font-size:14px;margin-top:4px}
.card .k{margin-left:auto;color:var(--ink);font-weight:700;font-size:13px;text-align:right;max-width:40%;font-family:ui-monospace,monospace}
.mapa{width:100%;border-radius:4px;border:1px solid var(--hair);display:block}
.caption{font-family:ui-monospace,monospace;font-size:11px;color:var(--ink2);margin:8px 0 4px}
footer{border-top:2px solid var(--ink);margin-top:48px;padding:24px 0 44px;color:var(--ink2);font-size:13px}
footer a{color:var(--acc);font-weight:700;text-decoration:none}
article h2{font-family:Georgia,serif;font-size:36px;line-height:1.1;letter-spacing:-.02em;font-weight:700;margin:6px 0 4px}
.chave{color:var(--acc);font-weight:700;font-size:14px;margin:10px 0 22px;font-family:ui-monospace,monospace}
.lede{font-size:19px;line-height:1.55;margin:16px 0;font-family:Georgia,serif}
.body{margin:14px 0}
blockquote{border-left:3px solid var(--acc);padding:12px 0 12px 18px;font-family:Georgia,serif;font-weight:700;font-size:20px;line-height:1.4;margin:28px 0}
.chart{background:#fff;border:1px solid var(--hair);border-radius:4px;padding:20px;margin:24px 0}
.chart .clabel{font-family:ui-monospace,monospace;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink2);margin-bottom:14px}
.barrow{margin:12px 0}
.barrow .bl{font-size:13px;color:var(--ink2)}
.barrow .track{background:#efeae9;border-radius:2px;height:20px;margin-top:4px}
.barrow .fill{background:var(--dark);border-radius:2px;height:20px;min-width:3px}
.barrow:first-of-type .fill{background:var(--acc)}
.barrow .bv{font-family:ui-monospace,monospace;font-size:13px;font-weight:700;margin-top:3px}
.nums{margin:18px 0;padding-left:20px}
.nums li{margin:7px 0}
.fontes a{display:block;color:var(--ink);font-weight:600;margin:10px 0;text-decoration:underline;text-decoration-color:var(--hair);text-underline-offset:3px}
.voltar{display:inline-block;margin:26px 0 10px;padding:9px 16px;border:1px solid var(--ink);border-radius:2px;color:var(--ink);text-decoration:none;font-size:13px;font-family:ui-monospace,monospace;text-transform:uppercase;letter-spacing:.08em}
.voltar:hover{background:var(--dark);color:#fff}
.cnote{font-family:ui-monospace,monospace;font-size:11px;color:var(--ink2);margin-top:10px}
@media (max-width:480px){.hero h2{font-size:27px}.bignums .vs{flex:1 1 100%;text-align:center;margin:-8px 0}article h2{font-size:29px}.card .k{flex:1 1 100%;max-width:100%;margin-left:0;text-align:left;font-size:14px}.bignums .v{font-size:22px}}
"""

JS = """
const DATA = __DATA__;
const $ = (s)=>document.querySelector(s);
const esc = (s)=>{const d=document.createElement('div');d.textContent=s;return d.innerHTML};
function barChart(items){
  const max = Math.max(...items.map(i=>i.value));
  const clamped = items.some(i=>i.value>0 && i.value/max < 0.02);
  return '<div class="chart">' + items.map(i=>{
    const w = Math.max(i.value/max*100, 0.4);
    return `<div class="barrow"><div class="bl">${esc(i.label)}</div><div class="track"><div class="fill" style="width:${w}%"></div></div><div class="bv">${esc(i.valueLabel)}</div></div>`;
  }).join('') + (clamped ? '<div class="cnote">Barras proporcionais ao maior valor. Valores muito menores aparecem como traço mínimo, só para ficar visíveis; o número ao lado é o valor.</div>' : '') + '</div>';
}
function storyPage(s){
  let h = `<div class="eyebrow">${esc(s.editoria)}</div><article><h2 class="serif">${esc(s.manchete)}</h2><div class="chave">${esc(s.chave)}</div><p class="lede">${esc(s.descoberta)}</p><p class="body">${esc(s.porque)}</p><blockquote>${esc(s.virada)}</blockquote>`;
  if(s.visual==='mapa') h += `<img class="mapa" src="mapa-credito.png" alt="Mapa do Brasil colorido por municipio segundo o credito rural publico territorializado em 2023"><p class="caption">Captura do mapa interativo O Dinheiro e o Territorio, 15 de dezembro de 2026.</p>`;
  if(s.chart) h += `<div class="eyebrow">O contraste</div><div class="chart"><div class="clabel">${esc(s.chartLabel)}</div>${barChart(s.chart)}</div>`;
  if(s.chartBars) h += `<div class="eyebrow">O ranking</div><div class="chart"><div class="clabel">${esc(s.chartLabel)}</div>${barChart(s.chartBars)}</div>`;
  if(s.linhas) h += '<div class="eyebrow">Um por um</div>' + s.linhas.map(l=>`<div class="card"><div><div class="t">${esc(l.name)}</div><div class="d">${esc(l.detail)}</div></div><div class="k">${esc(l.value)}</div></div>`).join('');
  h += `<div class="eyebrow">Conferencia</div><ul class="nums">${s.numeros.map(n=>`<li>${esc(n)}</li>`).join('')}</ul>`;
  h += `<div class="eyebrow">Fontes</div><div class="fontes">${s.fontes.map(f=>`<a href="${esc(f.href)}" target="_blank" rel="noopener">${esc(f.label)}</a>`).join('')}</div>`;
  h += `<a class="voltar" href="#/">Voltar para a capa</a></article>`;
  return h;
}
function capa(){
  const dest = DATA.stories.find(s=>s.destaque) || DATA.stories[0];
  const nums = (dest.chart || []).slice(0, 2);
  const big = nums.length === 2 ? `<div class="bignums"><div><div class="v">${esc(nums[0].valueLabel)}</div><div class="l">${esc(nums[0].label)}</div></div><div class="vs">×</div><div><div class="v">${esc(nums[1].valueLabel)}</div><div class="l">${esc(nums[1].label)}</div></div></div>` : '';
  let h = `<div class="eyebrow">Manchete do dia</div><a class="hero" href="#/historia/${dest.slug}"><span class="kick">${esc(dest.editoria)}</span><h2>${esc(dest.manchete)}</h2>${big}<p class="dek">${esc(dest.descoberta)}</p><p class="virada">${esc(dest.virada)}</p><span class="cta">Ler a história</span></a>`;
  h += `<div class="eyebrow">Cena interativa</div><a class="card" href="../cenas/urucui-una/"><span class="n">01</span><span><span class="t">Onde olhar primeiro em Uruçuí-Una?</span><span class="d" style="display:block">Percorra a investigação no relevo: compare imagens e radar, cruze os alertas do INPE e decida onde monitorar primeiro.</span></span><span class="k">PIAUÍ / 2019–2026</span></a>`;
  for(const desk of DATA.desks){
    const items = DATA.stories.filter(s=>s.editoria===desk && s.slug!==dest.slug);
    if(!items.length) continue;
    h += `<div class="eyebrow">${esc(desk)}</div>`;
    if(desk==='Dinheiro e território') h += `<img class="mapa" src="mapa-credito.png" alt="Mapa do Brasil colorido por municipio segundo o credito rural publico territorializado em 2023"><p class="caption">Captura do mapa interativo O Dinheiro e o Territorio.</p>`;
    h += items.map((s,i)=>`<a class="card" href="#/historia/${s.slug}"><span class="n">${i+1}</span><span><span class="t">${esc(s.manchete)}</span><span class="d" style="display:block">${esc(s.descoberta)}</span></span><span class="k">${esc(s.chave)}</span></a>`).join('');
  }
  return h;
}
function route(){
  const m = location.hash.match(/^#\\/historia\\/(.+)$/);
  const s = m && DATA.stories.find(x=>x.slug===m[1]);
  $('#app').innerHTML = s ? storyPage(s) : capa();
  window.scrollTo(0,0);
}
window.addEventListener('hashchange', route);
route();
"""

page = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Descoberta Pública</title>
<meta name="description" content="Todo dia o Brasil publica números que quase ninguém lê. A Descoberta Pública lê, cruza e devolve em história.">
<style>{CSS}</style>
</head>
<body>
<header class="mast"><div class="wrap"><div class="brand">DESCOBERTA PÚBLICA<small>DADOS PÚBLICOS, LIDOS</small></div><div class="mast-right"><span>Edição de {DATA['gerada']}</span><br><span>Edição 01</span></div></div></header><div class="tape"><div class="wrap"><b>R$ 90.000.000.000</b> no estimado × <b>R$ 300.000</b> no homologado, mesmo registro &nbsp;·&nbsp; <b>R$ 35,8 bi</b> × <b>R$ 35,8 mi</b> × <b>R$ 35,8 mil</b>, o mesmo circo &nbsp;·&nbsp; <b>R$ 112,13 bi</b> de crédito rural por <b>5.380</b> municípios, pelo imóvel vinculado</div></div>
<main class="wrap" id="app"></main>
<footer><div class="wrap">Descoberta Pública é uma iniciativa aberta de leitura de informação pública brasileira. Cada matéria traz o link da fonte pública. Dados, método e acervo: <a href="https://github.com/viniburilux/descoberta-publica">github.com/viniburilux/descoberta-publica</a></div></footer>
<script>{JS.replace('__DATA__', json.dumps(DATA, ensure_ascii=False))}</script>
</body>
</html>
"""
b64_path = os.path.join(EDITORIAL_DIR, "mapa-credito.b64")
if os.path.exists(b64_path):
    b64 = open(b64_path).read().strip()
    page = page.replace('src="mapa-credito.png"', 'src="${MAPA_DATA}"')
    page = page.replace("const DATA = ", "const MAPA_DATA = \"data:image/jpeg;base64," + b64 + "\";\nconst DATA = ", 1)
open(OUT, "w").write(page)
print("OK", OUT, len(page), "bytes,", len(stories), "historias:", [s["slug"] for s in stories])
