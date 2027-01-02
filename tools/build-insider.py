#!/usr/bin/env python3
"""Builds the trainer 20% off campaign from tools/insider-trainers.json.

    pip install segno
    python3 tools/build-insider.py

Only trainers marked "live": true get anything, so no link, card or email can promise a
discount Arketa won't give. For each one it writes:
  insider/trainers.js               the codes /insider and /insider/share accept
  insider/cards/CODE.jpg            1080x1350 card to text or email
  insider/cards/CODE-qr.svg         QR code for the share page
  insider/kit/print/CODE-card.pdf   3.5x2 in business card, front and back, 0.125 in bleed
  emails/insider/CODE.html          email from the trainer
  insider/kit/trainer-links.csv     every trainer's links in one sheet
plus insider/img/og.jpg. Files for codes no longer live are removed.
"""
import html, json, pathlib, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor

import segno

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
LINK = 'https://oakcliffpilates.com/insider?code='
FONTS = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Khand:wght@600;700&'
         'family=Montserrat:wght@400;600;700&display=block">')
FOIL = ('background:linear-gradient(100deg,#8E6B2A 0%,#C9A24A 20%,#FAE19D 45%,#C9A24A 72%,#8E6B2A 100%);'
        '-webkit-background-clip:text;background-clip:text;color:transparent')
# name, where, regular, with 20% off
PLANS = [("I'm Obsessed: all 3 studios", '$229', '$183.20'),
         ('One studio: Bishop Arts, Uptown or Lower Greenville', '$199', '$159.20'),
         ('Unlimited Couples: 2 people, all 3 studios', '$419', '$335.20')]


def chrome(*args):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    '--virtual-time-budget=8000', *args], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def shot(doc, w, h, out, tmp):
    src, png = tmp / 'a.html', tmp / 'a.png'
    src.write_text(doc)
    chrome(f'--window-size={w},{h}', f'--screenshot={png}', src.as_uri())
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '86', str(png), '--out', str(out)],
                   check=True, stdout=subprocess.DEVNULL)


def qr(code):
    return segno.make(LINK + code, error='m', micro=False)


def fit(name, big, chars):
    """Headline size that keeps a long name on one line."""
    return big if len(name) <= chars else int(big * chars / len(name))


def digital(t):
    n = html.escape(t['name'])
    hero, logo = (ROOT / 'insider/img/hero.jpg').as_uri(), (ROOT / 'img/OCP-Logo.png').as_uri()
    return f'''<!DOCTYPE html><meta charset="utf-8">{FONTS}<style>*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1350px;background:#0B0B0B;color:#F4EFE6;font-family:Montserrat;overflow:hidden}}
.p{{height:640px;background:url({hero}) 50% 62%/cover}}
.b{{padding:44px 72px 0}}h1{{font:700 {fit(n, 150, 7)}px/.86 Khand;text-transform:uppercase;letter-spacing:-.015em}}
h1 b{{display:block;font-size:196px;{FOIL}}}p{{font-size:34px;line-height:1.45;margin-top:20px;max-width:900px}}
.f{{position:absolute;left:72px;right:72px;bottom:64px;display:flex;justify-content:space-between;align-items:center}}
.c{{border:2px dashed #C9A24A;padding:20px 30px 12px;font:700 62px/1 Khand;letter-spacing:.04em;color:#E9C977}}
.f img{{width:112px}}.u{{font-size:28px;color:#E4DDD0}}</style><div class="p"></div><div class="b"><h1>{n} got you<b>20% off</b></h1>
<p>Your first 3 months of unlimited Pilates, as a gift from your trainer.</p></div>
<div class="f"><span class="c">{t['code']}</span><span class="u">oakcliffpilates.com/insider</span><img src="{logo}"></div>'''


def og():
    hero = (ROOT / 'insider/img/hero.jpg').as_uri()
    return f'''<!DOCTYPE html><meta charset="utf-8">{FONTS}<style>*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:630px;background:#0B0B0B;color:#F4EFE6;display:flex;overflow:hidden}}
div{{flex:1;padding:0 0 0 72px;display:flex;flex-direction:column;justify-content:center}}
h1{{font:700 132px/.84 Khand;text-transform:uppercase;letter-spacing:-.015em}}h1 b{{{FOIL}}}
p{{font:400 28px/1.45 Montserrat;margin-top:26px;max-width:520px}}i{{width:450px;background:url({hero}) 62% 62%/cover}}</style>
<div><h1>A gift from your <b>trainer</b></h1><p>20% off your first 3 months of unlimited Pilates at Oak Cliff Pilates.</p></div><i></i>'''


