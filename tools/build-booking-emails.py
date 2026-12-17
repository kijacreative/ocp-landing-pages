#!/usr/bin/env python3
"""Build the Arketa booking confirmation, class reminder, 3-hour reminder and post-class review emails.

White background, dark text, the OCP type (Khand + Montserrat) with gold accents.
Every send also carries the Cliff Club events block and, until RATELOCK_UNTIL,
a 2027 rate lock banner.

The {{...}} tags are Arketa's handlebars merge tags and stay in the HTML as-is.
Paste each file's HTML into Arketa: Settings > Emails > Booking confirmation / Class reminders.

Output: emails/booking/confirmation.html, reminder.html, reminder-3h.html, review.html and
emails/booking/emails.json for the preview page, which renders both with sample data.

    python3 tools/build-booking-emails.py
"""
import datetime
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "emails" / "booking"
IMG = "https://lp.oakcliffpilates.com/emails/img"

# The rate lock banner shows in builds made before this date. Arketa keeps the HTML you paste,
# so after Jan 1 run this again and re-paste all three emails to take the banner out.
RATELOCK_UNTIL = datetime.date(2027, 1, 1)
RATELOCK_URL = "https://lp.oakcliffpilates.com/ratelock"
# Studio picker / redirect to each studio's Google review page (RevuBlast). The review email's 4 and 5 star
# links add ?location={{classLocation}} so it goes straight to the studio they attended.
GOOGLE_REVIEW_URL = "https://lp.oakcliffpilates.com/review"
# Where the review email's referral link sends friends: the Arketa checkout for the referral offer.
# The client's code rides along as ?ref=, the way Arketa's own referral links pass it.
REFERRAL_URL = "https://app.arketa.co/oakcliffpilates/pricing/checkout/08dxQyFUSU4GA782eKIz"
SHOW_RATELOCK = datetime.date.today() < RATELOCK_UNTIL

# ── Contact, links ───────────────────────────────────────────────────────
SITE = "https://www.oakcliffpilates.com"
EVENTS_URL = f"{SITE}/events"
PRIVACY_URL = f"{SITE}/privacy-policy"
TERMS_URL = f"{SITE}/terms-conditions"
CONTACT_EMAIL = "info@oakcliffpilates.com"
CONTACT_PHONE, CONTACT_PHONE_E164 = "(469) 949-5306", "+14699495306"     # from oakcliffpilates.com/faq
# Arketa's client account page, where clients turn marketing emails on or off.
PREFERENCES_URL = "https://app.arketa.co/oakcliffpilates/account/account"
SOCIAL = [("Instagram", "@oakcliffpilates", "https://www.instagram.com/oakcliffpilates/"),
          ("Cliff Club", "@cliff.club", "https://www.instagram.com/cliff.club/")]
STUDIOS = [("Bishop Arts", "196 W Davis St, Suite 140", "196 W Davis St, Suite 140, Dallas, TX 75208"),
           ("Uptown", "2222 McKinney Ave #160", "2222 McKinney Ave #160, Dallas, TX 75201"),
           ("Lower Greenville", "2000 Greenville Ave", "2000 Greenville Ave, Dallas, TX 75206")]

# ── Tokens (light) ───────────────────────────────────────────────────────
WHITE, INK, SUB, DIM = "#FFFFFF", "#0B0B0B", "#3A372F", "#6E6A63"
RULE, CREAM, PAPER = "#E4DED4", "#F4EFE6", "#FBF8F2"
GOLD, GOLD_DEEP, GOLD_WARM = "#C9A24A", "#8E6B2A", "#E9C977"
PINK = "#E63995"                       # Cliff Club only
FD = "Khand,'Arial Narrow',Arial,sans-serif"
FB = "Montserrat,'Helvetica Neue',Helvetica,Arial,sans-serif"
PX = 36


# ── Blocks ───────────────────────────────────────────────────────────────

def row(inner, pt=0, pb=0, bg=None, extra=""):
    bga = f' bgcolor="{bg}"' if bg else ""
    bgc = f"background:{bg};" if bg else ""
    return f'<tr><td class="px"{bga} style="{bgc}padding:{pt}px {PX}px {pb}px;{extra}">{inner}</td></tr>\n'


