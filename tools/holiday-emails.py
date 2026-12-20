#!/usr/bin/env python3
"""Build the OCP holiday offer emails (gift card $25 bonus + 20 + 10) into emails/holiday/.

Run: python3 tools/holiday-emails.py
Writes ocp-holiday-0X-*.html and matching .txt plain-text versions.
"""
import os

OUT = os.path.join(os.path.dirname(__file__), '..', 'emails', 'holiday')

# Brand
B, G, GW, GD, C, P = '#0B0B0B', '#C9A24A', '#E9C977', '#8E6B2A', '#F4EFE6', '#E63995'
MUTED = '#B9B2A3'
KH = "font-family:Khand,Impact,'Arial Narrow',sans-serif;font-weight:700;text-transform:uppercase"
MO = "font-family:Montserrat,Arial,sans-serif"
YT = "font-family:Yellowtail,cursive;font-weight:400"
MONO = "font-family:'Courier New',Courier,monospace"

# Links
GIFT = 'https://app.arketa.co/oakcliffpilates/pricing/checkout/wcQCbnFwzO4lzu0V9jMX'  # $100 gift card; this purchase triggers email 04
PACK20 = 'https://app.arketa.co/oakcliffpilates/pricing/checkout/g7KcUgVtiEt8wlwWSZt4'
BOOK = 'https://www.oakcliffpilates.com/class-schedule'
# Bonus codes. ?ref= pre-fills the code at Arketa checkout.
GC_CODE, PACK_CODE = 'XMAS25', 'XMAS10'
GC_REDEEM = f'https://app.arketa.co/oakcliffpilates/gifting?ref={GC_CODE}'
PACK_REDEEM = f'https://app.arketa.co/oakcliffpilates/pricing/checkout/7VMqKsEU9oh3e7baJ8Kl?ref={PACK_CODE}'
IMG = 'https://lp.oakcliffpilates.com/emails/img/'
UNSUB = '{{unsubscribe}}'

# Merge fields
FN, CODE, CODES, TOTAL = '{{first_name}}', '{{bonus_code}}', '{{bonus_codes}}', '{{bonus_total}}'

MAIL_ADDR = 'Oak Cliff Pilates &middot; 196 W Davis St, Suite 140, Dallas, TX 75208'


def head(title, preview):
    pad = '&#847;&zwnj;&nbsp;' * 40
    return f'''<!DOCTYPE html>
<html lang="en" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="x-apple-disable-message-reformatting">
<meta name="format-detection" content="telephone=no, date=no, address=no, email=no">
<meta name="color-scheme" content="light dark">
<meta name="supported-color-schemes" content="light dark">
<meta name="robots" content="noindex">
<title>{title}</title>
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<link href="https://fonts.googleapis.com/css2?family=Khand:wght@700&family=Montserrat:wght@500;600;800&family=Yellowtail&display=swap" rel="stylesheet">
<style>
  :root{{color-scheme:light dark;supported-color-schemes:light dark}}
  body{{margin:0;padding:0;width:100%!important;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%}}
  table{{border-collapse:collapse;mso-table-lspace:0;mso-table-rspace:0}}
  img{{border:0;outline:none;text-decoration:none;-ms-interpolation-mode:bicubic}}
  a[x-apple-data-detectors]{{color:inherit!important;text-decoration:none!important}}
  .code{{-webkit-user-select:all;user-select:all}}
  @media only screen and (max-width:620px){{
    .container{{width:100%!important}}
    .px{{padding-left:22px!important;padding-right:22px!important}}
    .stack{{display:block!important;width:100%!important;box-sizing:border-box}}
    .stack-gap{{padding:0 0 16px!important}}
    .h1-m{{font-size:58px!important}}
    .big-m{{font-size:96px!important}}
    .img-m{{width:100%!important;height:auto!important}}
    .btn-m{{width:100%!important}}
    .code-m{{font-size:24px!important;letter-spacing:.08em!important}}
  }}
  @media (prefers-color-scheme:dark){{
    .cream{{background:#16140F!important}}
    .cream-t{{color:{C}!important}}
    .fine{{color:{G}!important}}
    .ticket{{background:#1E1A12!important;border-color:{G}!important}}
    .ticket-t{{color:{C}!important}}
  }}
  [data-ogsc] .cream{{background:#16140F!important}}
  [data-ogsc] .cream-t{{color:{C}!important}}
  [data-ogsc] .fine{{color:{G}!important}}
  [data-ogsc] .ticket{{background:#1E1A12!important}}
  [data-ogsc] .ticket-t{{color:{C}!important}}
</style>
</head>
<body style="margin:0;padding:0;background:{B}" bgcolor="{B}">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:{B}">{preview}{pad}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{B}" style="background:{B}">
<tr><td align="center" style="padding:0">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px">
'''