def print_card(t):
    """Two 3.75x2.25 in pages: 3.5x2 in trim plus 0.125 in bleed. Text stays 0.25 in inside the page edge."""
    n, logo = html.escape(t['name']), (ROOT / 'img/OCP-Logo.png').as_uri()
    code_svg = qr(t['code']).svg_inline(border=0, dark='#0B0B0B', light=None, omitsize=True)
    return f'''<!DOCTYPE html><meta charset="utf-8">{FONTS}<style>@page{{size:3.75in 2.25in;margin:0}}*{{box-sizing:border-box;margin:0}}
body{{-webkit-print-color-adjust:exact;print-color-adjust:exact;font-family:Montserrat}}
section{{position:relative;width:3.75in;height:2.25in;overflow:hidden;padding:.3in;break-after:page}}section:last-child{{break-after:auto}}
.a{{background:#0B0B0B;color:#F4EFE6}}.a h1{{font:700 {fit(n, 31, 8)}pt/.88 Khand;text-transform:uppercase;letter-spacing:-.01em}}
.a h1 b{{display:block;font-size:50pt;color:#C9A24A}}.a p{{position:absolute;left:.3in;bottom:.3in;font-size:7.5pt;line-height:1.45;width:2.2in}}
.a img{{position:absolute;right:.3in;bottom:.3in;width:.55in}}
.z{{background:#F4EFE6;color:#0B0B0B;display:flex;gap:.22in;align-items:center}}.z .q{{width:1.3in;flex:none}}.z svg{{display:block;width:100%}}
.z p{{font-size:7.5pt;line-height:1.45}}.z .k{{font:700 20pt/1 Khand;letter-spacing:.03em;margin:.05in 0 .03in}}
.z .l{{margin-top:.1in;font-size:6.5pt}}.w{{display:block;border-bottom:.75pt solid #0B0B0B;height:.2in;font-size:7.5pt;margin-bottom:.1in}}</style>
<section class="a"><h1>{n} got you<b>20% off</b></h1><p>Your first 3 months of unlimited Pilates at Oak Cliff Pilates.</p><img src="{logo}"></section>
<section class="z"><div class="q">{code_svg}</div><div><span class="w">For</span><p>Scan to open your gift. The code is already applied.</p>
<p class="k">{t['code']}</p><p>oakcliffpilates.com/insider</p><p class="l">20% off the first 3 months of any 3&#8209;month commitment unlimited plan. Regular rate after that.</p></div></section>'''


def email(t):
    n, url = html.escape(t['name']), LINK + t['code']
    font = "font-family:Montserrat,'Helvetica Neue',Helvetica,Arial,sans-serif"
    rows = ''.join(f'''<tr><td style="padding:14px 12px 14px 0;border-bottom:1px solid #E6E1D6;{font};font-size:15px;line-height:22px;color:#0B0B0B">{html.escape(a)}</td>
<td align="right" style="padding:14px 0;border-bottom:1px solid #E6E1D6;{font};font-size:15px;line-height:22px;color:#0B0B0B;white-space:nowrap"><span style="color:#6B6658;text-decoration:line-through">{b}</span>&nbsp; <strong>{c}</strong>/mo</td></tr>''' for a, b, c in PLANS)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<meta name="robots" content="noindex">
<title>A gift from {n}: 20% off unlimited</title>
<!-- Subject: A gift from {n}: 20% off unlimited
     Merge tags are Arketa's. Built by tools/build-insider.py. -->
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;700&display=swap" rel="stylesheet">
<style>
  body{{margin:0;padding:0;width:100%!important;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%}}
  table{{border-collapse:collapse;mso-table-lspace:0;mso-table-rspace:0}}
  @media only screen and (max-width:620px){{.container{{width:100%!important}}.px{{padding-left:24px!important;padding-right:24px!important}}}}
