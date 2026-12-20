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
| `ocp-holiday-04-gift-card-bonus` | Triggered (gift cards $100+) | On purchase | You gave. Here's yours. | ${{bonus_total}} back, ready for January. |
| `ocp-holiday-05-bonus-live` | Campaign to code holders | Fri Jan 15 | Your bonus is live. | Use it by Feb 28. |

Optional Feb 21 resend of email 05: subject "One week left on your bonus."

## Merge fields

- `{{first_name}}`: Yellowtail greeting in 03 and 04. Set the platform default so an empty name reads "Hey,".
- `{{bonus_code}}`: one Bonus 10-Pack code (03).
- `{{bonus_codes}}`: one code per line, newline separated (04, 05). The slot keeps line breaks.
- `{{bonus_total}}`: dollar amount without the $ sign, e.g. `75` (04 subject/preview and ticket).
- `{{unsubscribe}}`: marketing unsubscribe link (01, 02, 05). 03 and 04 are transactional and have no unsubscribe line.

## Open placeholders

- [ ] 20-pack price: `$[540]` (01, 02 fine print). 30 classes at $540 = $18 a class.
- [ ] 20-pack checkout link: `[20-pack link]` (01, 02 buttons). Not in the repo yet.
- [ ] Bonus 10-Pack redeem window: "Jan 15 to Feb 28, 2027 [confirm window]" (01, 02 fine print; 03 and 05 state it without the flag).
- [ ] Whether gift card bonus codes can stack: "One code per purchase [confirm whether codes can stack]" (04).
- [ ] Booking link: using `https://www.oakcliffpilates.com/class-schedule` for "[booking link]". Confirm the Bonus 10-Pack and retail are reachable from there.
- [ ] Gift card link: using the Arketa gifting page `https://app.arketa.co/oakcliffpilates/gifting`.
- [ ] Mailing address: using Bishop Arts, 196 W Davis St, Suite 140, Dallas, TX 75208.
- [ ] Confirm with the sender platform that 03 and 04 can go out as transactional (no unsubscribe line).
- [ ] Email 05 slot: gift card buyers get `{{bonus_codes}}`; swap to `{{bonus_code}}` for the 20 + 10 send if they go out separately.
