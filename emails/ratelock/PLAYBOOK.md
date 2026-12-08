# Rate Lock December playbook

December 4 to 31, 2026. Preview the emails at `/emails/ratelock/` (sections "Dec series") and copy the texts from `sms.md`.

## Automation or broadcast?

**Use automations for audiences 2 to 5, and one broadcast for audience 7.**

- An Arketa broadcast goes to one tag or segment, and the help center doesn't document a way to leave out a tag. You'd have to rebuild every segment before every send, and anyone who joined that morning would still get the email.
- An automation can run a **Conditional** step right before each email or text. Conditionals check the client's tags at that moment, so anyone tagged **Ratelock** stops getting messages from the next step on.
- Audience 7 gets one email, and by definition none of them have bought anything, so a broadcast is fine.

## Step 1: tag everyone who locks (do this first)

**Backfill.** Everyone who bought a membership since November 1 is locked automatically, so they get the tag. Tag them before anything sends.

Not tagged on purpose: the $59 New Client Special 1-week (an intro offer, not a membership) and Active & Fit ($0 insurance plan).

**Ongoing.** New automation, "Rate Lock: tag buyers":
- Trigger: **Client purchased pricing option**. Pick every monthly membership and every 3, 6 and 12-month prepay. Leave out intro offers, packs and drop-ins.
- Action: **Tag**, add `Ratelock`.
- Turn on **Re-enroll**, so a second purchase still tags.
- Turn it on and leave it on until January 1.

Front desk: when someone locks in person, replies KEEP to a text, or sends the confirm email, add the tag by hand.

## Step 2: one automation per audience

Every audience automation uses the same steps. Email A sends when you enroll. Set the first delay so Text 1 lands Tuesday, December 8 (from a Sunday enrollment, 2 days). After that the delays are fixed:

| # | Step | Lands |
| --- | --- | --- |
| 1 | Conditional: Tags is any of `Ratelock` → yes: end | |
| 2 | Email A | On enrollment |
| 3 | Time Delay to Dec 8, then Conditional | |
| 4 | Text 1 | Tue Dec 8, 9 AM |
| 5 | Time Delay 6 days, then Conditional | |
| 6 | Email B | Mon Dec 14, 9 AM |
| 7 | Time Delay 7 days, then Conditional | |
| 8 | Text 2 | Mon Dec 21, 9 AM |
| 9 | Time Delay 6 days, then Conditional | |
| 10 | Email C | Sun Dec 27, 9 AM |
| 11 | Time Delay 4 days, then Conditional | |
| 12 | Email D | Thu Dec 31, 9 AM |
| 13 | Time Delay 7 hours, then Conditional | |
| 14 | Text 3 | Thu Dec 31, 4 PM |

- Put the Conditional **before every send**, not only at the start. That's the check that stops the series once someone locks.
- If Arketa lets you set a **Goal** of "Tag added: Ratelock", set it too as a backup.
- Turn on **Restrict communication actions to specific hours** (9 AM to 7 PM).
- Enroll everyone at the same time. Email C's subjects say "5 days left" and Email D's say "Last day," so someone enrolled late would get them on the wrong day. Don't turn on re-enroll for these four.
- **Older-rate (10a to 10d) runs on its own dates:** Email A Sun Dec 6, B Sun Dec 13, C Sun Dec 20, D Thu Dec 31 at 9 AM. Its countdown images are fixed to those days (26, 19 and 12 days left, then "Last day"), so send each one on its date. Delays: 7 days, 7 days, 11 days.
- **Cancelled (11a to 11d):** Email 11a and Text 1 both go out Mon Dec 7. Skip the Dec 8 text step for this group. Email 11b sends Sun Dec 13 (6 days after 11a) and 11c Sun Dec 20 (7 days later). Their countdowns are fixed at 25, 19 and 12 days left.
- In the other automations, the countdown image is live. It shows the right number of days on the day it's opened, so it's never wrong even if a send slips.

## Who goes in which automation

One person, one automation. Where audiences overlap, the first match wins: **Paused, then Keep $209, then Older-rate, then Cancelled, then Intro, then Guests.**

| # | Automation | Who | Emails | Texts |
| --- | --- | --- | --- | --- |
| 6 | Keep $209 | All-Studio Unlimited at $209, joined before November 1, not paused or canceling, no Ratelock tag. 79 today. They confirm (tap or reply KEEP) or move to $229 on January 1. | 15a, 15b, 15c, 15d | sms.md |
| 2 | Older-rate members | Active (not paused) members paying less than today's price for their plan. No Ratelock tag. | 10a, 10b, 10c, 10d | sms.md |
| 3 | Cancelled members | Had a membership that's canceled or expired, no active membership now. Leave out intro offers (the 1-week special shows up as a canceled subscription). | 11a, 11b, 11c, 11d | sms.md |
| 4 | Intro offers | Bought a paid intro offer ($59 1-week, 2-week), never bought a membership. | 07, 12b, 12c, 12d | sms.md |
| 5 | Paused members | Membership status paused, no Ratelock tag. 17 today. They confirm their rate (tap or reply KEEP). | 13a, 13b, 13c, 13d | sms.md |
| 7 | Guests (broadcast, Tue Dec 8) | Tags any of `Classpass`, `Guest`, `Free Class`, `Eventbrite`, and no membership or class pack ever. | 14 | none |

How to find "paying less than today's price": Arketa segments filter by pricing option, not by price paid. If older-rate members are on their own pricing options, pick those. If they're on current options at a lower price, run the Active subscriptions report, keep rows below the list price, and tag them `RL-Older` to enroll. List prices today: All-Studio $209, Home Studio $189, Couples $359, 12 classes $189, 8 classes $159, 4 classes $99. **Don't count teacher, nurse and frontline discounts** (they pay $10 under list on purpose, tagged `Frontline`).

Enrolling: build each audience as a Client View and enroll it in one step, or bulk-add a temporary tag (`RL-Older`, `RL-Cancelled`, `RL-Intro`, `RL-Paused`) and use the **Client tag added** trigger.

The free class sits under intro offers in Arketa, but UPGRADE25 ("$25 back from your intro offer") doesn't fit someone who paid $0, so free-class clients go to audience 7.

## Replaces the old member sends

Older-rate and $209 members were going to get 04 (Dec 9), 05 (Dec 27) and 06 (Dec 31) as broadcasts. The automation replaces those for them, so don't send both.

## Before Friday

- [ ] Tag the 79 recent buyers, and turn on "Rate Lock: tag buyers".
- [ ] Test-send one email from each automation to yourself. Check `{{clientFirstName}}` fills in and `{{unsubscribe}}` works.
- [ ] Confirm texts can only reach clients with marketing SMS opt-in (Marketing Suite).
- [ ] Decide who handles KEEP replies and confirm emails (steps in sms.md). The confirm buttons open an email to kiel@oakcliffpilates.com. If you make a one-question Arketa form instead, its "Form submitted" trigger can add the Ratelock tag automatically: send the link and I'll swap it in.
