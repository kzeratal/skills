# Weekend Reminder Spec

**Status:** Confirmed

Target repo: /Users/mei/repo/expenses

## Why

- **Today:** The app reminds Mei at 9 p.m. every night unless she has logged an expense that day.
- **Problem:** She is out on Saturday nights, swipes the reminder away and forgets. Most of her missed days are Saturdays.
- **Goal:** She misses no more than 1 Saturday a month, checked in the month-end list.

## Will change

### R1 — Saturday's reminder comes on Sunday morning

Saturday's reminder comes at 9 p.m. today. It will come at 10 a.m. on Sunday instead and ask about Saturday.

- No reminder if she has already logged something for Saturday.
- **Done when:** She logs nothing on Saturday. No reminder comes that night, and one about Saturday comes at 10 a.m. on Sunday.

### R2 — The reminder opens the day it asks about

Opening a reminder always shows today. It will show the day the reminder is about.

- **Done when:** She opens Sunday morning's reminder, logs an expense without changing the date, and it is saved under Saturday.

## Must stay the same

### R3 — A 9 p.m. reminder every other night

- **Still true when:** She logs nothing on Sunday, and that night's reminder comes at 9 p.m.

### R4 — Dates of logged expenses

- **Still true when:** She opens the app after the update, and every earlier expense shows the date it had.

## Will not do

- Let her choose reminder times
- **Later:** Reminders for shared accounts

## Left to design

- What happens if her phone is off on Sunday morning

## Choices and risks

- **Move Saturday's reminder, not add a second one:** Too many and she will turn them off. Cost: up to two reminders on Sunday.
- **Risk:** She may sleep past 10 a.m. and swipe it away too. Check after one month.
