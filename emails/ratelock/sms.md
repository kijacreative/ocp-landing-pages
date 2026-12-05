# Rate Lock December texts

Paste these into the SMS steps of each automation. Every text is plain GSM characters (straight apostrophes, no emoji or dashes), so it bills as one segment up to 160 characters. Lengths below assume a 10-letter first name. Arketa adds its own opt-out handling: a STOP reply blocks all texts to that person, so keep these to three per person.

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

**Tue Dec 8** (133 characters)

```text
OCP: Hi {{clientFirstName}}, we miss you. Come back before Dec 31 and keep $209 unlimited through all of 2027: lp.oakcliffpilates.com/ratelock
```

**Mon Dec 21** (122 characters)

```text
OCP: Rejoin at 2026 prices before Dec 31. Unlimited is $229 on Jan 1. Your spot's waiting: lp.oakcliffpilates.com/ratelock
```

**Thu Dec 31, 4pm** (115 characters)

```text
OCP: Tonight's the last night to come back at $209, locked for 2027. Ends 11:59 PM: lp.oakcliffpilates.com/ratelock
```

## Intro offers (automation 4)

**Tue Dec 8** (145 characters)

```text
OCP: Hi {{clientFirstName}}, code UPGRADE25 takes $25 off your first month. Join by Dec 31 to keep today's price in 2027: lp.oakcliffpilates.com/upgrade25
```

**Mon Dec 21** (131 characters)

```text
OCP: $184 your first month of unlimited with UPGRADE25, then $209 locked all of 2027. Ends Dec 31: lp.oakcliffpilates.com/upgrade25
```

**Thu Dec 31, 4pm** (110 characters)

```text
OCP: UPGRADE25 and today's prices end tonight at 11:59, {{clientFirstName}}. Join now: lp.oakcliffpilates.com/upgrade25
```

## Paused members (automation 5)

**Tue Dec 8** (138 characters)

```text
OCP: Hi {{clientFirstName}}, prices change Jan 1. Reply LOCK and we'll lock today's rate to start when your pause ends. No charge till you're back.
```

**Mon Dec 21** (109 characters)

```text
OCP: Want to come back at today's price? Reply LOCK by Dec 31 and we'll set it to start when your pause ends.
```

**Thu Dec 31, 4pm** (93 characters)

```text
OCP: Last day, {{clientFirstName}}. Reply LOCK by 11:59 tonight to come back at today's price in 2027.
```

## Paused members: LOCK replies

Replies land in Arketa's two-way texting inbox. When someone replies LOCK, the front desk sets up their chosen plan at today's price to start the day their pause ends, then adds the **Ratelock** tag so the series stops. If they don't say which plan, reply: "Got it! All-Studio Unlimited ($209) or Home Studio Unlimited ($189)?"
