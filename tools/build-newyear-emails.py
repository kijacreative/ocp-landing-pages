#!/usr/bin/env python3
"""Build the New Year intro offer emails (campaign: "Same you. Louder year.").

Landing page: lp.oakcliffpilates.com/newyear. Its form posts to the Arketa "New Year 2027 Intro Offers" form
(lead source "NY2027"). Set an Arketa automation on that form to send 01 right away, then 02 to 05.
Stop the sequence the moment someone buys either intro offer; emails/trial takes over from there.

Same white style and blocks as the booking emails (tools/build-booking-emails.py).
{{clientFirstName}} is Arketa's merge tag.

Output: emails/newyear/*.html and emails.json

    python3 tools/build-newyear-emails.py
"""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "emails" / "newyear"

_spec = importlib.util.spec_from_file_location("booking", ROOT / "tools" / "build-booking-emails.py")
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)
INK, SUB, DIM, RULE, CREAM, DEEP, WHITE, IMG = B.INK, B.SUB, B.DIM, B.RULE, B.CREAM, B.GOLD_DEEP, B.WHITE, B.IMG
row, eyebrow, h, p, button, header, footer, page, text_link = (
    B.row, B.eyebrow, B.h, B.p, B.button, B.header, B.footer, B.page, B.text_link)

ACID = "#E8D44C"                       # New Year campaign accent
WEEK = "https://app.arketa.co/oakcliffpilates/pricing/checkout/08dxQyFUSU4GA782eKIz"
TEN = "https://app.arketa.co/oakcliffpilates/pricing/checkout/1oNxHZVRsxdC7ZWnwTBl"
LANDING = "https://lp.oakcliffpilates.com/newyear"
SCHEDULE = "https://www.oakcliffpilates.com/class-schedule"


def utm(url, content):
    return f"{url}?utm_source=arketa&amp;utm_medium=email&amp;utm_campaign=ny27_intro&amp;utm_content={content}"


def strong(t):
    return f'<strong style="color:{INK}">{t}</strong>'


def gold(t):
    return f'<span style="color:{DEEP}">{t}</span>'


def photo(src, alt, href, height):
    return (f'<tr><td style="padding:0"><a href="{href}"><img src="{IMG}/{src}" width="600" height="{height}" alt="{alt}" '
            'class="fluid" style="display:block;width:600px;max-width:100%;height:auto;border:0"></a></td></tr>\n')


def offer(price, name, lines, label, href, kind):
    items = "".join(f'<div style="padding:9px 0;border-top:1px solid #33302A;font-family:{B.FB};font-size:14px;line-height:1.5;'
                    f'color:#C9C2B6">{x}</div>' for x in lines)
    fg, bg, bd = (INK, B.GOLD, B.GOLD) if kind == "gold" else (CREAM, INK, B.GOLD)
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            f'<td bgcolor="{INK}" class="card" style="background:{INK};border-radius:4px;padding:26px 24px 24px">'
            f'<div style="font-family:{B.FD};font-size:76px;line-height:.85;font-weight:700;letter-spacing:-.02em;color:{ACID}">{price}</div>'
            + h(name, 30, 26, CREAM, 14, "h2") + items
            + f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:14px"><tr>'
              f'<td align="center" bgcolor="{bg}" style="background:{bg};border:1px solid {bd};border-radius:2px"><a href="{href}" '
              f'style="display:block;padding:16px 22px 15px;font-family:{B.FD};font-size:16px;line-height:1;font-weight:700;letter-spacing:.08em;'
              f'text-transform:uppercase;color:{fg};text-decoration:none;text-align:center">{label}</a></td></tr></table></td></tr></table>')


def both(c):
    return (row(offer("$59", "1 week unlimited",
                      ["Every class, every studio, for 7 days", "Your week starts at your first class", "One charge. No subscription"],
                      "Get my week", utm(WEEK, c), "gold"), 0, 12)
            + row(offer("$159", "10 classes",
                        ["$15.90 a class", "Any class, any studio", "Good for 30 days"],
                        "Get 10 classes", utm(TEN, c), "outline"), 0, 28))


def numbered(items):
    return B.checklist(items)


CONTACT = (f'Email <a href="mailto:{B.CONTACT_EMAIL}" style="color:{INK};font-weight:600">{B.CONTACT_EMAIL}</a> or text '
           f'<a href="sms:{B.CONTACT_PHONE_E164}" style="color:{INK};font-weight:600;white-space:nowrap">{B.CONTACT_PHONE}</a>. '
           "A real person answers.")
WHY_FORM = "You're getting this because you asked for our new client offers."
WHY_LIST = "You're getting this because you signed up to hear from Oak Cliff Pilates."


def foot(why):
    return footer(f'{why} <a href="{B.PREFERENCES_URL}" style="color:{SUB}">Unsubscribe or update your email preferences</a> any time.')


