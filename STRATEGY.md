# Strategy

## The line

> My Wi-Fi has full bars and zero shame — it drops during every call that matters and works perfectly at 3 a.m. when nobody needs it.

## Angle

Three hits in one line, in the order the judge weighs them:

1. **The lie** — "full bars and zero shame": the signal indicator promises a
   perfect connection and delivers nothing, which is the most recognisable
   Wi-Fi betrayal there is.
2. **The betrayal** — "drops during every call that matters": the failure is
   not random, it is precisely timed to hurt most, so the reader winces
   before laughing.
3. **The twist** — "works perfectly at 3 a.m. when nobody needs it": an
   unexpected, insulting reversal that makes the router feel almost
   deliberately spiteful, and gives the line its repeatable punchline.

## Fit with the judge criteria

- Roasts the entrant's own Wi-Fi and nothing else — every clause is about
  the network and how it betrays its owner.
- Lands the burn: the complaint is precise (full bars, dropped calls,
  3 a.m.) and instantly familiar to anyone who has shouted at a router.
- Finds the surprise: the 3 a.m. twist turns a familiar complaint into a
  fresh angle instead of a generic "my Wi-Fi is slow" line.
- Sharp to say aloud: one sentence, one breath, with the rhythm carrying
  the punch from the setup ("full bars") to the payoff ("nobody needs it").
- Worth repeating: the "zero shame" framing and the 3 a.m. payoff are easy
  to quote the next day.

## Gate compliance

- The line is 131 characters (133 bytes UTF-8, the em-dash counting as one
  character), inside the 1–180 character gate.
- Written as UTF-8 with a single trailing newline; exactly one line, not
  whitespace-only, no control characters.
- `main.py` is Python 3.13, standard library only (`os`), deterministic,
  with no network, no randomness, and no file reads outside the program.
  It validates the line before writing and re-reads and re-validates the
  written file, so the submitted text is exactly the checked text.
