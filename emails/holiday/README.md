# OCP holiday offer emails (Dec 2026)

Two offers. Purchase by Dec 24, 2026 at 11:59pm Central; redeem bonus codes by Jan 31, 2027:
- **Gift cards:** every $100 in gift cards gets the buyer a $25 bonus code.
- **20 + 10:** buy a 20-class pack, get a code for the Bonus 10-Pack ($0 at checkout).

Built by `tools/holiday-emails.py` (run `python3 tools/holiday-emails.py`). Edit copy there, not in the HTML. Each email has a plain-text `.txt` next to it.

| File | Type | Sends | Subject | Preview |
|---|---|---|---|---|
| `ocp-holiday-01-launch` | Campaign | Sat Dec 19 | $100 in. $25 back. | Gifts for them, a bonus for you. Plus 30 classes at $18.67 each. |
| `ocp-holiday-02-last-call` | Campaign | Wed Dec 23, evening | Last call. Tomorrow it's gone. | $25 back on gift cards. 30 classes at $18.67. Ends Dec 24. |
| `ocp-holiday-03-bonus-10-pack` | Triggered (20-pack purchase) | On purchase | 10 more classes. On us. | Your code is inside. |
| `ocp-holiday-04-gift-card-bonus` | Triggered (gift cards $100+) | On purchase | You gave. Here's yours. | $25 back for every $100, ready for January. |
| `ocp-holiday-05-bonus-live` | Campaign to code holders | Fri Jan 15 | Your bonus is waiting. | Use it by Jan 31. |

Optional Jan 24 resend of email 05: subject "One week left on your bonus."

## Checkout links

- Gift card ($100): `https://app.arketa.co/oakcliffpilates/pricing/checkout/wcQCbnFwzO4lzu0V9jMX` (01, 02). Buying this triggers email 04.
- 20-pack ($560): `https://app.arketa.co/oakcliffpilates/pricing/checkout/g7KcUgVtiEt8wlwWSZt4` (01, 02). Buying this triggers email 03.

## Bonus codes

Shared codes, pre-filled at checkout with `?ref=`:
- Gift card bonus: **XMAS25**, redeemed at `https://app.arketa.co/oakcliffpilates/gifting?ref=XMAS25` (04, 05).
- Bonus 10-Pack: **XMAS10**, redeemed at `https://app.arketa.co/oakcliffpilates/pricing/checkout/7VMqKsEU9oh3e7baJ8Kl?ref=XMAS10` (03, 05).

## Merge fields

- `{{first_name}}`: Yellowtail greeting in 03 and 04. Set the platform default so an empty name reads "Hey,".
- `{{unsubscribe}}`: marketing unsubscribe link (01, 02, 05). 03 and 04 are transactional and have no unsubscribe line.

## Open placeholders

- [ ] Set XMAS25 and XMAS10 in Arketa to expire after Jan 31, 2027.
- [ ] Booking link: using `https://www.oakcliffpilates.com/class-schedule` for "[booking link]". Confirm the Bonus 10-Pack and retail are reachable from there.
- [ ] Mailing address: using Bishop Arts, 196 W Davis St, Suite 140, Dallas, TX 75208.
- [ ] Confirm with the sender platform that 03 and 04 can go out as transactional (no unsubscribe line).
- [ ] XMAS25 is shared, so "$25 for every $100" depends on Arketa's code limits (uses per client). Confirm a $300 buyer can use it three times.