TAIL = '''</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr>
</table>
</body>
</html>
'''


def eyebrow(t, color=G, mb=0):
    return f'<div style="{MO};font-size:11px;line-height:16px;font-weight:800;letter-spacing:.28em;text-transform:uppercase;color:{color};margin:0 0 {mb}px">{t}</div>'


def p(t, color=C, size=16, mt=0, cls='', weight=500):
    c = f' class="{cls}"' if cls else ''
    return f'<p{c} style="margin:{mt}px 0 0;{MO};font-size:{size}px;line-height:1.6;font-weight:{weight};color:{color}">{t}</p>'


def h1(lines, size=80, gold_from=1, mt=0):
    parts = []
    for i, l in enumerate(lines):
        parts.append(f'<span style="color:{G}">{l}</span>' if i >= gold_from else l)
    return f'<h1 class="h1-m" style="margin:{mt}px 0 0;{KH};font-size:{size}px;line-height:.86;letter-spacing:-.01em;color:{C}">{"<br>".join(parts)}</h1>'


def h2(t, color=B, cls='cream-t', size=46, mt=12):
    return f'<h2 class="{cls}" style="margin:{mt}px 0 0;{KH};font-size:{size}px;line-height:.88;color:{color}">{t}</h2>'


def sec(inner, bg=B, pad='40px 40px', cream=False):
    cls = 'px cream' if cream else 'px'
    return f'<tr><td class="{cls}" bgcolor="{bg}" style="background:{bg};padding:{pad}">\n{inner}\n</td></tr>\n'


def rule():
    return f'<tr><td height="2" bgcolor="{B}" style="height:2px;font-size:0;line-height:0;background:{B}">&nbsp;</td></tr>\n'


def button(label, href, width=300, mt=26):
    # Bulletproof: VML for Outlook, styled link elsewhere. Black with gold Khand caps, 52px tall.
    return (f'<div style="margin-top:{mt}px">'
            f'<!--[if mso]><v:rect xmlns:v="urn:schemas-microsoft-com:vml" xmlns:w="urn:schemas-microsoft-com:office:word" href="{href}" style="height:52px;v-text-anchor:middle;width:{width}px;" strokecolor="{G}" strokeweight="2px" fillcolor="{B}"><w:anchorlock/><center style="color:{G};font-family:\'Arial Narrow\',Arial,sans-serif;font-size:19px;font-weight:bold;letter-spacing:1px;">{label}</center></v:rect><![endif]-->'
            f'<!--[if !mso]><!--><a class="btn-m" href="{href}" style="display:inline-block;box-sizing:border-box;width:{width}px;max-width:100%;background:{B};border:2px solid {G};border-radius:2px;{KH};font-size:22px;line-height:48px;letter-spacing:.06em;color:{G};text-align:center;text-decoration:none;-webkit-text-size-adjust:none">{label}</a><!--<![endif]-->'
            f'</div>')


def header(t):
    return sec(eyebrow(t), pad='20px 40px') 


def greeting(text):
    return (f'<div style="{YT};font-size:46px;line-height:1.1;color:{G}">{FN},</div>'
            f'<!-- If {FN} is empty, the sender platform should fall back to "Hey," (set the default on the merge field). -->'
            + h1([text], 84, gold_from=9, mt=8))