def spacer(h):
    return f'<tr><td height="{h}" style="height:{h}px;font-size:0;line-height:0">&nbsp;</td></tr>\n'


def eyebrow(text, color=GOLD_DEEP, mb=12):
    return (f'<div style="font-family:{FB};font-size:11px;line-height:1.4;font-weight:700;letter-spacing:.22em;'
            f'text-transform:uppercase;color:{color};margin:0 0 {mb}px">{text}</div>')


def h(text, size, msize, color=INK, mb=14, tag="h1", lh=".9"):
    return (f'<{tag} class="d{msize}" style="margin:0 0 {mb}px;font-family:{FD};font-size:{size}px;line-height:{lh};'
            f'font-weight:700;letter-spacing:-.01em;text-transform:uppercase;color:{color}">{text}</{tag}>')


def p(text, size=16, color=SUB, mb=14, weight=400, lh="1.6"):
    return (f'<p style="margin:0 0 {mb}px;font-family:{FB};font-size:{size}px;line-height:{lh};font-weight:{weight};'
            f'color:{color}">{text}</p>')


def button(label, href, kind="gold", mt=0, full=False):
    bg, fg, bd = {"gold": (GOLD, INK, GOLD), "dark": (INK, WHITE, INK), "outline": (WHITE, INK, INK)}[kind]
    width = ' width="100%"' if full else ""
    return (f'<table role="presentation"{width} cellpadding="0" cellspacing="0" border="0" style="margin-top:{mt}px"><tr>'
            f'<td align="center" bgcolor="{bg}" style="background:{bg};border:1px solid {bd};border-radius:2px">'
            f'<a href="{href}" style="display:block;padding:16px 22px 15px;font-family:{FD};font-size:16px;line-height:1;'
            f'font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:{fg};text-decoration:none;'
            f'text-align:center">{label}</a></td></tr></table>')


def text_link(label, href, color=INK):
    return (f'<a href="{href}" style="font-family:{FB};font-size:14px;line-height:1.5;font-weight:600;color:{color};'
            f'text-decoration:underline">{label}</a>')


def ratelock_banner():
    if not SHOW_RATELOCK:
        return ""
    return (f"<!-- RATE LOCK BANNER: remove after Dec 31, 2026 (or rebuild after Jan 1) -->\n"
            f'<tr><td bgcolor="{INK}" style="background:{INK};padding:0">'
            f'<a href="{RATELOCK_URL}" style="display:block;text-decoration:none;padding:14px {PX}px">'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
            f'<td valign="middle" style="font-family:{FB};font-size:13px;line-height:1.4;color:{CREAM}">'
            f'<span style="font-family:{FD};font-size:18px;line-height:1;font-weight:700;letter-spacing:.02em;'
            f'text-transform:uppercase;color:{GOLD_WARM}">Lock your rate for 2027.</span><br>'
            f'Choose your plan by Dec 31 and today\'s price holds all year.</td>'
            f'<td valign="middle" align="right" style="padding-left:12px;white-space:nowrap;font-family:{FD};font-size:15px;'
            f'line-height:1;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:{GOLD}">Lock it &rarr;</td>'
            f"</tr></table></a></td></tr>\n<!-- /RATE LOCK BANNER -->\n")


def header(tag):
    return row(
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
        f'<td valign="middle"><a href="{SITE}" style="text-decoration:none;white-space:nowrap">'
        f'<img src="{IMG}/ocp-logo-emails.png" width="44" height="44" alt="Oak Cliff Pilates" '
        'style="display:inline-block;vertical-align:middle;width:44px;height:44px;border:0">'
        f'<span style="display:inline-block;vertical-align:middle;padding-left:12px;font-family:{FB};font-size:11px;'
        f'line-height:1;font-weight:700;letter-spacing:.3em;text-transform:uppercase;color:{INK}">Oak Cliff Pilates</span></a></td>'
        f'<td valign="middle" align="right" style="font-family:{FB};font-size:10px;line-height:1;font-weight:700;'
        f'letter-spacing:.18em;text-transform:uppercase;color:{GOLD_DEEP}">{tag}</td></tr></table>',
        20, 20, extra=f"border-bottom:1px solid {RULE};")


