# OCP holiday offer emails (Dec 2026)

Two offers. Purchase by Dec 24, 2026 at 11:59pm Central; redeem bonus codes by Jan 31, 2027:
- **Gift cards:** every $100 in gift cards gets the buyer a $25 bonus code.
- **20 + 10:** one $560 bundle puts 30 classes (20 plus 10 more on us) in the buyer's account. No code.

Email 01 uses two graphics, `emails/img/holiday-gift-card-mock.jpg` and `emails/img/holiday-20-plus-10-graphic.jpg`, drawn in `tools/holiday-email-art.html` and rendered by `tools/render-holiday-email-art.sh`.

Email 02 uses the animated gift card, `emails/img/gift-card-envelope-pink.gif`, drawn in `tools/gift-card-envelope.html` and rendered by `tools/render-gift-card-envelope-gif.py` (stills, pink and gold: `tools/render-gift-card-envelope.sh`).

Built by `tools/holiday-emails.py` (run `python3 tools/holiday-emails.py`). Edit copy there, not in the HTML. Each email has a plain-text `.txt` next to it.

| File | Type | Sends | Subject | Preview |
|---|---|---|---|---|
| `ocp-holiday-01-launch` | Campaign | Sat Dec 19 | $100 in. $25 back. | Gifts for them, a bonus for you. Plus 30 classes at $18.67 each. |
| `ocp-holiday-02-last-call` | Campaign | Wed Dec 23, evening | Last call. Tomorrow it's gone. | $25 back on gift cards. 30 classes at $18.67. Ends Dec 24. |
| `ocp-holiday-03-20-plus-10` | Triggered (20 + 10 bundle purchase), optional | On purchase | 30 classes. All yours. | Your 20 + 10 is in your account. |
| `ocp-holiday-04-gift-card-bonus` | Triggered (gift cards $100+) | On purchase | You gave. Here's yours. | $25 back for every $100, ready for January. |
| `ocp-holiday-05-bonus-live` | Campaign to code holders | Fri Jan 15 | Your bonus is waiting. | Use it by Jan 31. |

Optional Jan 24 resend of email 05: subject "One week left on your bonus."

## Checkout links

- Gift card ($100): `https://app.arketa.co/oakcliffpilates/pricing/checkout/wcQCbnFwzO4lzu0V9jMX` (01, 02). Buying this triggers email 04.
- Holiday 20 + 10 bundle ($560): `https://app.arketa.co/oakcliffpilates/pricing/checkout/hajtOfqaPLR2JxivMkaZ` (01, 02). Buying this triggers email 03.

## Bonus codes

Shared codes, pre-filled at checkout with `?ref=`:
- Gift card bonus: **XMAS25**, redeemed at `https://app.arketa.co/oakcliffpilates/gifting?ref=XMAS25` (04, 05).

## Merge fields

- `{{first_name}}`: Yellowtail greeting in 03 and 04. Set the platform default so an empty name reads "Hey,".
- `{{unsubscribe}}`: marketing unsubscribe link (01, 02, 05). 03 and 04 are transactional and have no unsubscribe line.

## Open placeholders

- [ ] Set XMAS25 in Arketa to expire after Jan 31, 2027. XMAS10 is no longer used.
- [ ] Class expiration for the 20 + 10 bundle is not stated in the emails. Add it if the bundle's classes expire.
- [ ] Booking link: using `https://www.oakcliffpilates.com/class-schedule` for "[booking link]". Confirm retail is reachable from there.
- [ ] Mailing address: using Bishop Arts, 196 W Davis St, Suite 140, Dallas, TX 75208.
- [ ] Confirm with the sender platform that 03 and 04 can go out as transactional (no unsubscribe line).
- [ ] XMAS25 is shared, so "$25 for every $100" depends on Arketa's code limits (uses per client). Confirm a $300 buyer can use it three times.