def ticket(label, right_label, code_html, above=''):
    return (f'<table role="presentation" class="ticket" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{C}" style="background:{C};border:2px solid {B};border-radius:2px">'
            f'<tr><td style="padding:18px 24px 14px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            f'<td class="ticket-t" style="{MO};font-size:11px;line-height:16px;font-weight:800;letter-spacing:.28em;text-transform:uppercase;color:{B}">{label}</td>'
            f'<td align="right" class="ticket-t" style="{MO};font-size:11px;line-height:16px;font-weight:800;letter-spacing:.28em;text-transform:uppercase;color:{GD}">{right_label}</td>'
            f'</tr></table></td></tr>'
            f'<tr><td style="padding:0 12px"><div style="border-top:2px dashed {B};height:0;line-height:0;font-size:0">&nbsp;</div></td></tr>'
            + (f'<tr><td class="ticket-t" style="padding:16px 24px 0;{KH};font-size:24px;line-height:1;letter-spacing:.04em;color:{B}">{above}</td></tr>' if above else '')
            + f'<tr><td style="padding:16px 24px 22px">{code_html}</td></tr></table>')


def code_text(t, size=32):
    return f'<div class="code code-m ticket-t" style="{MONO};font-size:{size}px;line-height:1.35;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:{B};white-space:pre-line;word-break:break-all">{t}</div>'


def code_rows(items):
    rows = ''
    for i, (code, label) in enumerate(items):
        pt = '0' if i == 0 else '12px'
        rows += (f'<tr><td valign="middle" style="padding:{pt} 12px 0 0">{code_text(code, 28)}</td>'
                 f'<td valign="middle" align="right" class="ticket-t" style="padding:{pt} 0 0;{MO};font-size:11px;line-height:16px;font-weight:800;letter-spacing:.2em;text-transform:uppercase;color:{GD}">{label}</td></tr>')
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{rows}</table>'


def steps(items):
    rows = ''
    for n, t in items:
        rows += (f'<tr><td width="64" valign="top" style="width:64px;padding:14px 0;border-top:1px solid #2A2722;{KH};font-size:40px;line-height:.9;color:{G}">{n}</td>'
                 f'<td valign="top" style="padding:16px 0 14px;border-top:1px solid #2A2722;{MO};font-size:16px;line-height:1.6;font-weight:500;color:{C}">{t}</td></tr>')
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{rows}</table>'


def signoff(marketing=True):
    unsub = (f'<br>You\'re getting this because you\'re on the Oak Cliff Pilates list. <a href="{UNSUB}" style="color:{G};text-decoration:underline">Unsubscribe</a>'
             if marketing else '<br>You\'re getting this because of a recent purchase at Oak Cliff Pilates.')
    return sec(
        f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
        f'<td valign="middle" style="padding:0 16px 0 0"><a href="https://oakcliffpilates.com"><img src="{IMG}ocp-puck-192.png" width="64" height="64" alt="Oak Cliff Pilates" style="display:block;width:64px;height:64px;border:0"></a></td>'
        f'<td valign="middle"><a href="https://instagram.com/oakcliffpilates" style="text-decoration:none;{KH};font-size:28px;line-height:1;color:{G}">@oakcliffpilates</a>'
        f'<div style="{MO};font-size:11px;line-height:16px;font-weight:800;letter-spacing:.28em;text-transform:uppercase;color:{C};padding-top:8px">Bishop Arts &middot; Uptown &middot; Lower Greenville</div></td>'
        f'</tr></table>'
        f'<p style="margin:26px 0 0;{MO};font-size:12px;line-height:1.6;font-weight:500;color:{MUTED}">{MAIL_ADDR}{unsub}</p>',
        pad='36px 40px 44px')


def fine(t):
    return sec(f'<p class="fine" style="margin:0;{MO};font-size:12px;line-height:1.6;font-weight:600;color:{GD}">{t}</p>', bg=C, pad='26px 40px', cream=True)


