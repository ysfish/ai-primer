# Runbook: `<service or job>`

**Owner:** `<team>` · **On call:** `<where to find who's on call>` · **Last
reviewed:** `<date>`

`<Two sentences: what it does, and what breaks for whom when it's down.>`

## Health

- Dashboard: `<name, not a link to an internal host if this file leaves the team>`
- Healthy looks like: `<the numbers or signals that mean it's fine>`
- Quick check (read-only): `<command>`

## Depends on

- `<dependency>`: `<what happens when it's down>`

## Common problems

### `<symptom, as the alert or the user describes it>`

1. Confirm (read-only): `<command or query>`, expect `<what you'd see>`
2. Likely causes, most common first: `<cause>`, `<cause>`
3. Fix: `<steps>`. Who can run it: `<role>`
4. Check it worked: `<command>`, expect `<result>`

### `<another symptom>`

1. Confirm (read-only): `<...>`
2. Likely causes: `<...>`
3. Fix: `<...>`
4. Check it worked: `<...>`

## Changes that need a second person

- `<restarts in business hours, failovers, data fixes>`

## Escalation

- `<when to escalate, and to whom>`

## History

- `<date>`: `<incident or change, and a link to its write-up>`
