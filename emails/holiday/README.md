# OCP holiday offer emails (Dec 2026)

Two offers, both ending Dec 24, 2026 at 11:59pm Central:
- **Gift cards:** every $100 in gift cards gets the buyer a $25 bonus code (valid Jan 15 to Feb 28, 2027).
- **20 + 10:** buy a 20-class pack, get a code for the Bonus 10-Pack ($0 at checkout).

Built by `tools/holiday-emails.py` (run `python3 tools/holiday-emails.py`). Edit copy there, not in the HTML. Each email has a plain-text `.txt` next to it.

| File | Type | Sends | Subject | Preview |
|---|---|---|---|---|
| `ocp-holiday-01-launch` | Campaign | Sat Dec 19 | $100 in. $25 back. | Gifts for them, a bonus for you. Plus 30 classes at $18 each. |
| `ocp-holiday-02-last-call` | Campaign | Wed Dec 23, evening | Last call. Tomorrow it's gone. | $25 back on gift cards. 30 classes at $18. Ends Dec 24. |
| `ocp-holiday-03-bonus-10-pack` | Triggered (20-pack purchase) | On purchase | 10 more classes. On us. | Your code is inside. |
| `ocp-holiday-04-gift-card-bonus` | Triggered (gift cards $100+) | On purchase | You gave. Here's yours. | $25 back for every $100, ready for January. |
| `ocp-holiday-05-bonus-live` | Campaign to code holders | Fri Jan 15 | Your bonus is live. | Use it by Feb 28. |

Optional Feb 21 resend of email 05: subject "One week left on your bonus."

## Bonus codes

Shared codes, pre-filled at checkout with `?ref=`:
- Gift card bonus: **XMAS25**, redeemed at `https://app.arketa.co/oakcliffpilates/gifting?ref=XMAS25` (04, 05).
- Bonus 10-Pack: **XMAS10**, redeemed at `https://app.arketa.co/oakcliffpilates/pricing/checkout/7VMqKsEU9oh3e7baJ8Kl?ref=XMAS10` (03, 05).

## Merge fields

- `{{first_name}}`: Yellowtail greeting in 03 and 04. Set the platform default so an empty name reads "Hey,".
- `{{unsubscribe}}`: marketing unsubscribe link (01, 02, 05). 03 and 04 are transactional and have no unsubscribe line.

## Open placeholders

- [ ] 20-pack price: `$[540]` (01, 02). Arketa checkout `g7KcUgVtiEt8wlwWSZt4` shows $560, which is $18.67 a class, not $18. Lower the price to $540 or change the "$18 a class" copy (01, 02, 03).
- [ ] Bonus 10-Pack redeem window: "Jan 15 to Feb 28, 2027 [confirm window]" (01, 02 fine print; 03 and 05 state it without the flag).
- [ ] Booking link: using `https://www.oakcliffpilates.com/class-schedule` for "[booking link]". Confirm the Bonus 10-Pack and retail are reachable from there.
- [ ] Gift card link: using the Arketa gifting page `https://app.arketa.co/oakcliffpilates/gifting`.
- [ ] Mailing address: using Bishop Arts, 196 W Davis St, Suite 140, Dallas, TX 75208.
- [ ] Confirm with the sender platform that 03 and 04 can go out as transactional (no unsubscribe line).
- [ ] XMAS25 is shared, so "$25 for every $100" depends on Arketa's code limits (uses per client). Confirm a $300 buyer can use it three times.