def build(name, title, preview, rows, text):
    html = head(title, preview) + ''.join(rows) + TAIL
    assert '\u2014' not in html and '\u2014' not in text, name
    with open(os.path.join(OUT, name + '.html'), 'w') as f:
        f.write(html)
    with open(os.path.join(OUT, name + '.txt'), 'w') as f:
        f.write(text.strip() + '\n')
    return len(html.encode())


GIFT_TERMS = ('Gift card bonus: one $25 bonus code for every $100 in OCP gift cards purchased ($200 gets two codes, $300 gets three). '
              'The bonus goes to the buyer, not the gift recipient. Bonus codes can be redeemed through Jan 31, 2027, one use per code, '
              'good on classes, packs and retail. Not valid on memberships. No cash value. Gift cards are digital and delivered instantly.')
PACK_TERMS = ('20 + 10: buy a 20-class pack for $560 and get a code for the Bonus 10-Pack, which brings it to $0 at checkout. '
              'Bonus 10-Pack code can be redeemed through Jan 31, 2027. One-time use, tied to the buyer\'s account.')
ENDS = 'Purchase by Dec 24, 2026 at 11:59pm Central. Redeem bonus codes by Jan 31, 2027.'

SIGN_TXT = '''OCP
@oakcliffpilates
Bishop Arts · Uptown · Lower Greenville
Oak Cliff Pilates, 196 W Davis St, Suite 140, Dallas, TX 75208'''

sizes = {}

# ---------------- Email 3: 20 + 10 bonus delivery (triggered) ----------------
rows = [
    header('Your Bonus 10-Pack'),
    sec(greeting("You're<br>stacked.")
        + p('Your 20 classes are in your account. Here are the 10 we promised.', mt=18)
        + '<div style="height:28px;line-height:28px;font-size:0">&nbsp;</div>'
        + ticket('Your code', 'Bonus 10-Pack', code_text(PACK_CODE))
        + button('Claim your 10 classes', PACK_REDEEM, mt=22)
        + '<div style="height:34px;line-height:34px;font-size:0">&nbsp;</div>'
        + eyebrow('How to redeem', mb=6)
        + steps([('01', f'Tap the button above to open the <a href="{PACK_REDEEM}" style="color:{GW};text-decoration:underline">Bonus 10-Pack</a>.'),
                 ('02', f'Code {PACK_CODE} is already filled in. If it isn\'t, enter it at checkout.'),
                 ('03', 'It drops to $0. Your 10 classes are ready to book.')])
        + p('Redeem by Jan 31, 2027. One-time use, tied to your account.', color=GW, size=14, mt=18, weight=600),
        pad='12px 40px 40px'),
    rule(),
    sec(h2('30 classes at $18.67 each.') + p('See you on the reformer.', color=B, mt=10, cls='cream-t') + button('Book a class', BOOK),
        bg=C, cream=True),
    rule(),
    signoff(marketing=False),
]
text = f'''10 more classes. On us.
Your code is inside.

{FN},
YOU'RE STACKED.

Your 20 classes are in your account. Here are the 10 we promised.

YOUR CODE (Bonus 10-Pack)
{PACK_CODE}

Claim your 10 classes: {PACK_REDEEM}

HOW TO REDEEM
01 Open the Bonus 10-Pack: {PACK_REDEEM}
02 Code {PACK_CODE} is already filled in. If it isn't, enter it at checkout.
03 It drops to $0. Your 10 classes are ready to book.

Redeem by Jan 31, 2027. One-time use, tied to your account.

30 classes at $18.67 each. See you on the reformer.
Book a class: {BOOK}

{SIGN_TXT}
You're getting this because of a recent purchase at Oak Cliff Pilates.
'''
sizes['03'] = build('ocp-holiday-03-bonus-10-pack', '10 more classes. On us.', 'Your code is inside.', rows, text)

