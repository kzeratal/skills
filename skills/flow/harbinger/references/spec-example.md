# Expense Reminder Spec

**Status:** Confirmed

## Why

- **Problem:** Mei forgets to log her expenses, so she spends a whole weekend digging through receipts before every tax deadline.
- **Goal:** She misses no more than 2 expenses a month, checked when she reviews her accounts at month end.

## Will do

### R1 — One reminder each night

Mei gets a reminder to log her expenses at 9 p.m. every night.

- No reminder if she has already logged something that day.
- **Done when:** She has logged nothing that day, and one reminder arrives at 9 p.m.

### R2 — A list of missed days at month end

On the last day of each month, Mei sees which days have no expenses logged.

- **Done when:** She logged nothing on the 3rd and the 8th, and the list shows those two days.

## Will not do

- File taxes for her

## Left to design

- What the reminder says
- What happens if her phone is off at 9 p.m.

## Choices and risks

- **One reminder a night, not three:** Too many and she will turn them off. Cost: if she misses it, that day may go unlogged.