EMAILS = [
    dict(id="launch", file="00-launch", name="Launch (one send)", audience="Arketa segment: Leads (never purchased)",
         when="Campaign launch day, Tue or Wed, 10am Central",
         subjects=["Same you. Louder year.", "$59. One week. Every class.", "Your first week is $59"],
         preheader="One week of unlimited reformer Pilates for $59. All three studios.",
         body=lambda: (header("New clients")
                       + row(h(f'Same you.<br>{gold("Louder year.")}', 64, 40, INK, 16)
                             + p("No resolutions here. Just a room with the lights down, the music up and a reformer with your name on it. "
                                 "You've been on our list. Come see what it's about.", 17, SUB, 22)
                             + button("Get my week for $59", utm(WEEK, "launch_hero"), "gold", 0, full=True), 34, 28)
                       + photo("newyear-neon-1200x800.jpg", "A client in side plank under the OCP neon sign", utm(WEEK, "launch_photo"), 400)
                       + row(eyebrow("New client offers", mb=0), 30, 14) + both("launch_cards")
                       + row(p(f"New clients only. One intro offer per person. Not sure which? {CONTACT}", 14, DIM, 0), 0, 30) + foot(WHY_LIST))),
    dict(id="offers", file="01-your-offers", name="Your offers", audience="Everyone who submits the form",
         when="Instantly",
         subjects=["Your OCP offers, {{clientFirstName}}", "Here's your way in", "$59 or $159. Your call."],
         preheader="One week unlimited for $59, or 10 classes for $159. Tap to grab yours.",
         body=lambda: (header("Your offers")
                       + row(eyebrow("{{clientFirstName}}, you're in.", mb=14) + h(f'Pick your {gold("way in.")}', 56, 40, INK, 14)
                             + p("You asked, here they are. Both work at Bishop Arts, Uptown and Lower Greenville.", 17, SUB, 0), 34, 22)
                       + both("offers")
                       + row(p(f'{strong("New to Pilates?")} Take the week. {strong("Already know your way around a reformer?")} Take the 10.', 16, SUB, 0), 0, 28)
                       + photo("trial-first-class-setup.jpg", "An OCP trainer helping a client on the reformer", utm(WEEK, "offers_photo"), 375)
                       + row(eyebrow("What happens next", mb=10) + numbered([
                           ("Pick an offer.", "Check out takes a minute."),
                           ("Book a class.", "First time? Start with OG Reformer Pilates."),
                           ("Come 10 to 15 minutes early.", "Bring grip socks. We'll set up your reformer.")])
                           + button("See the schedule", utm(SCHEDULE, "offers_schedule"), "outline", 22, full=True), 30, 30)
                       + row(p(f"Questions? {CONTACT}", 14, SUB, 0), 0, 30) + foot(WHY_FORM))),
    dict(id="first-timer", file="02-first-timer", name="First time? Good.", audience="Form leads who haven't bought",
         when="Day 1, 10am",
         subjects=["First time? Good.", "No, you don't have to be flexible", "What actually happens in class one"],
         preheader="What to wear, where to go and what happens when you walk in.",
         body=lambda: (header("First class")
                       + photo("trial-first-class-setup.jpg", "An OCP trainer laughing with a client on the reformer", utm(WEEK, "first_photo"), 375)
                       + row(h(f'First time? {gold("Good.")}', 56, 40, INK, 14)
                             + p("You don't have to be flexible. You don't have to be fit. You don't have to know what a reformer is. "
                                 "Here's how your first class goes.", 17, SUB, 18)
                             + numbered([
                                 ("You walk in.", "Tell the front desk it's your first time. Come 10 to 15 minutes early."),
                                 ("We set you up.", "We'll set your springs and walk you through the machine before class starts."),
                                 ("The lights go down.", "Your trainer cues every move, and every move has an easier option."),
                                 ("You book the next one.", "Your week is unlimited. Come back tomorrow.")])
                             + button("Get my week for $59", utm(WEEK, "first_cta"), "gold", 22, full=True)
                             + p("Wear something fitted. Grip socks are required, and we sell them at the front desk if you need a pair.", 14, DIM, 0)
                               .replace("margin:0 0 0px", "margin:14px 0 0"), 34, 30)
                       + foot(WHY_FORM))),
    dict(id="which", file="03-which-one", name="Which one's you?", audience="Form leads who haven't bought",
         when="Day 3, 10am",
         subjects=["$59 or $159?", "Do the math", "Which one's you?"],
         preheader="Three classes in a week and the $59 is already under $20 each.",
         body=lambda: (header("Which one")
                       + row(h(f'Which one\'s {gold("you?")}', 56, 40, INK, 14)
                             + p("Two offers. Here's how to choose.", 17, SUB, 20)
                             + compare([("", "1 week", "10 classes"), ("Price", "$59", "$159"), ("Classes", "Unlimited, for 7 days from your first class", "10, good for 30 days"),
                                        ("Per class", "$14.75 if you take 4", "$15.90"),
                                        ("Best for", "First timers", "People who know Pilates")]), 34, 20)
                       + row(button("Get my week for $59", utm(WEEK, "which_week"), "gold", 0, full=True)
                             + button("Get 10 classes for $159", utm(TEN, "which_ten"), "outline", 10, full=True), 0, 26)
                       + row(p(f'{strong("Our advice?")} If you\'re not sure, take the week. Aim for four classes. By the fourth you\'ll know.', 16, SUB, 0), 0, 32)
                       + foot(WHY_FORM))),
    dict(id="amanda", file="04-from-amanda", name="A note from Amanda", audience="Form leads who haven't bought",
         when="Day 6, 5pm",
         subjects=["It started in a park", "From Amanda at OCP", "Come say hi"],
         preheader="Free mat classes, a speaker in the grass, and whoever showed up.",
         body=lambda: (header("From Amanda")
                       + row(f'<img src="{IMG}/animated-amanda.gif" width="96" height="96" alt="Amanda, founder of Oak Cliff Pilates, waving" '
                             'style="display:block;width:96px;height:96px;border:0;border-radius:48px;margin:0 0 22px">'
                             + p("Hey {{clientFirstName}},", 17, INK, 16)
                             + p("In 2016 this was free mat classes at Kidd Springs Park. A speaker in the grass and whoever showed up.", 17, SUB, 16)
                             + p("Now it's three studios. Same idea. You walk in, somebody learns your name, and nobody cares whether you can touch your toes.", 17, SUB, 16)
                             + p("If something's in the way, tell me what it is. Timing, nerves, which studio, all of it. We'll help you figure it out.", 17, SUB, 16)
                             + p(f'And if nothing\'s in the way, <a href="{utm(WEEK, "amanda")}" style="color:{INK};font-weight:700">your first week is $59</a>. '
                                 "Come say hi.", 17, SUB, 20)
                             + p("Amanda", 17, INK, 4, 700) + p(f"Founder, Oak Cliff Pilates", 14, DIM, 18)
                             + p(CONTACT, 14, DIM, 0), 34, 34)
                       + foot(WHY_FORM))),
    dict(id="last", file="05-still-want-in", name="Still want in?", audience="Form leads who haven't bought",
         when="Day 10, 10am (last email in the series)",
         subjects=["Still want in?", "Last one from us about this", "Pick a day"],
         preheader="Your week doesn't start until you walk in. So there's no bad time to grab it.",
         body=lambda: (header("New clients")
                       + row(h(f'Still {gold("want in?")}', 56, 40, INK, 14)
                             + p("This is the last time we'll email you about your intro offer. Here's the thing most people miss:", 17, SUB, 14)
                             + p(strong("Your week starts at your first class, not when you buy it."), 20, INK, 14, 700, "1.4")
                             + p("So you don't need the perfect week. You need one class that fits. Look at the schedule, find it, then grab your week.", 17, SUB, 22)
                             + button("See the schedule", utm(SCHEDULE, "last_schedule"), "outline", 0, full=True)
                             + button("Get my week for $59", utm(WEEK, "last_week"), "gold", 10, full=True), 34, 30)
                       + photo("trial-lower-greenville.jpg", "Reformer class at Oak Cliff Pilates", utm(WEEK, "last_photo"), 750)
                       + foot(WHY_FORM))),
]