def detail(label, value):
    return (f'<tr><td valign="top" width="96" style="padding:12px 12px 12px 0;border-top:1px solid {RULE};font-family:{FB};'
            f'font-size:10px;line-height:1.6;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:{DIM}">{label}</td>'
            f'<td valign="top" style="padding:12px 0;border-top:1px solid {RULE};font-family:{FB};font-size:15px;line-height:1.5;'
            f'color:{INK}">{value}</td></tr>')


def class_card(primary_label="View class details"):
    """The booked class: image, details, actions. All values are Arketa merge tags."""
    details = (detail("Class", "<strong>{{className}}</strong>")
               + "{{#if instructorName}}" + detail("Trainer", "{{instructorName}}") + "{{/if}}"
               + detail("When", "{{classStartDateTimeOnly}}")
               + detail("Where", "<strong>{{classLocation}}</strong><br>"
                        f'<a href="{{{{classLocationMapLink}}}}" style="color:{INK};text-decoration:underline">{{{{classLocationAddress}}}}</a>'))
    calendar = (f'<div style="padding-top:16px;font-family:{FB};font-size:13px;line-height:1.6;color:{DIM}">Add to calendar: '
                + text_link("Google", "{{addToGoogleCalendarLink}}") + " &nbsp;&middot;&nbsp; "
                + text_link("Apple", "{{addToAppleCalendarLink}}") + "</div>")
    return (
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
        f'style="border:1px solid {RULE};border-radius:4px;border-collapse:separate"><tr><td style="padding:0">'
        "{{#if classImage}}"
        '<img src="{{classImage}}" width="526" alt="{{className}}" class="fluid" '
        'style="display:block;width:100%;max-width:526px;height:auto;border:0;border-radius:4px 4px 0 0">'
        "{{/if}}"
        f'</td></tr><tr><td class="card" style="padding:22px 24px 24px">'
        + h("{{className}}", 34, 28, INK, 6, "h2")
        + "{{#if instructorName}}" + p("with {{instructorName}}", 15, SUB, 14) + "{{/if}}"
        + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + details + "</table>"
        + button(primary_label, "{{classCheckoutUrl}}", "gold", 20, full=True)
        + button("Invite a friend to join you", "{{classCheckoutUrl}}", "outline", 10, full=True)
        + calendar
        + "</td></tr></table>")


def cancel_note(text="Can't make it?"):
    return p(f'{text} {text_link("Cancel your reservation", "{{cancelReservationLink}}", SUB)} so someone else '
             "can take your spot.", 13, DIM, 0)


def referral():
    """Arketa referral program when it's on; otherwise, share the class link."""
    return (
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
        f'<td bgcolor="{CREAM}" class="card" style="background:{CREAM};border-radius:4px;padding:26px 24px">'
        + eyebrow("Invite a friend")
        + h("Pilates is better with a friend.", 30, 26, INK, 12, "h2")
        + "{{#if clientReferralLink}}"
        + p("{{clientReferralOfferText}}", 15, SUB, 14)
        + "{{#if clientReferralAmount}}"
        + f'<div style="font-family:{FD};font-size:44px;line-height:.9;font-weight:700;color:{GOLD_DEEP};margin:0 0 12px">{{{{clientReferralAmount}}}}</div>'
        + "{{/if}}"
        + "{{#if clientReferralCode}}"
        + f'<div style="font-family:{FB};font-size:12px;line-height:1.4;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:{DIM};margin:0 0 6px">Your code</div>'
        + f'<div style="display:inline-block;margin:0 0 16px;padding:10px 16px 8px;border:2px dashed {INK};border-radius:2px;'
          f'font-family:{FD};font-size:28px;line-height:1;font-weight:700;letter-spacing:.04em;color:{INK}">{{{{clientReferralCode}}}}</div>'
        + "{{/if}}"
        + button("Share your link", "{{clientReferralLink}}", "dark")
        + "{{else}}"
        + p("Send them this class and book side by side. First timers get an intro offer.", 15, SUB, 16)
        + button("Invite a friend", "{{classCheckoutUrl}}", "dark")
        + "{{/if}}"
        + "</td></tr></table>")


