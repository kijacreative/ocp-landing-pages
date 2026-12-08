# Rate Lock December texts

Paste these into the SMS steps of each automation. Every text is plain GSM characters (straight apostrophes, no emoji or dashes), so it bills as one segment up to 160 characters. Lengths below assume a 10-letter first name. Arketa adds its own opt-out handling: a STOP reply blocks all texts to that person, so keep these to four per person.

Before every text step the automation checks the **Ratelock** tag and stops if it's there.

## Older-rate members (automation 2)

**Tue Dec 8** (132 characters)

```text
OCP: Hi {{clientFirstName}}, older rates end Jan 1. Pick a plan by Dec 31 and keep today's price all of 2027: lp.oakcliffpilates.com/ratelock
```

**Mon Dec 21** (126 characters)

```text
OCP: On Jan 1 unlimited goes to $229. Lock $209 for all of 2027 before Dec 31. Takes a minute: lp.oakcliffpilates.com/ratelock
```

**Thu Dec 31, 4pm** (120 characters)

```text
OCP: Last call, {{clientFirstName}}. Rate lock ends tonight at 11:59. Tomorrow unlimited is $229: lp.oakcliffpilates.com/ratelock
```

## Cancelled members (automation 3)

Sent the same day as Email 11a, so there's no Tuesday text for this group. The day counts match each send date.

**Mon Dec 7, with Email 11a** (129 characters with a 9-letter first name)

```text
OCP: Hi {{clientFirstName}}, we miss you! 25 days left to come back at $209 unlimited, locked through 2027: lp.oakcliffpilates.com/ratelock
```

**Mon Dec 21** (124 characters with a 9-letter first name)

```text
OCP: 11 days left to rejoin at 2026 prices. Unlimited is $229 on Jan 1. Your spot's waiting: lp.oakcliffpilates.com/ratelock
```

**Thu Dec 31, 4pm** (122 characters with a 9-letter first name)

```text
OCP: Last day! Come back at $209 unlimited, locked for all of 2027. Ends 11:59 PM tonight: lp.oakcliffpilates.com/ratelock
```

## Intro offers (automation 4)

One text on each email day. The day counts match each send date.

**Mon Dec 7, with Email A** (149 characters with a 9-letter first name)

```text
OCP: Hi {{clientFirstName}}, 25 days left! Code UPGRADE25 takes $25 off your first month, and today's price holds all of 2027: lp.oakcliffpilates.com/upgrade25
```

**Sun Dec 13, with Email B** (135 characters with a 9-letter first name)

```text
OCP: 19 days left for UPGRADE25. Your first month of unlimited is $184, then $209 locked through 2027: lp.oakcliffpilates.com/upgrade25
```

**Sun Dec 20, with Email C** (128 characters with a 9-letter first name)

```text
OCP: 12 days left, {{clientFirstName}}. UPGRADE25 and 2026 prices end Dec 31. Unlimited is $229 on Jan 1: lp.oakcliffpilates.com/upgrade25
```

**Thu Dec 31, 4pm** (119 characters with a 9-letter first name)

```text
OCP: Last day! UPGRADE25 and today's prices end tonight at 11:59, {{clientFirstName}}. Join now: lp.oakcliffpilates.com/upgrade25
```

## Paused members (automation 5)

One text on each email day. The day counts match each send date.

**Mon Dec 7, with Email A** (135 characters with a 9-letter first name)

```text
OCP: Hi {{clientFirstName}}, 25 days left to lock your rate for 2027 while you're paused. Reply KEEP by Dec 31, or it restarts at the 2027 price.
```

**Sun Dec 13, with Email B** (109 characters with a 9-letter first name)

```text
OCP: 19 days left. Reply KEEP to lock your rate for when you're back. Nothing is charged while you're paused.
```

**Sun Dec 20, with Email C** (116 characters with a 9-letter first name)

```text
OCP: 12 days left, {{clientFirstName}}. Reply KEEP before Dec 31 to lock your rate for 2027, or it restarts at the 2027 price.
```

**Thu Dec 31, 4pm** (81 characters with a 9-letter first name)

```text
OCP: Last day, {{clientFirstName}}. Reply KEEP by 11:59 tonight to lock your rate for 2027.
```

## Keep $209 members (automation 6)

One text on each email day. The day counts match each send date.

**Mon Dec 7, with Email A** (126 characters with a 9-letter first name)

```text
OCP: Hi {{clientFirstName}}, you're on unlimited at $209. 25 days left to keep it for 2027. Reply KEEP by Dec 31, or it's $229 on Jan 1.
```

**Sun Dec 13, with Email B** (108 characters with a 9-letter first name)

```text
OCP: 19 days left to keep $209 in 2027. Reply KEEP. Nothing is charged and your billing date stays the same.
```

**Sun Dec 20, with Email C** (109 characters with a 9-letter first name)

```text
OCP: 12 days left, {{clientFirstName}}. Reply KEEP before Dec 31 to keep $209 through 2027. If not, it's $229 on Jan 1.
```

**Thu Dec 31, 4pm** (95 characters with a 9-letter first name)

```text
OCP: Last day, {{clientFirstName}}. Reply KEEP by 11:59 tonight to keep $209 in 2027. Tomorrow it's $229.
```

## KEEP replies (paused and $209 members)

Replies land in Arketa's two-way texting inbox, and the confirm buttons in the emails send a filled-in email to kiel@oakcliffpilates.com. For each KEEP reply or email:

1. Add the **Ratelock** tag. That stops the rest of the series.
2. Note the rate on the client's profile so it carries into 2027.
3. Optional reply: "You're all set! Your rate is locked through 2027."