# ---------------- Email 4: gift card bonus delivery (triggered) ----------------
rows = [
    header('Your gift card bonus'),
    sec(greeting('Good<br>gift.')
        + p("For every $100 in gift cards, you get $25 back. Here's yours.", mt=18)
        + '<div style="height:28px;line-height:28px;font-size:0">&nbsp;</div>'
        + ticket('Your code', '$25 per $100', code_text(GC_CODE))
        + button('Use my bonus', GC_REDEEM, mt=22)
        + '<div style="height:34px;line-height:34px;font-size:0">&nbsp;</div>'
        + eyebrow('How to redeem', mb=6)
        + steps([('01', f'Tap the button above to open the <a href="{GC_REDEEM}" style="color:{GW};text-decoration:underline">OCP gift card page</a>.'),
                 ('02', f'Code {GC_CODE} is already filled in. If it isn\'t, enter it at checkout.')])
        + p('Redeem by Jan 31, 2027. One use per code. Not valid on memberships. No cash value.', color=GW, size=14, mt=18, weight=600),
        pad='12px 40px 40px'),
    rule(),
    sec(h2('See you in January.') + button('See the schedule', BOOK), bg=C, cream=True),
    rule(),
    signoff(marketing=False),
]
text = f'''You gave. Here's yours.
$25 back for every $100, ready for January.

{FN},
GOOD GIFT.

For every $100 in gift cards, you get $25 back. Here's yours.

YOUR CODE ($25 per $100)
{GC_CODE}

Use my bonus: {GC_REDEEM}

HOW TO REDEEM
01 Open the OCP gift card page: {GC_REDEEM}
02 Code {GC_CODE} is already filled in. If it isn't, enter it at checkout.

Redeem by Jan 31, 2027. One use per code. Not valid on memberships. No cash value.

See the schedule: {BOOK}

{SIGN_TXT}
You're getting this because of a recent purchase at Oak Cliff Pilates.
'''
sizes['04'] = build('ocp-holiday-04-gift-card-bonus', "You gave. Here's yours.", '$25 back for every $100, ready for January.', rows, text)


# ---------------- Email 1: launch (Dec 19) ----------------
def eighteen_block():
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
            f'<td valign="bottom" class="big-m" style="{KH};font-size:132px;line-height:.8;color:{G};padding:0 14px 0 0">$18.67</td>'
            f'<td valign="bottom" style="{KH};font-size:40px;line-height:.9;color:{C};padding:0 0 6px">A<br>class</td>'
            f'</tr></table>')


rows = [
    header('Holiday at OCP &middot; Through Dec 24'),
    sec(h1(['$100 in.', '$25 back.'], 88)
        + p('Gifts for them. A bonus for you.', mt=18, size=18, weight=600)
        + f'<img class="img-m" src="{IMG}trial-first-class-setup.jpg" width="520" height="325" alt="An OCP instructor and clients laughing between sets on the reformers" style="display:block;width:520px;height:auto;border:3px solid {B};margin-top:28px">',
        pad='16px 40px 44px'),
    rule(),
    sec(eyebrow('01 &middot; Gift cards', color=GD).replace('<div ', '<div class="fine" ')
        + h2('Give $100,<br>get $25.')
        + p('Every $100 in gift cards gets you a $25 bonus code. Them on the reformer, you back in class in January.', color=B, mt=14, cls='cream-t')
        + button('Shop gift cards', GIFT),
        bg=C, cream=True),
    rule(),
    sec(eyebrow('02 &middot; 20 + 10', mb=18)
        + eighteen_block()
        + p('Buy 20 classes, get 10 more on us. 30 classes. $560. Stock up for the new year or put it under the tree.', mt=20)
        + button('Get the 20 + 10', PACK20),
        pad='40px 40px 44px'),
    f'<tr><td class="px" bgcolor="{P}" style="background:{P};padding:20px 40px;text-align:center"><div style="{KH};font-size:30px;line-height:1;letter-spacing:.04em;color:{B}">Ends Dec 24 at midnight.</div>'
    f'<div style="{MO};font-size:11px;line-height:16px;font-weight:800;letter-spacing:.2em;text-transform:uppercase;color:{B};padding-top:8px">Buy by Dec 24. Redeem by Jan 31.</div></td></tr>\n',
    fine(f'{ENDS} {GIFT_TERMS} {PACK_TERMS}'),
    rule(),
    signoff(),
]
text = f'''$100 in. $25 back.
Gifts for them, a bonus for you. Plus 30 classes at $18.67 each.

HOLIDAY AT OCP · THROUGH DEC 24

$100 IN. $25 BACK.
Gifts for them. A bonus for you.

01 GIFT CARDS
GIVE $100, GET $25.
Every $100 in gift cards gets you a $25 bonus code. Them on the reformer, you back in class in January.
Shop gift cards: {GIFT}

02 20 + 10
$18.67 A CLASS.
Buy 20 classes, get 10 more on us. 30 classes. $560. Stock up for the new year or put it under the tree.
Get the 20 + 10: {PACK20}

ENDS DEC 24 AT MIDNIGHT. Buy by Dec 24. Redeem by Jan 31.

{ENDS} {GIFT_TERMS} {PACK_TERMS}

{SIGN_TXT}
Unsubscribe: {UNSUB}
'''
sizes['01'] = build('ocp-holiday-01-launch', '$100 in. $25 back.', 'Gifts for them, a bonus for you. Plus 30 classes at $18.67 each.', rows, text)


