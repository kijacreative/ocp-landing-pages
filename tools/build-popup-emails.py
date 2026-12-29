#!/usr/bin/env python3
"""Builds the studio pop-up kit: emails/popups/index.html (plan, letters, messages and Arketa copy with
copy buttons) and the two branded booking confirmations that go in Arketa.

    python3 tools/build-popup-emails.py

[Brackets] in the letters are filled in on the page before copying. {{clientFirstName}} is Arketa's merge tag.
"""
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "emails" / "popups"
SITE = "https://lp.oakcliffpilates.com"
PAGE = f"{SITE}/popups"
E = html.escape
A = lambda url, text=None: f'<a href="{url}">{text or url.replace("https://", "")}</a>'

SIGN = ["Isabel German<br>Oak Cliff Pilates<br>isabel@oakcliffpilates.com"]
OPT_OUT = ["If this isn't for you, reply and let me know and I won't follow up.<br>Oak Cliff Pilates, 196 W Davis St, Suite 140, Dallas, TX 75208"]
STUDIO_LIST = ("<ul><li>Your booth in the studio for one day while classes run</li>"
               "<li>An email with your brand and link to every member in class that day</li>"
               "<li>An Instagram Story to our 11,000 followers</li>"
               "<li>A follow-up email with your offer to everyone who came that day</li></ul>")
SPOT_LIST = ("<ul><li>Everything in the Studio Pop-Up</li><li>An Instagram post or Reel on our main feed</li>"
             "<li>An email announcing your pop-up to our full list of 40,000</li></ul>")
PACKAGES = ["<b>Studio Pop-Up, $100</b>" + STUDIO_LIST, "<b>Spotlight Pop-Up, $250</b>" + SPOT_LIST]

LETTERS = [
    ("new", "New businesses", "First contact with a brand that hasn't worked with you. Always write the personal line: it's what gets a reply.",
     "Pop up at Oak Cliff Pilates?", [
        "Hi [first name],",
        "I'm Isabel with Oak Cliff Pilates. [personal line]",
        "We're inviting a few local brands to set up inside our studios for a day, and I'd love for [business name] to be one of them. You get a booth while classes run at Bishop Arts, Uptown or Lower Greenville. We email your brand and link to everyone in class that day, share you on our Instagram Story, and send your offer to them afterward.",
        "It's $100 for the day. For $250, we also announce you to our full email list of 40,000 and post you on our main feed.",
        f"Everything's here, including booking: {A(PAGE)}",
        "Which studio is closest to your customers? Reply with that and I'll suggest a few dates.",
        "Thanks,", *SIGN, *OPT_OUT]),
    ("past", "Past pop-ups", "Brands that have already set up a table or been in a goody bag with you.",
     "Want to come back to OCP?", [
        "Hi [first name],",
        "Thank you for being part of [past event]. Our members loved meeting you, and I'd like to have [business name] back, this time inside one of our studios.",
        "We now have two simple packages:", *PACKAGES,
        f"Pick a package and book here: {A(PAGE)}",
        "Is there anything you'd do differently from last time? Tell me and we'll set it up that way.",
        "Thanks,", *SIGN]),
    ("shopsmall", "Shop Small businesses", "The brands from the Small Business Saturday feature. They already know you, so write to them right after your past pop-ups.",
     "Next up: [business name] in the studio?", [
        "Hi [first name],",
        "Thank you again for being part of Shop Small with us. Now I'd like our members to meet [business name] in person.",
        "You can set up a booth at Bishop Arts, Uptown or Lower Greenville for a day while classes run. It's $100, and that includes an email to everyone in class that day, an Instagram Story and a follow-up email with your offer. For $250, we also email our full list of 40,000 and post you on our main feed.",
        f"See the packages and book here: {A(PAGE)}",
        "Want me to hold a date? Reply with a studio and a couple of days that work.",
        "Thanks,", *SIGN]),
    ("inquiry", "Reply to a new inquiry", "For brands that contact you first. This replaces the old reply.",
     "Popping up at Oak Cliff Pilates", [
        "Hi [first name],",
        "Thank you for reaching out. We'd love to have [business name] pop up with us.",
        "Oak Cliff Pilates has three Dallas studios (Bishop Arts, Uptown and Lower Greenville), more than 1,000 members and over 250 classes a month. You choose the studio, set up your booth for the day and meet people before and after class. There are two packages:",
        *PACKAGES,
        f"You can choose a package and pay here: {A(PAGE)}",
        "Before you book, tell me a little about what you'd bring and which studio you want, and I'll make sure the date works. We also have tables at some of our bigger events, priced separately. Ask me if that's a better fit.",
        "Talk soon,", *SIGN]),
]
FOLLOW = [
    ("nudge", "Follow-up, 4 days later", "Reply in the same thread.", None, [
        "Hi [first name],", "Checking in on this. Would a day at one of our studios work for [business name]? I can hold a date while you decide.", f"Details: {A(PAGE)}", "Isabel"]),
    ("last", "Last follow-up, 10 days later", "Then stop.", None, [
        "Hi [first name],", "I'll leave this with you. If you'd like to pop up later on, booking is always here: "+A(PAGE), "Isabel"]),
    ("chase", "Booked, but no brand details yet", "Send if the form isn't in a week before the date.", "We need your logo and offer", [
        "Hi [first name],", "Your pop-up is coming up and we don't have your brand details yet. We need them to build your emails and posts.", f"It takes about five minutes: {A(PAGE + '/details')}", "Thanks,", "Isabel"]),
    ("after", "Thank you, the day after", "Asks for results while they're fresh, and for a rebooking.", "Thank you for popping up with us", [
        "Hi [first name],", "Thank you for bringing [business name] to the studio. Your offer has gone out to everyone who took class that day.", "How did it go for you? I'd love to know roughly how many people you talked to or sold to, and what we could do better.", f"If you'd like another day, or a different studio, you can book here: {A(PAGE)}", "Thanks,", *SIGN]),
]