def amanda(lead, ask="Questions before class?"):
    return (
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
        '<td class="stack" valign="top" width="120" style="padding:0 20px 0 0">'
        f'<img src="{IMG}/animated-amanda.gif" width="120" height="120" alt="Amanda, founder of Oak Cliff Pilates, waving" '
        'style="display:block;width:120px;height:120px;border:0;border-radius:60px"></td>'
        '<td class="stack" valign="top" style="padding:0">'
        + eyebrow("A note from Amanda", mb=8)
        + p(lead, 16, INK, 12)
        + p(f'{ask} Email <a href="mailto:{CONTACT_EMAIL}" style="color:{INK};font-weight:600">{CONTACT_EMAIL}</a> '
            f'or text <a href="sms:{CONTACT_PHONE_E164}" style="color:{INK};font-weight:600;white-space:nowrap">{CONTACT_PHONE}</a>. '
            "A real person will get back to you.", 14, SUB, 10)
        + p("Amanda and the whole OCP team", 14, DIM, 0, 600)
        + "</td></tr></table>")


def cliff_club():
    """Upcoming events, in Cliff Club colors: in every booking email."""
    word = (
        '<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
        f'<td bgcolor="{CREAM}" style="background:{CREAM};padding:7px 10px 4px;font-family:{FD};font-size:30px;line-height:1;'
        f'font-weight:700;letter-spacing:-.01em;text-transform:uppercase;color:{INK}">Cliff</td>'
        '<td width="6" style="font-size:0">&nbsp;</td>'
        f'<td bgcolor="{PINK}" style="background:{PINK};padding:7px 10px 4px;font-family:{FD};font-size:30px;line-height:1;'
        f'font-weight:700;letter-spacing:-.01em;text-transform:uppercase;color:{INK}">Club</td></tr></table>')
    return (
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
        f'<td bgcolor="{INK}" class="card" style="background:{INK};border-radius:4px;padding:28px 24px">'
        + word
        + f'<div style="font-family:{FB};font-size:10px;line-height:1.4;font-weight:700;letter-spacing:.22em;text-transform:uppercase;'
          f'color:{GOLD};margin:10px 0 18px">By Oak Cliff Pilates</div>'
        + h("Check out our upcoming events.", 30, 26, CREAM, 10, "h2")
        + p("DJ mat classes, pop-ups, Pilates in the Park and more. Bring a friend.", 15, "#C9C2B6", 18)
        + '<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
          f'<td bgcolor="{PINK}" style="background:{PINK};border-radius:2px"><a href="{EVENTS_URL}" style="display:block;'
          f'padding:15px 22px 14px;font-family:{FD};font-size:16px;line-height:1;font-weight:700;letter-spacing:.08em;'
          f'text-transform:uppercase;color:{INK};text-decoration:none">See upcoming events</a></td></tr></table>'
        + "</td></tr></table>")