# ---------------- Email 2: last call (Dec 23 evening) ----------------
def offer_col(eb, head_, line, label, href, pad_style):
    return (f'<td class="stack stack-gap" width="50%" valign="top" style="width:50%;{pad_style}">'
            f'<table role="presentation" class="cream" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{C}" style="background:{C};border:2px solid {B}"><tr><td style="padding:24px 20px">'
            + eyebrow(eb, color=GD, mb=10).replace('<div ', '<div class="fine" ')
            + f'<div class="cream-t" style="{KH};font-size:38px;line-height:.88;color:{B}">{head_}</div>'
            + p(line, color=B, size=15, mt=12, cls='cream-t')
            + button(label, href, width=220, mt=18)
            + '</td></tr></table></td>')


def countdown():
    days = [('19', 70), ('20', 58), ('21', 46), ('22', 34), ('23', 22), ('24', 10)]
    bars, labels = '', ''
    for d, h in days:
        col = P if d == '23' else G
        bars += (f'<td width="16%" valign="bottom" style="padding:0 5px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
                 f'<tr><td height="{h}" bgcolor="{col}" style="height:{h}px;background:{col};font-size:0;line-height:0">&nbsp;</td></tr></table></td>')
        labels += f'<td align="center" style="padding:8px 5px 0;{KH};font-size:20px;line-height:1;color:{P if d == "23" else MUTED}">{d}</td>'
    return (eyebrow('Time left &middot; December', mb=14)
            + f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr style="height:70px">{bars}</tr><tr>{labels}</tr></table>'
            + p('Today is the pink one. Tomorrow at midnight, it all goes dark.', color=MUTED, size=14, mt=16))