def compare(rows):
    out = ""
    for i, (a, b, c) in enumerate(rows):
        head = i == 0
        f = f"font-family:{B.FD};font-size:20px;font-weight:700;text-transform:uppercase;color:{INK}" if head else f"font-family:{B.FB};font-size:14px;color:{SUB}"
        out += (f'<tr><td width="24%" valign="top" style="padding:11px 8px 11px 0;border-top:1px solid {RULE};font-family:{B.FB};font-size:12px;line-height:1.5;font-weight:700;color:{DIM}">{a}</td>'
                f'<td width="38%" valign="top" style="padding:11px 8px;border-top:1px solid {RULE};line-height:1.4;{f}">{b}</td>'
                f'<td width="38%" valign="top" style="padding:11px 0 11px 8px;border-top:1px solid {RULE};line-height:1.4;{f}">{c}</td></tr>')
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-bottom:1px solid {RULE}">{out}</table>'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for e in EMAILS:
        (OUT / f"{e['file']}.html").write_text(page(e["subjects"][0], e["preheader"], e["body"]()))
        print("Wrote", f"emails/newyear/{e['file']}.html")
    (OUT / "emails.json").write_text(json.dumps([{k: v for k, v in e.items() if k != "body"} for e in EMAILS], indent=2) + "\n")


if __name__ == "__main__":
    main()
