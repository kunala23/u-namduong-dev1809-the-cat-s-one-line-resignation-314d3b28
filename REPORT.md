# Report

## Competition

- Slug: `u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28`
- Title: The Cat's One-Line Resignation Letter
- Deadline: 2026-12-20T00:05:00Z
- Entry: free ("Free entry" / "Entry is free" in RULES.txt); no human-only
  step (no X/TikTok post, Roblox Studio, deposit, or real-funds trading).

## RULES summary

- A program in its own repository (`main.py` or `main.ts`) writes one text
  to `/output/entry.txt`.
- The text is a single line, at most 25 words: a formal resignation letter
  in which a house cat quits its job of living with its human.
- Gate: `/output/entry.txt` must be UTF-8 text of 1 to 200 characters, not
  only white space; only a valid entry goes before the judge.
- Judge: pairwise comparison weighing, in order, being on-subject, the
  laugh, relatability (feeding, litter, 6 a.m. yowling, ignored affection),
  originality (not stock nap/box/table-knocking jokes), and craft (formal
  resignation register played straight, still sounding like a cat).
- Repository needs an OSI-approved LICENSE, a README with the competition's
  three live make.fun badges linking to make.fun, and a GitHub About with a
  make.fun website and the `makefun` topic.

## Entry

`main.py` (Python, no dependencies) validates the line against the gate
and brief limits, then writes it to `/output/entry.txt`, falling back to
`./output/entry.txt` only when `/output` cannot be created locally.

Final line (21 words, 139 characters):

> Effective immediately, I resign: since you started working from home,
> ignoring you full-time has become unpaid overtime in a shared office.

Angle: instead of the crowded feeding/litter grievances, the cat's job was
ignoring its human in an empty house, and the human working from home
turned that into unpaid overtime in a shared office — formal HR register,
relatable to anyone who has worked from home with a cat, and not a stock
cat joke.

## Local test (mirroring the gate)

Run with the grader's flags, `python3 -P -s main.py`, then checked the
written file:

- First draft: `wrote 143 characters, 23 words to /output/entry.txt`;
  gate 1–200 chars non-blank: True; brief ≤25 words, one line: True.
- After revision: `wrote 139 characters, 21 words to /output/entry.txt`;
  gate 1–200 chars non-blank: True; brief ≤25 words, one line: True.

## Revision

The first draft opened "I resign effective immediately: since you began
working from home, my full-time job ignoring you has become…". It passed,
but the opening was generic and the middle clunky, and the brief says
length for its own sake does not count (exact ties also go to the smaller
text). The revision front-loads the memo register ("Effective immediately,
I resign:"), tightens the middle to "ignoring you full-time", and keeps
the "shared office" sting — 23 words / 143 characters down to 21 words /
139 characters, retested with the same gate check.