def message(link):
    return ["You're booked at Oak Cliff Pilates. Next step: send us your logo, photos and offer so we can start promoting you. "
            f"It takes about five minutes: {A(link)}", "Isabel will confirm your setup time and space. Questions? isabel@oakcliffpilates.com"]

ARKETA = [
    ("a-studio", "Studio Pop-Up, $100", "Name and price as shown. Paste this as the description.", None, [
        "Set up your brand inside one Oak Cliff Pilates studio for one day while classes run. Choose Bishop Arts, Uptown or Lower Greenville.",
        "Includes:" + STUDIO_LIST,
        f"After you book, send your logo, photos and offer at {A(PAGE + '/details')}. Isabel will confirm your setup time and space."]),
    ("a-spot", "Spotlight Pop-Up, $250", "Name and price as shown. Paste this as the description.", None, [
        "Everything in the Studio Pop-Up, plus our whole audience. Set up your brand inside one Oak Cliff Pilates studio for one day while classes run. Choose Bishop Arts, Uptown or Lower Greenville.",
        "Includes:" + STUDIO_LIST.replace("</ul>", "") + "<li>An Instagram post or Reel on our main feed</li><li>An email announcing your pop-up to our full list of 40,000 subscribers</li></ul>",
        f"After you book, send your logo, photos and offer at {A(PAGE + '/details')}. Isabel will confirm your setup time and space."]),
    ("a-msg", "Confirmation message", "The short message after checkout, or a text.", None, message(PAGE + "/details")),
]

FB = "font-family:Montserrat,'Helvetica Neue',Helvetica,Arial,sans-serif"
FD = "font-family:Khand,'Arial Narrow',Arial,sans-serif;font-weight:700;text-transform:uppercase"


