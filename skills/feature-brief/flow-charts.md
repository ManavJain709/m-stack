# Flow charts

Show how an action works and what it stores, simply enough that the reader could write the basic code from it. Used by feature-brief for the plan and feature-debrief for what was built.

Draw one text chart per user action, in a code block so it looks the same in every tool.

```
Host adds a guest
      │
      ▼
Can they manage guests? ───── no ───► Show an error
      │ yes
      ▼
Is this phone number ──────── yes ──► UPDATE their row in Guest
already invited?
      │ no
      ▼
Would this go over ────────── yes ──► Stop: "guest limit" message
the seat limit?
      │ no
      ▼
ADD a row in Guest
  name        = "Asha"
  eventId     = this event
  status      = pending
  extraGuests = 2
      │
      ▼
LATER  send the invitation
```

**Worth knowing:** Asha takes 3 seats, because her 2 extra guests count before she replies.

## Rules

- The main path goes straight down. Failed checks and exceptions go to the right and say what the user sees.
- Every write says ADD, UPDATE or DELETE, the real table name and the fields that matter with sample values. Mark new tables and fields "(new)". Leave out unrelated fields.
- Put work that happens after the response, such as queues, messages and scheduled jobs, under LATER.
- Use plain words and about 8 boxes at most. Split a longer flow into two charts. Use invented sample data, never real people.
- Basic create, read, update and delete with no special checks gets one line: `Host renames a guest → UPDATE name in Guest`.
- If two people acting at once is the risk, draw both side by side, because a single path hides it.
- Below the chart add "Worth knowing" only for a real surprise. Say so when a rule is enforced only in code and not by the database.
- If an action stores nothing new, say which existing tables it uses in one line.

Read the schema and the current code before drawing. A plan chart shows what will be built. A built chart comes from the final code, with code links below it and every difference from the plan marked "(changed from plan)".
