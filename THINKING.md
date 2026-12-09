# Thinking record — Friday 5 PM hotfix commit line

## What the judge wants (from the published brief)

The judge is a staff engineer reading commit logs. It compares two lines and
picks the sharper one for a Friday 5 PM production hotfix, weighing in order:

1. It must read as a genuine one-line commit message for that hotfix — not a
   slogan, headline, or note about something else.
2. Sharpness: fewest hard words, so a tired engineer glancing at the log
   knows what broke and that it is fixed.
3. Plausibility: it could sit in a real shared history without embarrassment,
   following commit-subject conventions.
4. Wit drawn from the situation itself — the late hour, the panic, the broken
   deploy — not a pun bolted on.
5. Restraint: no filler, no ticket noise, no explaining, no exclamation marks
   doing the work of precision.

Wordplay for its own sake does not count, and the first criterion where two
lines differ decides unless a later one differs by much more.

## Choices I made and why

- **A conventional prefix.** A short scope word up front is what real
  hotfix subjects look like, so the line reads as a commit, not a headline.
- **The fix named as a verb.** The line should say what was done to repair
  production, not just describe the damage. A rollback verb does that in one
  word and tells the reader the bad change is gone.
- **One concrete thing that broke.** A specific product surface (the part of
  the site customers pay through) beats a vague "prod is down": the reader
  instantly knows the blast radius and the stakes. Past judged one-liners
  taught the same lesson — concrete and specific beats meta or process lines.
- **The hour in the line.** The brief's wit comes from the situation, and the
  hour is the situation. Naming it in the line anchors the entry to Friday
  5 PM instead of any generic hotfix, and it costs only a few words.
- **A hard verb for the damage.** The deploy did not "cause an issue" — it
  took the payment flow out. One blunt verb carries the panic without needing
  an exclamation mark or an explanation.
- **Restraint.** No ticket number, no "please", no exclamation mark, no
  second clause explaining why. The line stays well under the 100-character
  gate, so it also reads fast in a log.

## What I avoided

- Meta lines about the process of hotfixing ("fixing the fix", "one more
  deploy") — they read as notes about the work, not as the hotfix itself.
- Puns and wordplay for their own sake — the brief says they do not count.
- Exclamation marks, ALL CAPS, and ticket noise — the brief calls those out
  as filler doing the work of precision.
- A generic "prod is down" line — it names no specific breakage, so a tired
  reader learns nothing from it.
- Copying any well-known commit-message joke — the field is full of them and
  the judge has seen them all.