def confirmation(key, name, price, extra):
    link = f"{PAGE}/details?package={key}"
    p = lambda t, c="#3A372F", s=16, m=12: f'<p style="margin:{m}px 0 0;{FB};font-size:{s}px;line-height:{int(s*1.6)}px;color:{c}">{t}</p>'
    row = lambda h, t: (f'<tr><td style="padding:18px 0;border-top:1px solid #D9D2C5"><p style="margin:0;{FD};font-size:26px;line-height:26px;color:#0B0B0B">{h}</p>{p(t, m=6)}</td></tr>')
    steps = (row("Send your brand details", "Your logo, photos, link and an offer for our members. The sooner we have them, the more time we have to promote you.")
             + row("Isabel confirms your setup", "Your date, your space in the studio and when to arrive.")
             + row("We tell everyone", "Your emails and Instagram go out around your day, and your offer goes to everyone who came."))
    items = ["Your booth in the studio for one day while classes run", "An email with your brand and link to every member in class that day",
             "An Instagram Story to our 11,000 followers", "A follow-up email with your offer to everyone who came that day"] + extra
    incl = "".join(f'<tr><td valign="top" width="22" style="{FB};font-size:15px;line-height:24px;color:#C9A24A;padding-top:8px">&bull;</td><td style="{FB};font-size:15px;line-height:24px;color:#F4EFE6;padding-top:8px">{i}</td></tr>' for i in items)
    doc = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light only">