def footer(legal=None):
    """legal: the "why you got this" line. Defaults to the booking-email wording."""
    studios = "".join(
        f'<td class="stack loc" valign="top" width="33%" style="padding:0 12px 0 0">'
        f'<a href="https://www.google.com/maps/search/?api=1&amp;query=Oak+Cliff+Pilates+'
        f'{q.replace(" ", "+").replace(",", "%2C").replace("#", "%23")}" style="display:block;text-decoration:none;color:{INK}">'
        f'<div style="font-family:{FD};font-size:17px;line-height:1;font-weight:700;text-transform:uppercase;color:{INK}">{n}</div>'
        f'<div style="font-family:{FB};font-size:12px;line-height:1.45;color:{DIM};padding-top:4px">{a}</div></a></td>'
        for n, a, q in STUDIOS)
    social = " &nbsp;&middot;&nbsp; ".join(
        f'<a href="{u}" style="color:{INK};text-decoration:none;font-weight:600">{n} <span style="color:{DIM};font-weight:400">{hnd}</span></a>'
        for n, hnd, u in SOCIAL)
    if legal is None:
        legal = (f'This is a booking email about your reservation, so it still sends if you unsubscribe from marketing. '
                 f'To stop marketing emails, <a href="{PREFERENCES_URL}" style="color:{SUB}">unsubscribe or update your email preferences</a> '
                 f'in your Oak Cliff Pilates account.')
    links = " &nbsp;&middot;&nbsp; ".join(
        f'<a href="{u}" style="color:{SUB};text-decoration:underline">{t}</a>'
        for t, u in [("Unsubscribe", PREFERENCES_URL), ("Privacy Policy", PRIVACY_URL), ("Terms", TERMS_URL)])
    return (
        row('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>' + studios + "</tr></table>",
            26, 20, PAPER, f"border-top:1px solid {RULE};")
        + row(f'<div style="font-family:{FB};font-size:13px;line-height:1.6;color:{INK}">{social}</div>', 0, 18, PAPER)
        + row(f'<div style="font-family:{FB};font-size:11px;line-height:1.6;color:{DIM};padding-top:16px;border-top:1px solid {RULE}">'
              f'{legal}<br><br>{links}<br><br>Oak Cliff Pilates &middot; Dallas, TX</div>', 0, 30, PAPER))


def page(title, preheader, body):
    pad = "&#847;&zwnj;&nbsp;" * 60
    return f"""<!DOCTYPE html>
<html lang="en" xmlns="http://www.w3.org/1999/xhtml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="x-apple-disable-message-reformatting">
<meta name="format-detection" content="telephone=no, date=no, address=no, email=no">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>{title}</title>
<!--[if mso]><noscript><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml></noscript><![endif]-->
<link href="https://fonts.googleapis.com/css2?family=Khand:wght@600;700&family=Montserrat:wght@400;600;700&display=swap" rel="stylesheet">
<style>
  body{{margin:0;padding:0;width:100%!important;-webkit-text-size-adjust:100%;-ms-text-size-adjust:100%}}
  table{{border-collapse:collapse;mso-table-lspace:0;mso-table-rspace:0}}
  img{{border:0;outline:none;text-decoration:none;-ms-interpolation-mode:bicubic}}
  a[x-apple-data-detectors]{{color:inherit!important;text-decoration:none!important}}
  @media only screen and (max-width:620px){{
  .container{{width:100%!important}}
  .px{{padding-left:20px!important;padding-right:20px!important}}
  .card{{padding-left:18px!important;padding-right:18px!important}}
  .stack{{display:block!important;width:100%!important;box-sizing:border-box;padding:0 0 14px!important}}
  .fluid{{width:100%!important;height:auto!important}}
  .d40{{font-size:40px!important}} .d28{{font-size:28px!important}} .d26{{font-size:26px!important}}
  }}
</style>
</head>
<body style="margin:0;padding:0;background:{WHITE}" bgcolor="{WHITE}">
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:{WHITE}">{preheader}{pad}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{WHITE}" style="background:{WHITE}">
<tr><td align="center" style="padding:0">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" class="container" width="600" cellpadding="0" cellspacing="0" border="0" bgcolor="{WHITE}" style="width:600px;max-width:600px;background:{WHITE}">
{body}</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr>
</table>
</body>
</html>
"""


# ── Emails ───────────────────────────────────────────────────────────────

