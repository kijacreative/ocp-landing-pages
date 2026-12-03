#!/usr/bin/env python3
"""Build the free class email that Arketa sends after someone fills out the Free Class form.

Arketa form: app.arketa.co/oakcliffpilates/intake-form/c6N23OHSzDyBxTF9vanJ (lead source "freeclass").
The landing page lp.oakcliffpilates.com/freeclass posts to it. Set an Arketa automation on that form
to send this email.

Same white style and blocks as the booking emails (tools/build-booking-emails.py), with a marketing
footer instead of the booking-email one. {{clientFirstName}} is Arketa's merge tag.

Output: emails/freeclass.html

    python3 tools/build-freeclass-email.py
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "emails" / "freeclass.html"

_spec = importlib.util.spec_from_file_location("booking", ROOT / "tools" / "build-booking-emails.py")
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)

INK, SUB, DIM, RULE, CREAM, GOLD_DEEP, IMG = B.INK, B.SUB, B.DIM, B.RULE, B.CREAM, B.GOLD_DEEP, B.IMG
row, spacer, eyebrow, h, p, button, header, amanda, cliff_club, footer, checklist, page = (
    B.row, B.spacer, B.eyebrow, B.h, B.p, B.button, B.header, B.amanda, B.cliff_club, B.footer, B.checklist, B.page)

FREE_CLASS_URL = "https://app.arketa.co/oakcliffpilates/pricing/checkout/UVSrP3zhs14ZtjEh570l"
LANDING = "https://lp.oakcliffpilates.com/freeclass"
SCHEDULE = "https://www.oakcliffpilates.com/class-schedule/"
SUBJECTS = ["Your free class is here, {{clientFirstName}}", "Your first class is on us", "Claim your free reformer class"]
PREHEADER = "Tap to claim your free reformer Pilates class, then book any class at any studio within 30 days."


def build():
    legal = ("You're getting this because you claimed a free class at Oak Cliff Pilates. "
             f'<a href="{B.PREFERENCES_URL}" style="color:{SUB}">Unsubscribe or update your email preferences</a> any time.')
    steps = checklist([
        ("Claim it.", "Tap the button above. It adds your free class to your OCP account."),
        ("Book any class.", "Any class, any studio, in the next 30 days. New to Pilates? Start with OG Reformer Pilates."),
        ("Come 10 minutes early.", "Tell the front desk it's your first time and we'll set you up on the reformer."),
    ])
    bring = checklist([
        ("Grip socks.", "Required on the reformer. No pair? Grab one at the front desk."),
        ("Fitted clothes.", "Leggings and a fitted top. Loose layers catch on the springs."),
        ("Water.", "And skip the big meal right before class."),
    ])
    return (
        header("Free class")
        + row(eyebrow("{{clientFirstName}}, it's on us.", mb=14)
              + h(f'Your free class <span style="color:{GOLD_DEEP}">is ready.</span>', 52, 40, INK, 16)
              + p("Lights down, music up, and a trainer who sets up your reformer for you. Your first reformer "
                  "Pilates class at OCP is free. Tap below to claim it.", 17, SUB, 22)
              + button("Claim my free class", FREE_CLASS_URL, "gold", 0, full=True)
              + p("Good for 30 days. One free class per person.", 13, DIM, 0).replace("margin:0 0 0px", "margin:10px 0 0"),
              34, 26)
        + f'<tr><td style="padding:0"><a href="{FREE_CLASS_URL}"><img src="{IMG}/free-class-1200x600.jpg" width="600" height="300" '
          'alt="Free reformer Pilates class from Oak Cliff Pilates" class="fluid" '
          'style="display:block;width:600px;max-width:100%;height:auto;border:0"></a></td></tr>\n'
        + row(eyebrow("How it works", mb=10) + steps, 30, 26)
        + row(eyebrow("What to bring", mb=10) + bring
              + button("See the class schedule", SCHEDULE, "outline", 22, full=True), 0, 30)
        + row(amanda("We can't wait to meet you. Whether you've done Pilates for years or never touched a reformer, "
                     "you'll fit right in. Come early and say hi."), 0, 30)
        + row(cliff_club(), 0, 34)
        + footer(legal)
    )


def main():
    OUT.write_text(page(SUBJECTS[0], PREHEADER, build()))
    print(f"Wrote {OUT.relative_to(ROOT)}")
    print("Subject lines:", " | ".join(SUBJECTS))


if __name__ == "__main__":
    main()