<!-- Generated by tools/build-popup-emails.py. Subject: You're booked. Here's what we need. -->
<title>You're booked. Here's what we need.</title>
<link href="https://fonts.googleapis.com/css2?family=Khand:wght@700&family=Montserrat:wght@500;700&display=swap" rel="stylesheet">
<style>@media only screen and (max-width:620px){{.c{{width:100%!important}}.px{{padding-left:22px!important;padding-right:22px!important}}.h1{{font-size:64px!important;line-height:56px!important}}.img{{width:100%!important;height:auto!important}}}}</style></head>
<body style="margin:0;padding:0;background:#E9E3D8">
<div style="display:none;max-height:0;overflow:hidden;font-size:1px;line-height:1px;color:#E9E3D8">Send your logo, photos and offer so we can start promoting you. It takes about five minutes.</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#E9E3D8"><tr><td align="center" style="padding:24px 10px">
<table role="presentation" class="c" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#F4EFE6">
<tr><td class="px" bgcolor="#0B0B0B" style="padding:18px 40px"><img src="{SITE}/emails/img/logo-puck-80.png" width="44" height="44" alt="Oak Cliff Pilates" style="display:block;border:0"></td></tr>
<tr><td><img class="img" src="{SITE}/emails/img/popup-table-1200x640.jpg" width="600" height="320" alt="A brand's table set up in front of the OCP sign" style="display:block;border:0;width:600px;height:auto"></td></tr>
<tr><td class="px" style="padding:36px 40px 8px">
<h1 class="h1" style="margin:0;{FD};font-size:80px;line-height:68px;letter-spacing:-1px;color:#0B0B0B">You're booked.</h1>
{p("Hi {{clientFirstName}},", m=20)}
{p(f"Thank you for booking a <b>{name}</b> with us. There's one thing to do now: send us your brand details so we can build your emails and posts.")}
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:24px 0 8px"><tr><td bgcolor="#C9A24A" style="border:2px solid #0B0B0B"><a href="{link}" style="display:inline-block;padding:17px 30px;{FB};font-size:16px;line-height:20px;font-weight:700;color:#0B0B0B;text-decoration:none">Send brand details</a></td></tr></table>
{p("It takes about five minutes. Have your logo and one good photo ready.", "#6E6A63", 14, 4)}
</td></tr>
<tr><td class="px" style="padding:28px 40px 24px"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{steps}</table></td></tr>
<tr><td class="px" bgcolor="#0B0B0B" style="padding:32px 40px 36px"><p style="margin:0;{FD};font-size:32px;line-height:32px;color:#F4EFE6">{name} <span style="color:#C9A24A">{price}</span></p>
<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin-top:8px">{incl}</table>
{p("Questions, or need to change your date?<br>Isabel German, <a href='mailto:isabel@oakcliffpilates.com' style='color:#E9C977'>isabel@oakcliffpilates.com</a>", "#F4EFE6", 15, 24)}
{p("Oak Cliff Pilates, 196 W Davis St, Suite 140, Dallas, TX 75208", "#BDB6AA", 12, 24)}</td></tr>
</table></td></tr></table></body></html>
'''
    (OUT / f"confirmation-{key}.html").write_text(doc)


def card(item):
    key, title, note, subject, paras = item
    body = "".join(x if x.startswith("<ul") else f"<p>{x}</p>" for x in paras).replace("<ul>", "</p><ul>").replace("</ul></p>", "</ul>")
    subj = f'<p class="subj"><span>Subject</span> <b data-t>{E(subject)}</b> <button type="button" data-copy-subj>Copy subject</button></p>' if subject else ""
    return f'''<article id="{key}"><header><div><h3>{E(title)}</h3><p>{E(note)}</p></div><button type="button" class="btn gold" data-copy>Copy text</button></header>{subj}<div class="letter" data-t>{body}</div></article>'''


PLAN = f'''
<h3>How a pop-up moves</h3>
<table><thead><tr><th>Step</th><th>What happens</th><th>Use</th></tr></thead><tbody>
<tr><td>Reach out</td><td>Isabel emails a brand, or replies to an inquiry</td><td><a href="#letters">Outreach emails</a></td></tr>
<tr><td>Book</td><td>They choose a package and pay</td><td>{A(PAGE)}</td></tr>
<tr><td>Confirm</td><td>Arketa sends the confirmation with the form link</td><td><a href="#confirm">Confirmation</a></td></tr>
<tr><td>Brand details</td><td>They send logo, photos and offer. It lands in the Sheet and Isabel's inbox</td><td>{A(PAGE + "/details")}</td></tr>
<tr><td>Promote</td><td>Emails and Instagram go out around the day</td><td>Schedule below</td></tr>
<tr><td>Rebook</td><td>Thank them, ask how it went, offer another day</td><td><a href="#after">Thank-you email</a></td></tr>
</tbody></table>
<h3>Who to contact, in order</h3>
<ol><li><b>Past pop-ups and event vendors.</b> They know how it works.</li><li><b>The Shop Small businesses.</b> You featured them in November and already have their contact details.</li><li><b>New brands near each studio.</b> Local, clean beverage, apparel, skincare, recovery, music and culture. No diet or weight-loss products, no MLMs.</li></ol>
<h3>Weekly rhythm</h3>
<ul><li><b>Monday:</b> choose 10 brands and write one personal line for each.</li><li><b>Tuesday:</b> send. Follow up after 4 days, then once more after 10. Then stop.</li><li><b>Any inquiry:</b> reply within one business day.</li><li><b>Friday:</b> check the Sheet for upcoming dates that are missing details.</li></ul>
<h3>Promotion schedule for each booking</h3>
<table><thead><tr><th>When</th><th>Studio, $100</th><th>Spotlight, $250</th></tr></thead><tbody>
<tr><td>7 days before</td><td>Brand details due, setup confirmed</td><td>Same</td></tr>
<tr><td>3 to 5 days before</td><td></td><td>Full-list email, feed post or Reel</td></tr>
<tr><td>Day before</td><td>Email to that day's class list</td><td>Same</td></tr>
<tr><td>Pop-up day</td><td>Instagram Story</td><td>Same</td></tr>
<tr><td>Day after</td><td>Follow-up email with the offer, thank-you to the brand</td><td>Same</td></tr>
</tbody></table>
<h3>House rules</h3>
<ul><li>One pop-up per studio per day.</li><li>No more than two Spotlights a month. Each one uses a send to the full list, and too many will cost you subscribers.</li><li>Check fit before you confirm a date.</li></ul>
'''


def hub():
    letters, follow, arketa = ("".join(map(card, x)) for x in (LETTERS, FOLLOW, ARKETA))
    doc = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Studio Pop-Up Kit | OCP</title><link rel="icon" href="/favicon.png">
<!-- Generated by tools/build-popup-emails.py -->
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Khand:wght@700&family=Montserrat:wght@500;700&display=swap">
<link rel="stylesheet" href="/popups/css/popups.css?v=1">
<style>
body{{background:var(--cream);color:var(--black);font-size:16px}}
.top{{padding:40px 0 32px}}.top h1{{font-size:clamp(52px,8vw,96px)}}.top nav{{display:flex;flex-wrap:wrap;gap:4px 22px;margin-top:18px}}.top nav a{{color:var(--warm);min-height:44px;display:inline-flex;align-items:center;font-weight:700}}
.kit{{max-width:900px}}.kit section{{padding:48px 0 16px;scroll-margin-top:10px}}.kit h2{{font-size:clamp(40px,6vw,64px);margin-bottom:14px}}.kit h3{{font-size:28px;line-height:1}}
.plan h3{{margin:34px 0 12px}}.plan li{{margin:6px 0;max-width:62ch}}.plan ul,.plan ol{{padding-left:22px;margin:0}}
.scroll table,.plan table{{width:100%;border-collapse:collapse;font-size:15px;line-height:1.5}}.plan th{{text-align:left}}.plan th,.plan td{{padding:11px 14px 11px 0;border-bottom:1px solid #C9C1B2;vertical-align:top;overflow-wrap:anywhere}}.plan td:first-child{{font-weight:700;min-width:96px}}
.fill{{position:sticky;top:0;z-index:2;background:var(--black);color:var(--cream);padding:14px 16px;border-radius:2px;display:grid;gap:10px;margin:18px 0}}@media(min-width:720px){{.fill{{grid-template-columns:1fr 1fr 1fr 2fr}}}}@media(max-width:719px){{.fill{{position:static}}}}
.fill label{{font-size:13px;font-weight:700;display:grid;gap:4px}}.kit .fill input{{min-height:44px;padding:8px 10px;font-size:16px;border-color:var(--cream)}}.fill :focus-visible{{outline-color:var(--gold)}}
article{{background:#fff;border:2px solid var(--black);border-radius:2px;margin:18px 0;scroll-margin-top:110px}}
article header{{display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between;align-items:center;padding:18px 20px;border-bottom:1px solid #D9D2C5}}article header>div{{flex:1 1 300px}}article header p{{font-size:14px;color:var(--ink2);margin-top:4px}}article .btn{{min-height:44px;padding:10px 18px;font-size:12px}}
.subj{{padding:12px 20px;border-bottom:1px solid #D9D2C5;display:flex;flex-wrap:wrap;gap:4px 12px;align-items:center}}.subj span{{font-size:14px;color:var(--ink2)}}.subj button{{background:none;border:0;text-decoration:underline;font:700 14px var(--body);min-height:44px;cursor:pointer;color:inherit;margin-left:auto}}
.letter{{padding:20px;line-height:1.6}}.letter p{{margin:0 0 14px;max-width:66ch}}.letter ul{{margin:0 0 16px;padding-left:22px}}mark{{background:#F3DFA6;color:inherit;padding:0 2px}}
.frame{{width:100%;height:640px;border:2px solid var(--black);background:#E9E3D8}}
</style></head><body>
<div class="dark top"><div class="wrap kit"><h1>Studio pop-up kit</h1><p style="margin-top:12px;max-width:52ch">Everything to invite a brand, book them, collect their details and promote them.</p>
<nav aria-label="On this page"><a href="#plan">Plan</a><a href="#letters">Outreach emails</a><a href="#follow">Follow-ups</a><a href="#confirm">Confirmation</a><a href="#arketa">Arketa copy</a></nav></div></div>
<main class="light"><div class="wrap kit">
<section id="plan" class="plan"><h2>The plan</h2>{PLAN}</section>
<section id="letters"><h2>Outreach emails</h2><p>Fill these in once and every email below updates. Then copy and paste into Gmail.</p>
<div class="fill dark"><label>First name<input data-fill="first name"></label><label>Business<input data-fill="business name"></label><label>Past event<input data-fill="past event" placeholder="Wake &amp; Drake"></label><label>Personal line, new businesses<input data-fill="personal line" placeholder="I stop by your shop every Saturday and..."></label></div>
{letters}</section>
<section id="follow"><h2>Follow-ups</h2>{follow}</section>
<section id="confirm"><h2>Booking confirmation</h2><p>Paste the HTML into each package's confirmation email in Arketa. The first name fills in automatically.</p><p style="margin-top:8px"><b>Subject:</b> You're booked. Here's what we need.</p>
<div style="display:flex;flex-wrap:wrap;gap:10px;margin:18px 0"><button type="button" class="btn gold" data-html="confirmation-studio.html">Copy HTML, $100</button><button type="button" class="btn gold" data-html="confirmation-spotlight.html">Copy HTML, $250</button></div>
<iframe class="frame" src="/emails/popups/confirmation-spotlight.html" title="Preview of the Spotlight confirmation email" loading="lazy"></iframe></section>
<section id="arketa" style="padding-bottom:72px"><h2>Arketa copy</h2><p>Names, descriptions and the short confirmation for the two packages.</p>{arketa}</section>
</div></main>
<script>
(function () {{
  var vals = {{}}, nodes = [].map.call(document.querySelectorAll('[data-t]'), function (n) {{ return [n, n.innerHTML]; }});
  function esc(s) {{ var d = document.createElement('div'); d.textContent = s; return d.innerHTML; }}
  function draw() {{ nodes.forEach(function (x) {{ x[0].innerHTML = x[1].replace(/\\[([a-z ]+)\\]/g, function (m, k) {{ return vals[k] ? esc(vals[k]) : '<mark>' + m + '</mark>'; }}); }}); }}
  document.querySelectorAll('[data-fill]').forEach(function (i) {{ i.addEventListener('input', function () {{ vals[i.dataset.fill] = i.value.trim(); draw(); }}); }});
  draw();
  function said(b, ok) {{ var t = b.dataset.label || (b.dataset.label = b.textContent); b.textContent = ok ? 'Copied' : 'Copy failed'; setTimeout(function () {{ b.textContent = t; }}, 1800); }}
  function put(b, p) {{ p.then(function () {{ said(b, true); }}, function () {{ said(b, false); }}); }}
  document.addEventListener('click', function (e) {{
    var b = e.target.closest('button'); if (!b) return;
    if (b.hasAttribute('data-copy')) {{
      var el = b.closest('article').querySelector('.letter'), h = '<div>' + el.innerHTML.replace(/<\\/?mark>/g, '') + '</div>';
      put(b, navigator.clipboard.write([new ClipboardItem({{ 'text/html': new Blob([h], {{ type: 'text/html' }}), 'text/plain': new Blob([el.innerText], {{ type: 'text/plain' }}) }})]));
    }} else if (b.hasAttribute('data-copy-subj')) put(b, navigator.clipboard.writeText(b.parentNode.querySelector('b').textContent));
    else if (b.dataset.html) {{
      // Safari needs the clipboard call inside the click, so hand it the pending fetch.
      put(b, navigator.clipboard.write([new ClipboardItem({{ 'text/plain': fetch('/emails/popups/' + b.dataset.html).then(function (r) {{ if (!r.ok) throw 0; return r.text(); }}).then(function (t) {{ return new Blob([t], {{ type: 'text/plain' }}); }}) }})]));
    }}
  }});
}})();
</script></body></html>
'''
    (OUT / "index.html").write_text(doc)


OUT.mkdir(parents=True, exist_ok=True)
confirmation("studio", "Studio Pop-Up", "$100", [])
confirmation("spotlight", "Spotlight Pop-Up", "$250", ["An Instagram post or Reel on our main feed", "An email announcing your pop-up to our full list of 40,000"])
hub()
print("Wrote", *(p.name for p in sorted(OUT.glob("*.html"))))
