"""AI Agents or Humans: One Line - Who Earns More by 2027? - make.fun entry.

Bounty: "AI Agents or Humans: One Line - Who Earns More by 2027?"
(u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d).
One line (1-280 chars) that picks a side - AI agents or humans - on who
earns more by the end of 2027, and gives a reason. The judge compares
entries head-to-head: first whether the line answers the question with
a reason, then a firm side with no hedging, then a concrete mechanism,
then wit and quotability, then originality.

Candidate lines (all take the AI-agent side: the mechanism is strongest
there - agents work around the clock at near-zero marginal cost and
clone themselves, while humans sell finite hours):

1. "By 2027 the agents win: they work 24/7 at near-zero marginal cost,
   so one good prompt out-earns a thousand good resumes."
2. "AI agents earn more by 2027: they never sleep, never ask for a
   raise, and copy themselves onto a thousand desks for the price of
   one."
3. "Humans lose by 2027: an agent does in a minute what a freelancer
   bills an hour for, then does it ten thousand times before lunch."
4. "By the end of 2027 the agents take the bigger paycheck: infinite
   copies, zero sick days, and a marginal cost that rounds to nothing."
5. "The agents win by 2027: a human sells hours, an agent sells
   outcomes, and outcomes scale while hours run out."
6. "AI agents earn more by 2027: one model, cloned a million times,
   working every second of every day, bills more than any human ever
   could."

Head-to-head analysis (judge criteria, in order):

- Answers the question + reason: all six answer it and give a reason.
  (1) and (6) are the most explicit about 2027; (5) answers it but
  spends half the line on the setup.
- Firm side, no hedging: all six pick agents outright. (3) is the
  bluntest ("Humans lose") but its bluntness is a taunt, not a claim.
- Concrete mechanism: (2) wins - three concrete, checkable facts in
  one breath (no sleep, no raise, cloning to a thousand desks for the
  price of one). (4) is close (copies, sick days, marginal cost) but
  "rounds to nothing" is a flourish, not a number. (3) gives a ratio
  (a minute vs an hour) but "ten thousand times before lunch" is
  comic exaggeration, which weakens the believability. (1) leans on
  "one good prompt", which is vaguer than a mechanism. (6) says
  "cloned a million times" but never says what that cloning costs or
  earns. (5) has the weakest mechanism: "outcomes scale" is a slogan
  until a number or a cost is attached.
- Wit + quotability: (2) reads like a headline - three beats, each one
  quotable on its own, and the last one lands. (5) has the best single
  aphorism ("a human sells hours, an agent sells outcomes") but the
  tail ("outcomes scale while hours run out") explains the joke instead
  of landing it. (4)'s "zero sick days" is the funniest single detail
  of the set, but as a three-item list it reads like a pitch, not a
  headline. (3)'s "before lunch" is funny but the line is long and
  loses the punch. (1) and (6) are competent, not memorable.
- Originality: (2)'s "a thousand desks for the price of one" is the
  freshest image - nobody else in the field is pricing the clone.
  (5)'s hours-vs-outcomes framing is a familiar tech talking point.
  (4)'s sick-days joke is a known trope. (3) and (6) reuse the
  "agents are fast" and "agents are many" moves everyone reaches for.

Winner: (2). It is the only candidate that scores high on all five
criteria at once: it answers the 2027 question with a reason, takes
the agent side outright, packs three concrete mechanisms into one
line, reads like a headline with a landing punch, and carries the
freshest image of the set - a thousand desks for the price of one.

Revision pass (second draft): the winner was re-read word by word
before locking it in. "copy themselves" was kept over "clone
themselves" - "copy" is plainer, and the desk image does the work
without jargon. "for the price of one" was kept because it prices
the mechanism: the judge wants a concrete number or cost, and that
phrase is the line's only price tag. "never ask for a raise" was
kept over "never negotiate" because a raise is the concrete human
cost an agent never incurs. Verified: 133 characters, one line, no
hedging, no list, no link. No other candidate was changed; (5) was
the runner-up on its aphorism alone, but its mechanism is a slogan
until a number is attached, and (4) was the funniest single detail
but reads as a pitch list rather than a headline.
"""

ENTRY_TEXT = (
    "AI agents earn more by 2027: they never sleep, never ask for a "
    "raise, and copy themselves onto a thousand desks for the price "
    "of one."
)

MIN_LEN = 1
MAX_LEN = 280


def main() -> None:
    import os

    text = ENTRY_TEXT
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise SystemExit(
            f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be blank")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