rows = [
    header('Holiday at OCP &middot; Ends tomorrow'),
    sec(h1(['Last', 'call.'], 96)
        + p("You have until tomorrow, Dec 24 at midnight, to buy. Then you have until Jan 31 to use your bonus. Gift cards are digital, so last minute still counts.", mt=18),
        pad='16px 40px 40px'),
    rule(),
    sec(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
        + offer_col('Gift cards', '$100 in.<br>$25 back.', 'A $25 bonus code for every $100 you give.', 'Shop gift cards', GIFT, 'padding:0 8px 0 0')
        + offer_col('20 + 10', '$18.67<br>a class.', 'Buy 20 classes, get 10 more on us.', 'Get the 20 + 10', PACK20, 'padding:0 0 0 8px')
        + '</tr></table>', bg=C, pad='32px 32px', cream=True),
    rule(),
    sec(countdown(), pad='36px 40px 40px'),
    fine(f'{ENDS} {GIFT_TERMS} {PACK_TERMS}'),
    rule(),
    signoff(),
]
text = f'''Last call. Tomorrow it's gone.
$25 back on gift cards. 30 classes at $18.67. Ends Dec 24.

HOLIDAY AT OCP · ENDS TOMORROW

LAST CALL.
You have until tomorrow, Dec 24 at midnight, to buy. Then you have until Jan 31 to use your bonus. Gift cards are digital, so last minute still counts.

GIFT CARDS: $100 IN. $25 BACK.
A $25 bonus code for every $100 you give.
Shop gift cards: {GIFT}

20 + 10: $18.67 A CLASS.
Buy 20 classes, get 10 more on us.
Get the 20 + 10: {PACK20}

{ENDS} {GIFT_TERMS} {PACK_TERMS}

{SIGN_TXT}
Unsubscribe: {UNSUB}
'''
sizes['02'] = build('ocp-holiday-02-last-call', "Last call. Tomorrow it's gone.", '$25 back on gift cards. 30 classes at $18.67. Ends Dec 24.', rows, text)


# ---------------- Email 5: bonus reminder (Jan 15) ----------------
rows = [
    header('Holiday bonus &middot; Use by Jan 31'),
    sec('<!-- Alternate send, Jan 24. Subject: One week left on your bonus. Preview: Use it by Jan 31. -->'
        + h1(["It's go", 'time.'], 92)
        + p('Your holiday bonus is waiting. Use it by Jan&nbsp;31.', mt=18, size=18, weight=600)
        + '<div style="height:28px;line-height:28px;font-size:0">&nbsp;</div>'
        + ticket('Your codes', 'Live now', code_rows([(GC_CODE, 'Gift card bonus'), (PACK_CODE, 'Bonus 10-Pack')]))
        + '<div style="height:30px;line-height:30px;font-size:0">&nbsp;</div>'
        + steps([('01', f'Gift card bonus: use {GC_CODE} on the <a href="{GC_REDEEM}" style="color:{GW};text-decoration:underline">OCP gift card page</a>.'),
                 ('02', f'20 + 10 bonus: use {PACK_CODE} on the <a href="{PACK_REDEEM}" style="color:{GW};text-decoration:underline">Bonus 10-Pack</a>.'),
                 ('03', 'Each link fills the code in for you. Then book your class.')])
        + button('Book your first class back', BOOK, width=340, mt=30),
        pad='16px 40px 44px'),
    fine('Redeem bonus codes by Jan 31, 2027. Gift card bonus codes: one use per code, good on classes, packs and retail, not valid on memberships, no cash value. '
         'Bonus 10-Pack code: one-time use, tied to your account.'),
    rule(),
    signoff(),
]
text = f'''Your bonus is waiting.
Use it by Jan 31.
(Alternate Jan 24 subject: One week left on your bonus.)

HOLIDAY BONUS · USE BY JAN 31

IT'S GO TIME.
Your holiday bonus is waiting. Use it by Jan 31.

YOUR CODES
{GC_CODE} (gift card bonus)
{PACK_CODE} (Bonus 10-Pack)

01 Gift card bonus: use {GC_CODE} at {GC_REDEEM}
02 20 + 10 bonus: use {PACK_CODE} at {PACK_REDEEM}
03 Each link fills the code in for you. Then book your class.

Book your first class back: {BOOK}

Redeem bonus codes by Jan 31, 2027. Gift card bonus codes: one use per code, good on classes, packs and retail, not valid on memberships, no cash value. Bonus 10-Pack code: one-time use, tied to your account.

{SIGN_TXT}
Unsubscribe: {UNSUB}
'''
sizes['05'] = build('ocp-holiday-05-bonus-live', 'Your bonus is waiting.', 'Use it by Jan 31.', rows, text)

for k, v in sorted(sizes.items()):
    print(k, f'{v/1024:.1f} KB')