def confirmation():
    return (
        ratelock_banner()
        + header("Booking confirmed")
        + row(eyebrow("{{clientFirstName}}, you're booked.", mb=14)
              + h(f'See you <span style="color:{GOLD_DEEP}">{{{{classDayOfWeek}}}}.</span>', 52, 40, INK, 16)
              + p("You have successfully booked <strong style=\"color:" + INK + "\">{{className}}</strong>. "
                  "We look forward to seeing you {{classDayOfWeek}}.", 17, SUB, 0), 34, 26)
        + row(class_card(), 0, 14)
        + row(cancel_note(), 0, 30)
        + "{{#if classDescription}}"
        + row(eyebrow("About this class") + h("{{className}}", 30, 26, INK, 10, "h2")
              + p("{{classDescription}}", 15, SUB, 0), 4, 30, extra=f"border-top:1px solid {RULE};padding-top:28px;")
        + "{{/if}}"
        # Arketa's own confirmation text (Settings) and any per-class confirmation note. Hidden when empty.
        + "{{#if partnerConfirmationEmailBody}}" + row(p("{{partnerConfirmationEmailBody}}", 15, SUB, 0), 0, 18) + "{{/if}}"
        + "{{#if emailConfirmation}}" + row(p("{{emailConfirmation}}", 15, SUB, 0), 0, 18) + "{{/if}}"
        + spacer(8)
        + row(referral(), 0, 30)
        + row(amanda("Thank you for booking with us. Whether this is your first class or your hundredth, we're so glad "
                     "you're here. Come early, say hi, and let us know how we can make it great."), 0, 30)
        + row(cliff_club(), 0, 34)
        + footer()
    )


def checklist(items):
    rows = "".join(
        f'<tr><td valign="top" width="30" style="padding:10px 0;border-top:1px solid {RULE};font-family:{FD};font-size:18px;'
        f'line-height:1.2;font-weight:700;color:{GOLD_DEEP}">{i:02d}</td>'
        f'<td valign="top" style="padding:10px 0;border-top:1px solid {RULE};font-family:{FB};font-size:14px;line-height:1.55;color:{SUB}">'
        f'<strong style="color:{INK}">{t}</strong> {d}</td></tr>'
        for i, (t, d) in enumerate(items, 1))
    return ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
            f'style="border-bottom:1px solid {RULE}">' + rows + "</table>")


def reminder():
    know = checklist([
        ("Arrive 10 minutes early.", "Time to check in, find your reformer and get set up."),
        ("Bring grip socks.", "They're required on the reformer. Forgot? Grab a pair at the front desk."),
        ("Wear something fitted.", "Loose clothes catch on the springs and straps."),
        ("Bring water.", "You'll want it."),
    ])
    return (
        ratelock_banner()
        + header("Class reminder")
        + row(eyebrow("{{clientFirstName}}, your class is coming up.", mb=14)
              + h(f'See you <span style="color:{GOLD_DEEP}">{{{{classDayOfWeek}}}}.</span>', 52, 40, INK, 16)
              + p("Just a reminder: you're booked for <strong style=\"color:" + INK + "\">{{className}}</strong>. "
                  "Here's everything you need.", 17, SUB, 0), 34, 26)
        + row(class_card(), 0, 14)
        + row(cancel_note("Plans changed?"), 0, 30)
        + row(eyebrow("Before you come in") + know, 0, 30)
        + row(referral(), 0, 30)
        + row(amanda("We can't wait to see you. If anything comes up before class, reach out and we'll help."), 0, 30)
        + row(cliff_club(), 0, 34)
        + footer()
    )


def today_card():
    """Class today: the time big, where to go, one tap to directions. No calendar links this close to class."""
    return (
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
        f'style="border:1px solid {INK};border-radius:4px;border-collapse:separate"><tr>'
        '<td class="card" style="padding:22px 24px 24px">'
        + eyebrow("Today", mb=8)
        + h("{{classStartDateTimeOnly}}", 40, 32, INK, 10, "div", "1")
        + p("<strong style=\"color:" + INK + "\">{{className}}</strong>"
            "{{#if instructorName}} with {{instructorName}}{{/if}}", 16, SUB, 16)
        + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
          f'<td style="padding:14px 0 0;border-top:1px solid {RULE}">'
        + p("<strong style=\"color:" + INK + "\">{{classLocation}}</strong><br>{{classLocationAddress}}", 15, SUB, 0)
        + "</td></tr></table>"
        + button("Get directions", "{{classLocationMapLink}}", "gold", 18, full=True)
        + button("View class details", "{{classCheckoutUrl}}", "outline", 10, full=True)
        + "</td></tr></table>")