</style>
</head>
<body style="margin:0;padding:0;background:#FFFFFF" bgcolor="#FFFFFF">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#FFFFFF">Your first 3 months of unlimited Pilates, 20% off with {t['code']}.</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF">
<tr><td align="center">
<table role="presentation" class="container" width="560" cellpadding="0" cellspacing="0" border="0" style="width:560px;max-width:560px">
<tr><td class="px" style="padding:36px 40px 0"><a href="https://oakcliffpilates.com"><img src="https://lp.oakcliffpilates.com/emails/img/ocp-puck-192.png" width="64" height="64" alt="Oak Cliff Pilates" style="display:block;border:0"></a></td></tr>
<tr><td class="px" style="padding:32px 40px 0;{font};font-size:16px;line-height:27px;color:#0B0B0B">
<p style="margin:0 0 18px">Hey {{{{clientFirstName}}}},</p>
<p style="margin:0 0 18px">I wanted to give you a special gift: <strong>20% off your first 3 months of unlimited Pilates</strong>. I only get to share this with certain clients, and I thought of you.</p>
<p style="margin:0">Pick the option that fits you. My code, <strong>{t['code']}</strong>, is already applied when checkout opens.</p>
</td></tr>
<tr><td class="px" style="padding:22px 40px 0"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{rows}</table></td></tr>
<tr><td class="px" style="padding:28px 40px 0"><table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" bgcolor="#0B0B0B" style="background:#0B0B0B;border-radius:2px"><a href="{url}" style="display:inline-block;padding:16px 26px;{font};font-size:15px;line-height:18px;font-weight:700;color:#F4EFE6;text-decoration:none">Open my gift</a></td></tr></table></td></tr>
<tr><td class="px" style="padding:28px 40px 0;{font};font-size:16px;line-height:27px;color:#0B0B0B">
<p style="margin:0 0 18px">Not sure which one makes sense? Ask me at your next class.</p>
<p style="margin:0">See you on the reformer,<br><strong>{n}</strong><br><span style="font-size:14px;color:#6B6658">Oak Cliff Pilates</span></p>
</td></tr>
<tr><td class="px" style="padding:36px 40px 40px;{font};font-size:12px;line-height:18px;color:#6B6658">20% off the first 3 monthly payments of a 3-month commitment unlimited plan. After that, your membership continues month to month at the regular rate until you cancel.<br><br>Oak Cliff Pilates &middot; 196 W Davis St, Suite 140, Dallas, TX 75208<br><a href="{{{{unsubscribe}}}}" style="color:#6B6658">Unsubscribe</a></td></tr>
</table>
</td></tr>
</table>
</body>
</html>
'''


def build(t, tmp, cards, pdfs, mails):
    """One trainer's files. Runs in parallel, so each gets its own temp folder."""
    c = t['code']
    tmp.mkdir()
    qr(c).save(str(cards / f'{c}-qr.svg'), border=4, dark='#0B0B0B', light='#FFFFFF', scale=8, omitsize=True)
    shot(digital(t), 1080, 1350, cards / f'{c}.jpg', tmp)
    src = tmp / 'card.html'
    src.write_text(print_card(t))
    chrome('--no-pdf-header-footer', f'--print-to-pdf={pdfs / f"{c}-card.pdf"}', src.as_uri())
    (mails / f'{c}.html').write_text(email(t))
    return f"{c} {t['full']}"


def main():
    trainers = json.loads((ROOT / 'tools/insider-trainers.json').read_text())['trainers']
    codes = [t['code'] for t in trainers]
    dupes = {c for c in codes if codes.count(c) > 1}
    assert not dupes, f'Two trainers share a code: {dupes}'
    live = [t for t in trainers if t['live']]
    cards, pdfs, mails = ROOT / 'insider/cards', ROOT / 'insider/kit/print', ROOT / 'emails/insider'
    for folder in (cards, pdfs, mails):
        folder.mkdir(parents=True, exist_ok=True)
        for old in folder.iterdir():
            if old.is_file():
                old.unlink()
    roster = json.dumps({t['code']: t['name'] for t in live}, indent=2)
    (ROOT / 'insider/trainers.js').write_text(
        f'// Generated by tools/build-insider.py. Codes that are live in Arketa.\nwindow.OCP_INSIDERS = {roster};\n')
    share = 'https://lp.oakcliffpilates.com/insider/share?code='
    (ROOT / 'insider/kit/trainer-links.csv').write_text('Trainer,Code,Share kit (send to trainer),Client link\n' + ''.join(
        f"{t['full']},{t['code']},{share}{t['code']},{LINK}{t['code']}\n" for t in live))
    with tempfile.TemporaryDirectory() as d:
        tmp = pathlib.Path(d)
        shot(og(), 1200, 630, ROOT / 'insider/img/og.jpg', tmp)
        with ThreadPoolExecutor(4) as pool:
            for name in pool.map(lambda t: build(t, tmp / t['code'], cards, pdfs, mails), live):
                print('built', name)
    print('waiting on Arketa:', ', '.join(t['code'] for t in trainers if not t['live']) or 'none')


main()
