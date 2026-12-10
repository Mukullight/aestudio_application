"""Builds cv/cover_letter.html from the cover letter on the site (docs/about_me/me.md).

Print it to PDF with headless Chrome, from the cv/ folder:
  google-chrome --headless=new --disable-gpu --no-sandbox --no-pdf-header-footer \
    --virtual-time-budget=8000 --print-to-pdf=$PWD/Mukul_Namagiri_Cover_Letter.pdf \
    "file://$PWD/cover_letter.html"
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE.parent / 'docs/about_me/me.md').read_text()

letter = re.search(r'<article class="letter reveal">(.*?)</article>', src, re.S).group(1)
letter = re.sub(r'\s*<p class="letter-meta">.*?</p>', '', letter, count=1, flags=re.S)
letter = re.sub(r'\s*<div class="actions">.*?</div>', '', letter, flags=re.S)
letter = letter.replace('are all on this site.', 'are all on my portfolio.')

# page break after the first of the three problems
i = letter.index('<li>', letter.index('<ol class="letter-list">') + 30)
i = letter.index('<li>', i + 4)
letter1 = letter[:i].rstrip() + '\n      </ol>'
letter2 = '      <ol class="letter-list" style="counter-reset: r 1">\n        ' + letter[i:].lstrip()

risks = re.findall(r'<figure class="risk-card[^"]*"[^>]*>(.*?)</figure>', src, re.S)
risk_html = '\n'.join(
    '<div class="risk">' + re.sub(r'<ul class="chips">.*?</ul>', '', r, flags=re.S) + '</div>' for r in risks)

PORTFOLIO = 'https://mukullight.github.io/aestudio_application/'

html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Mukul Namagiri — Cover letter for AE Studio</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Host+Grotesk:ital,wght@0,300..800;1,300..800&family=Funnel+Display:wght@300;400;500;700&display=swap" rel="stylesheet">
<style>
  @page {{ size: A4; margin: 0; }}
  :root {{
    --bg: #0E0E10; --card: #17171A; --fg: #FFFFFF; --text: rgba(255,255,255,.84); --muted: rgba(255,255,255,.56);
    --paper: #ECEAE5; --ink: #0E0E10; --orange: #FF3C00; --orange-soft: #FF5A2B;
    --rule: rgba(255,255,255,.11); --rule-strong: rgba(255,255,255,.24);
    --display: "Funnel Display", "Host Grotesk", sans-serif; --px: 18mm;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  .page {{ width: 210mm; height: 297mm; position: relative; overflow: hidden; background: var(--bg); display: flex; flex-direction: column; break-after: page; }}
  .page::after {{ content: ""; position: absolute; bottom: -110mm; left: -80mm; width: 170mm; height: 170mm; background: radial-gradient(circle, rgba(255,60,0,.10), rgba(255,60,0,0) 70%); pointer-events: none; }}
  .page > * {{ position: relative; z-index: 1; }}
  .strip.p2 {{ padding: 8mm var(--px) 0; }}
  main.p2 {{ padding-top: 7mm; }}
  html {{ background: var(--bg); -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
  body {{ font-family: "Host Grotesk", Helvetica, Arial, sans-serif; color: var(--fg); background: var(--bg); -webkit-font-smoothing: antialiased; }}
  a {{ color: inherit; text-decoration: none; }}
  .glow {{ position: absolute; top: -95mm; right: -60mm; width: 175mm; height: 175mm; background: radial-gradient(circle, rgba(255,60,0,.30), rgba(255,60,0,0) 70%); pointer-events: none; }}
  header {{ position: relative; overflow: hidden; padding: 8mm var(--px) 0; }}
  .strip {{ display: flex; align-items: center; gap: 3mm; font-size: 7pt; color: var(--muted); position: relative; }}
  .brand {{ display: inline-grid; place-items: center; width: 7.5mm; height: 7.5mm; background: var(--paper); color: var(--ink); font-family: var(--display); font-weight: 700; font-size: 7pt; border-radius: 1px; position: relative; overflow: hidden; }}
  .brand::after {{ content: ""; position: absolute; right: 0; bottom: 0; width: 2.2mm; height: 2.6mm; background: var(--orange); clip-path: polygon(100% 0, 100% 100%, 0 100%); }}
  .strip .lbl {{ font-weight: 500; color: var(--fg); font-size: 7.6pt; }}
  .strip .for {{ margin-left: auto; color: var(--orange-soft); font-weight: 500; font-size: 7.6pt; }}
  .tri {{ display: inline-block; width: 2.6mm; height: 3mm; background: var(--orange); clip-path: polygon(100% 0, 100% 100%, 0 100%); }}
  .eyebrow {{ display: flex; align-items: center; gap: 2mm; font-size: 8pt; font-weight: 500; color: var(--orange-soft); margin-top: 9mm; position: relative; }}
  h1 {{ font-size: 40pt; line-height: .92; letter-spacing: -.035em; font-weight: 500; margin-top: 3mm; position: relative; }}
  h1 em {{ font-style: normal; color: var(--orange); }}
  .contact {{ display: grid; grid-template-columns: 1.35fr 1fr 1.1fr 1.2fr; margin-top: 6mm; border-top: 1px solid var(--rule-strong); position: relative; }}
  .contact > * {{ padding: 2.6mm 3mm 0 0; display: flex; flex-direction: column; gap: 1mm; }}
  .contact > * + * {{ padding-left: 3mm; border-left: 1px solid var(--rule); }}
  .label {{ font-size: 5.8pt; letter-spacing: .1em; text-transform: uppercase; font-weight: 700; color: var(--muted); }}
  .contact b {{ font-size: 8.2pt; font-weight: 600; }}
  .contact a b {{ border-bottom: 1px solid var(--orange); padding-bottom: .3mm; width: fit-content; }}

  main {{ padding: 9mm var(--px) 0; }}
  .meta {{ font-size: 6.8pt; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); margin-bottom: 6mm; }}
  main p, main li {{ font-size: 9.6pt; line-height: 1.62; color: var(--text); text-wrap: pretty; orphans: 3; widows: 3; }}
  main p {{ margin-bottom: 3.6mm; }}
  main p:first-child {{ color: var(--fg); }}
  main strong {{ color: var(--fg); font-weight: 600; }}
  ol.letter-list {{ margin: 0 0 4mm; padding: 0; list-style: none; counter-reset: r; }}
  ol.letter-list li {{ counter-increment: r; position: relative; padding: 2.6mm 0 2.6mm 11mm; border-top: 1px solid var(--rule); break-inside: avoid; }}
  ol.letter-list li:last-child {{ border-bottom: 1px solid var(--rule); }}
  ol.letter-list li::before {{ content: counter(r, decimal-leading-zero); position: absolute; left: 0; top: 2.9mm; font-family: var(--display); font-size: 8pt; color: var(--orange-soft); }}
  .letter-sign {{ margin-top: 6mm; }}
  .letter-sign strong {{ font-family: var(--display); font-size: 13pt; font-weight: 500; letter-spacing: -.02em; }}

  .risks {{ margin: 8mm var(--px) 0; break-inside: avoid; }}
  .risks h2 {{ font-size: 13pt; font-weight: 500; letter-spacing: -.02em; padding-bottom: 2mm; border-bottom: 1px solid var(--rule-strong); margin-bottom: 3mm; display: flex; align-items: center; gap: 2mm; }}
  .risk-row {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; }}
  .risk {{ background: var(--card); border: 1px solid var(--rule); border-radius: 1px; }}
  .risk-art {{ padding: 2mm; border-bottom: 1px solid var(--rule); }}
  .risk-art svg {{ display: block; width: 100%; height: auto; }}
  .risk figcaption {{ padding: 2.4mm 3mm 3mm; display: flex; flex-direction: column; gap: 1mm; }}
  .risk-no {{ font-family: var(--display); font-size: 7pt; color: var(--orange-soft); }}
  .risk h3 {{ font-size: 8.4pt; font-weight: 600; line-height: 1.25; }}
  .foot {{ margin-top: auto !important; margin-bottom: 6mm !important; display: flex; justify-content: space-between; align-items: center; margin: 8mm var(--px) 0; padding-top: 2.4mm; border-top: 1px solid var(--rule); font-size: 6.6pt; color: var(--muted); }}
  .foot .word {{ font-family: var(--display); font-weight: 500; font-size: 9pt; color: var(--fg); }}
  .foot .word span {{ color: var(--orange); }}
</style>
</head>
<body>
<section class="page">
<header>
  <div class="glow"></div>
  <div class="strip"><span class="brand">MN</span><span>✕</span><span class="lbl">Cover Letter</span><span class="for">Prepared for AE Studio</span></div>
  <p class="eyebrow"><span class="tri"></span>To the team at AE Studio</p>
  <h1>Mukul<br>Namagiri<em>.</em></h1>
  <div class="contact">
    <a href="mailto:mukul.namagiri.pm@gmail.com"><span class="label">Email:</span><b>mukul.namagiri.pm@gmail.com</b></a>
    <div><span class="label">Mobile:</span><b>+91-9550121741</b></div>
    <a href="https://github.com/mukullight"><span class="label">Github:</span><b>github.com/mukullight</b></a>
    <a href="{PORTFOLIO}"><span class="label">Portfolio:</span><b>mukullight.github.io/aestudio_application</b></a>
  </div>
</header>
<main>
  <p class="meta">10 December 2026</p>
{letter1}
</main>
<footer class="foot"><span class="word">Mukul Namagiri<span>.</span></span><span>01 / 02</span></footer>
</section>
<section class="page">
<div class="strip p2"><span class="brand">MN</span><span>✕</span><span class="lbl">Cover Letter</span><span class="for">Prepared for AE Studio</span></div>
<main class="p2">
{letter2}
</main>
<section class="risks">
  <h2><span class="tri"></span>The three risks I worry about most</h2>
  <div class="risk-row">
{risk_html}
  </div>
</section>
<footer class="foot"><span class="word">Mukul Namagiri<span>.</span></span><a href="{PORTFOLIO}">{PORTFOLIO}</a><span>02 / 02</span></footer>
</section>
</body>
</html>
'''
(HERE / 'cover_letter.html').write_text(html)
print('wrote', HERE / 'cover_letter.html')