def reminder_3h():
    know = checklist([
        ("Leave a little early.", "Aim to walk in 10 minutes before class to check in and get set up."),
        ("Grip socks and water.", "Socks are required on the reformer. Forgot yours? Grab a pair at the front desk."),
        ("Fitted clothes.", "Loose layers catch on the springs and straps."),
    ])
    late = p(f'<strong style="color:{INK}">Running late or can\'t find us?</strong> Text '
             f'<a href="sms:{CONTACT_PHONE_E164}" style="color:{INK};font-weight:600;white-space:nowrap">{CONTACT_PHONE}</a> '
             "and we'll help.", 14, SUB, 0)
    return (
        ratelock_banner()
        + header("Class today")
        + row(eyebrow("{{clientFirstName}}, it's almost time.", mb=14)
              + h(f'See you <span style="color:{GOLD_DEEP}">soon.</span>', 52, 40, INK, 16)
              + p("<strong style=\"color:" + INK + "\">{{className}}</strong> starts in about 3 hours. "
                  "Here's where to go.", 17, SUB, 0), 34, 26)
        + row(today_card(), 0, 14)
        + row(cancel_note("Can't make it after all?"), 0, 30)
        + row(eyebrow("Quick checklist") + know, 0, 22)
        + row(late, 0, 32)
        + row(cliff_club(), 0, 34)
        + footer()
    )


def star_href(n):
    """1 to 3 stars: Arketa's private rating page. 4 or 5: the Google review link for the studio they
    attended, via /review?location=, which skips the picker when it recognizes the location."""
    if n >= 4:
        return f"{GOOGLE_REVIEW_URL}?location={{{{classLocation}}}}&amp;rating={n}"
    return "{{customerReviewUrl}}"


def stars():
    """Five gold stars, each its own link (see star_href), with a not great / loved it scale under them."""
    cells = "".join(
        f'<td align="center" style="padding:0 3px"><a href="{star_href(n)}" title="{n} of 5 stars" '
        f'style="display:block;width:46px;font-family:Arial,sans-serif;font-size:42px;line-height:48px;color:{GOLD};'
        f'text-decoration:none">&#9733;</a></td>'
        for n in range(1, 6))
    scale = (f'<tr><td colspan="2" align="left" style="padding-top:4px;font-family:{FB};font-size:11px;line-height:1.4;color:{DIM}">Not great</td>'
             '<td></td>'
             f'<td colspan="2" align="right" style="padding-top:4px;font-family:{FB};font-size:11px;line-height:1.4;color:{DIM}">Loved it</td></tr>')
    return ('<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="margin:0 auto"><tr>'
            + cells + "</tr>" + scale + "</table>")


def rating_card():
    """The class they took, with the stars. Values are the review email's Arketa merge tags."""
    return (
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" '
        f'style="border:1px solid {RULE};border-radius:4px;border-collapse:separate"><tr><td style="padding:0">'
        "{{#if classImage}}"
        '<img src="{{classImage}}" width="526" alt="{{className}}" class="fluid" '
        'style="display:block;width:100%;max-width:526px;height:auto;border:0;border-radius:4px 4px 0 0">'
        "{{/if}}"
        f'</td></tr><tr><td class="card" style="padding:22px 24px 26px">'
        + h("{{className}}", 34, 28, INK, 6, "h2")
        + "{{#if instructorName}}" + p("with {{instructorName}}", 15, SUB, 4) + "{{/if}}"
        + p("{{classStartDateTime}}", 14, DIM, 20)
        + f'<div style="padding:22px 0 0;border-top:1px solid {RULE}">'
        + f'<div style="font-family:{FB};font-size:11px;line-height:1.4;font-weight:700;letter-spacing:.22em;'
          f'text-transform:uppercase;color:{GOLD_DEEP};margin:0 0 10px;text-align:center">Tap a star</div>'
        + stars()
        + "</div></td></tr></table>")


def review_referral():
    """The review template's referral tags: offer text, code, and a link to the referral offer's
    Arketa checkout with the client's code in ?ref=."""
    link = REFERRAL_URL + "?ref={{clientReferralCode}}"
    return (
        "{{#if clientReferralCode}}"
        f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'
        f'<td bgcolor="{CREAM}" class="card" style="background:{CREAM};border-radius:4px;padding:26px 24px">'
        + eyebrow("Share with a friend")
        + h("Bring someone next time.", 30, 26, INK, 12, "h2")
        + "{{#if clientReferralOfferText}}" + p("{{clientReferralOfferText}}", 15, SUB, 16) + "{{/if}}"
        + f'<div style="font-family:{FB};font-size:12px;line-height:1.4;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:{DIM};margin:0 0 6px">Your code</div>'
        + f'<div style="display:inline-block;margin:0 0 16px;padding:10px 16px 8px;border:2px dashed {INK};border-radius:2px;'
          f'font-family:{FD};font-size:28px;line-height:1;font-weight:700;letter-spacing:.04em;color:{INK}">{{{{clientReferralCode}}}}</div>'
        + button("Share your link", link, "dark")
        + p(f'Or send them this link: <a href="{link}" style="color:{SUB};word-break:break-all">{link}</a>', 12, DIM, 0)
          .replace("margin:0 0 0px", "margin:12px 0 0")
        + "</td></tr></table>"
        + "{{/if}}")


def review():
    legal = ("You're getting this because you took a class at Oak Cliff Pilates. "
             f'To stop marketing emails, <a href="{PREFERENCES_URL}" style="color:{SUB}">unsubscribe or update your email preferences</a> '
             "in your Oak Cliff Pilates account.")
    return (
        ratelock_banner()
        + header("Class review")
        + row(eyebrow("Thanks for coming in.", mb=14)
              + h(f'How did <span style="color:{GOLD_DEEP}">we do?</span>', 52, 40, INK, 16)
              + p("Please rate your recent <strong style=\"color:" + INK + "\">{{className}}</strong> class with us. "
                  "It takes a few seconds, and every rating goes straight to our trainers.", 17, SUB, 0), 34, 26)
        + row(rating_card(), 0, 30)
        + row(review_referral(), 0, 30)
        + row(amanda("Thank you for spending part of your day with us. Every rating and note gets read by our team.",
                     "Something we could do better?"), 0, 30)
        + row(cliff_club(), 0, 34)
        + footer(legal)
    )


EMAILS = [
    dict(id="confirmation", file="confirmation", name="Booking confirmation", trigger="Right after a client books a class",
         build=confirmation,
         subjects=["You're booked: {{className}} {{classDayOfWeek}}", "See you {{classDayOfWeek}}, {{clientFirstName}}"],
         preheader="Your class details, calendar links and how to invite a friend."),
    dict(id="reminder", file="reminder", name="Class reminder", trigger="The earlier reminder, e.g. the day before (timing set in Arketa)",
         build=reminder,
         subjects=["Reminder: {{className}} {{classDayOfWeek}}", "See you {{classDayOfWeek}}, {{clientFirstName}}"],
         preheader="Your class details, what to bring and where to go."),
    dict(id="reminder-3h", file="reminder-3h", name="3-hour reminder", trigger="3 hours before class",
         build=reminder_3h,
         subjects=["Today: {{className}} at {{classLocation}}", "See you soon, {{clientFirstName}}"],
         preheader="Your class starts in about 3 hours. Time, address and directions inside."),
    dict(id="review", file="review", name="Write a review", trigger="After a client's class (Arketa's review email)",
         build=review,
         subjects=["How was {{className}}?", "Quick one: how did we do?"],
         preheader="Tap a star to rate your class. It takes a few seconds."),
]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = []
    for e in EMAILS:
        (OUT / f"{e['file']}.html").write_text(page(e["subjects"][0], e["preheader"], e["build"]()))
        manifest.append({k: e[k] for k in ("id", "file", "name", "trigger", "subjects", "preheader")})
    (OUT / "emails.json").write_text(json.dumps({"ratelock": SHOW_RATELOCK, "emails": manifest}, indent=2) + "\n")
    print(f"Wrote {len(EMAILS)} emails to {OUT.relative_to(ROOT)} (rate lock banner {'on' if SHOW_RATELOCK else 'off'})")


if __name__ == "__main__":
    main()
